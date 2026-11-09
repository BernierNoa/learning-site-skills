#!/usr/bin/env python3
"""Inventory local learning sources; optional PDF text extraction, never OCR or upload."""
import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

TEXT_FORMATS = {".txt", ".md", ".csv", ".json", ".rst"}


def inspect_source(path, text_dir=None, chunk_pages=5):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    sha = digest.hexdigest()
    item = {"id": "src-" + sha[:16], "path": str(path.resolve()), "title": path.stem,
            "sha256": sha, "bytes": path.stat().st_size, "format": path.suffix.lower(),
            "pageCount": None, "extractionStatus": "not-requested", "reviewStatus": "not-reviewed",
            "reviewedRanges": [], "coverageStatus": "unmapped", "textFiles": [], "notes": []}
    if path.suffix.lower() == ".pdf":
        pdfinfo = shutil.which("pdfinfo")
        if pdfinfo:
            try:
                run = subprocess.run([pdfinfo, str(path)], capture_output=True, text=True, timeout=30, check=False)
                for line in run.stdout.splitlines():
                    if line.startswith("Pages:"):
                        item["pageCount"] = int(line.partition(":")[2].strip())
                if run.returncode:
                    item["notes"].append("Métadonnées PDF non lisibles ou document protégé.")
            except (subprocess.TimeoutExpired, ValueError):
                item["notes"].append("Lecture des métadonnées PDF interrompue.")
        else:
            item["notes"].append("pdfinfo indisponible : nombre de pages non vérifié.")
        if text_dir:
            tool = shutil.which("pdftotext")
            if not tool:
                item["extractionStatus"] = "tool-unavailable"
                item["notes"].append("pdftotext indisponible ; aucun outil installé automatiquement.")
                return item
            raw = text_dir / (item["id"] + ".txt")
            try:
                run = subprocess.run([tool, "-layout", "-enc", "UTF-8", str(path), str(raw)],
                                     capture_output=True, text=True, timeout=45, check=False)
                if run.returncode or not raw.exists():
                    item["extractionStatus"] = "extraction-error"
                    item["notes"].append("Extraction échouée : document à examiner séparément.")
                    return item
                content = raw.read_text(encoding="utf-8")
                pages = content.split("\f")
                if pages and not pages[-1].strip():
                    pages.pop()
                item["textFiles"].append(str(raw))
                blank = [i + 1 for i, page in enumerate(pages) if len(page.strip()) < 30]
                if not content.strip() or (pages and len(blank) / len(pages) > .5):
                    item["extractionStatus"] = "needs-visual-review-or-ocr"
                    item["notes"].append("Texte absent ou très pauvre sur de nombreuses pages ; pas d’OCR réalisé.")
                elif blank:
                    item["extractionStatus"] = "extracted-partial-review-needed"
                else:
                    item["extractionStatus"] = "extracted-not-reviewed"
                item["pagesWithLittleText"] = blank
                if item["pageCount"] and len(pages) != item["pageCount"]:
                    item["notes"].append("Le découpage texte ne correspond pas au nombre de pages : repères de pages à vérifier visuellement.")
                for start in range(0, len(pages), chunk_pages):
                    chunk = text_dir / f"{item['id']}-p{start+1:04d}-p{min(start+chunk_pages,len(pages)):04d}.txt"
                    text = "\n\n".join(f"[PAGE TEXTE {start+i+1}]\n{page}" for i, page in enumerate(pages[start:start+chunk_pages]))
                    chunk.write_text(text, encoding="utf-8")
                    item["textFiles"].append(str(chunk))
            except (OSError, UnicodeError, subprocess.TimeoutExpired):
                item["extractionStatus"] = "extraction-error"
                item["notes"].append("Extraction interrompue ou texte non décodable.")
    elif text_dir and path.suffix.lower() in TEXT_FORMATS:
        try:
            content = path.read_text(encoding="utf-8")
            target = text_dir / (item["id"] + ".txt")
            target.write_text(content, encoding="utf-8")
            item["textFiles"].append(str(target))
            item["extractionStatus"] = "extracted-not-reviewed" if content.strip() else "empty-text"
        except (OSError, UnicodeError):
            item["extractionStatus"] = "extraction-error"
            item["notes"].append("Texte UTF-8 non lisible ; conversion à traiter séparément.")
    elif text_dir:
        item["extractionStatus"] = "unsupported-format"
        item["notes"].append("Format inventorié mais non extrait par cet outil.")
    return item


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--extract-text", action="store_true")
    parser.add_argument("--text-dir", type=Path)
    parser.add_argument("--chunk-pages", type=int, default=5)
    args = parser.parse_args()
    if args.chunk_pages < 1:
        parser.error("--chunk-pages doit être positif")
    if args.extract_text != bool(args.text_dir):
        parser.error("--extract-text et --text-dir doivent être utilisés ensemble")
    if args.output.exists():
        parser.error("le manifeste existe déjà ; aucun fichier écrasé")
    if args.text_dir and args.text_dir.exists() and (not args.text_dir.is_dir() or any(args.text_dir.iterdir())):
        parser.error("--text-dir doit être nouveau ou vide")
    # Capture the file list before creating outputs, and do not follow directory symlinks.
    paths = []
    for entry in args.inputs:
        entry = entry.expanduser()
        if not entry.exists():
            parser.error(f"source absente : {entry}")
        paths.extend(sorted(p for p in entry.rglob("*") if p.is_file() and not p.is_symlink()) if entry.is_dir() else [entry])
    unique_paths = sorted({p.resolve() for p in paths})
    if not unique_paths:
        parser.error("aucun fichier source")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.text_dir:
        args.text_dir = args.text_dir.resolve()
        args.text_dir.mkdir(parents=True, exist_ok=True)
    sources, fingerprints = [], {}
    for path in unique_paths:
        try:
            item = inspect_source(path, args.text_dir, args.chunk_pages)
            if item["sha256"] in fingerprints:
                item["duplicateOf"] = fingerprints[item["sha256"]]
            else:
                fingerprints[item["sha256"]] = item["id"]
            sources.append(item)
            print(f"Inventorié : {path.name} — {item['extractionStatus']}", flush=True)
        except OSError as exc:
            sources.append({"path": str(path), "extractionStatus": "read-error", "reviewStatus": "not-reviewed", "notes": [str(exc)]})
    manifest = {"schemaVersion": 1, "sourceCount": len(sources), "uniqueContentCount": len(fingerprints),
                "notice": "Extraction ne signifie pas lecture. Tous les documents restent à examiner et mapper au parcours.", "sources": sources}
    try:
        with args.output.open("x", encoding="utf-8") as handle:
            json.dump(manifest, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
    except OSError as exc:
        parser.exit(1, f"Manifeste non écrit : {exc}\n")
    print(f"Manifeste : {args.output} — {len(sources)} fichier(s), tous non examinés.")
    return 1 if any(s["extractionStatus"] == "read-error" for s in sources) else 0


if __name__ == "__main__":
    raise SystemExit(main())
