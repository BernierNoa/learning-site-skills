#!/usr/bin/env python3
"""Cherche et télécharge des images d'illustration sous licence ouverte (Openverse, Wikimedia Commons).

Bibliothèque standard uniquement. Ne télécharge rien sans commande explicite, refuse
d'écraser un fichier, n'accepte que https vers des hôtes publics, plafonne la taille,
et enregistre auteur, licence et source dans credits.json à côté des images.

  fetch_images.py search "ballon de football" --provider commons --limit 8 --output res.json
  fetch_images.py download --results res.json --index 2 --dest images --name ballon --alt "Un ballon sur une pelouse"
"""
import argparse
import html
import ipaddress
import json
import re
import socket
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

UA = "learning-site-skills/1.0 (image helper; https://github.com/BernierNoa/learning-site-skills)"
MAX_BYTES = 6 * 1024 * 1024
TIMEOUT = 20
EXT = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp", "image/gif": ".gif", "image/svg+xml": ".svg"}
# Licences acceptées par défaut : réutilisables avec attribution, sans clause NC/ND.
OPEN = ("cc0", "pdm", "by", "by-sa")


class ImageError(Exception):
    pass


def strip_html(value):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", value or ""))).strip()


def safe_name(value):
    text = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text[:60] or "image"


def normalize_license(raw):
    """Retourne un code court (cc0, pdm, by, by-sa, by-nc, by-nd…) ou '' si inconnu."""
    s = (raw or "").strip().lower().replace("_", "-")
    if (s.startswith("cc ") or s.startswith("cc-")) and not s.startswith("cc0"):
        s = s[3:]
    if "public domain" in s or s in ("pdm", "pd"):
        return "pdm"
    if s.startswith("cc0") or "cc0" in s:
        return "cc0"
    s = re.sub(r"\s*\d+(\.\d+)?\s*(unported|generic)?$", "", s).strip()
    s = re.sub(r"[- ]\d+(\.\d+)?.*$", "", s) if s not in OPEN else s
    s = s.replace(" ", "-")
    return s if re.fullmatch(r"by(-(nc|nd|sa))*", s) else ""


def license_allowed(code, allow_nc=False):
    if code in OPEN:
        return True
    return allow_nc and code in ("by-nc", "by-nc-sa")


def check_url(url):
    p = urllib.parse.urlparse(url)
    if p.scheme != "https" or not p.hostname:
        raise ImageError("seules les URL https sont acceptées")
    try:
        infos = socket.getaddrinfo(p.hostname, p.port or 443, proto=socket.IPPROTO_TCP)
    except OSError as exc:
        raise ImageError(f"hôte introuvable : {p.hostname}") from exc
    for info in infos:
        if not ipaddress.ip_address(info[4][0]).is_global:
            raise ImageError("hôte non public refusé")
    return url


class SafeRedirect(urllib.request.HTTPRedirectHandler):
    """Valide chaque redirection AVANT d'envoyer la requête suivante (pas de GET vers un hôte interne)."""
    max_redirections = 4

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        try:
            check_url(urllib.parse.urljoin(req.full_url, newurl))
        except ImageError as exc:
            raise urllib.error.URLError(f"redirection refusée : {exc}") from exc
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def clean(value, limit=200):
    """Texte externe non fiable : retire caractères de contrôle et retours à la ligne, borne la longueur."""
    text = re.sub(r"[\x00-\x1f\x7f-\x9f\u200b-\u200f\u2028-\u202e\u2066-\u2069]+", " ", str(value or ""))
    return re.sub(r"\s+", " ", text).strip()[:limit]


def get(url, accept="application/json", limit=None):
    check_url(url)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    opener = urllib.request.build_opener(SafeRedirect)
    try:
        with opener.open(req, timeout=TIMEOUT) as r:
            check_url(r.geturl())
            ctype = r.headers.get_content_type()
            data = r.read((limit or MAX_BYTES) + 1)
    except (urllib.error.URLError, TimeoutError) as exc:
        raise ImageError(f"échec réseau : {exc}") from exc
    if len(data) > (limit or MAX_BYTES):
        raise ImageError("fichier trop volumineux")
    return ctype, data


def parse_openverse(payload):
    out = []
    for r in payload.get("results", []):
        code = normalize_license(r.get("license"))
        out.append({"provider": "openverse", "id": r.get("id"), "title": clean(r.get("title")), "creator": clean(r.get("creator")),
                    "license": code, "licenseUrl": r.get("license_url") or "", "landingUrl": r.get("foreign_landing_url") or "",
                    "url": r.get("url") or "", "width": r.get("width"), "height": r.get("height")})
    return out


def parse_commons(payload):
    out = []
    for page in (payload.get("query", {}).get("pages") or {}).values():
        info = (page.get("imageinfo") or [{}])[0]
        meta = info.get("extmetadata") or {}
        mime = info.get("mime", "")
        if mime not in EXT:
            continue
        lic = (meta.get("LicenseShortName") or {}).get("value", "")
        out.append({"provider": "commons", "id": str(page.get("pageid")), "title": clean(strip_html((meta.get("ObjectName") or {}).get("value") or page.get("title", ""))),
                    "creator": clean(strip_html((meta.get("Artist") or {}).get("value", ""))), "license": normalize_license(lic),
                    "licenseUrl": (meta.get("LicenseUrl") or {}).get("value", ""), "landingUrl": info.get("descriptionurl", ""),
                    "url": info.get("thumburl") or info.get("url", ""), "width": info.get("thumbwidth") or info.get("width"),
                    "height": info.get("thumbheight") or info.get("height")})
    return out


def search(query, provider="commons", limit=8, allow_nc=False):
    if provider == "openverse":
        qs = urllib.parse.urlencode({"q": query, "page_size": min(limit * 3, 40), "license": ",".join(OPEN + (("by-nc", "by-nc-sa") if allow_nc else ()))})
        _, data = get(f"https://api.openverse.org/v1/images/?{qs}", limit=2_000_000)
        found = parse_openverse(json.loads(data))
    elif provider == "commons":
        qs = urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrsearch": query,
                                     "gsrlimit": min(limit * 3, 40), "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 900})
        _, data = get(f"https://commons.wikimedia.org/w/api.php?{qs}", limit=2_000_000)
        found = parse_commons(json.loads(data))
    else:
        raise ImageError("fournisseur inconnu : openverse ou commons")
    kept = [r for r in found if r["url"] and license_allowed(r["license"], allow_nc)]
    return kept[:limit]


def credit_line(r):
    who = r.get("creator") or "auteur inconnu"
    return f"{r.get('title') or 'Image'} — {who} — {str(r.get('license') or '').upper()}"


def download(result, dest, name=None, alt="", caption="", allow_nc=False):
    if not license_allowed(result.get("license", ""), allow_nc):
        raise ImageError("licence non autorisée pour une réutilisation sûre")
    if not alt.strip():
        raise ImageError("--alt est obligatoire : décris ce que l'image apporte à l'apprenant")
    ctype, data = get(result["url"], accept="image/*")
    ext = EXT.get(ctype)
    if not ext:
        raise ImageError(f"type non pris en charge : {ctype}")
    if ext == ".svg" and re.search(rb"<script|onload\s*=|javascript:", data, re.I):
        raise ImageError("SVG avec script refusé")
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / (safe_name(name or result.get("title", "")) + ext)
    if target.exists():
        raise ImageError(f"{target} existe déjà ; choisir un autre --name")
    target.write_bytes(data)
    credits_path = dest / "credits.json"
    credits = json.loads(credits_path.read_text(encoding="utf-8")) if credits_path.exists() else []
    figure = {"src": f"{dest.name}/{target.name}", "alt": alt.strip(), "origin": "external", "credit": credit_line(result),
              "license": result["license"].upper()}
    if caption.strip():
        figure["caption"] = caption.strip()
    if result.get("landingUrl", "").startswith("https://"):
        figure["creditUrl"] = result["landingUrl"]
    if result.get("licenseUrl", "").startswith("https://"):
        figure["licenseUrl"] = result["licenseUrl"]
    credits.append({"file": target.name, "provider": result.get("provider"), "sourceId": result.get("id"), **{k: figure[k] for k in figure if k not in ("src", "alt", "caption")}})
    credits_path.write_text(json.dumps(credits, ensure_ascii=False, indent=2), encoding="utf-8")
    return figure


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--provider", choices=("commons", "openverse"), default="commons")
    s.add_argument("--limit", type=int, default=8)
    s.add_argument("--allow-nc", action="store_true", help="accepter CC BY-NC (usage non commercial seulement)")
    s.add_argument("--output", help="écrit les résultats JSON (refuse d'écraser)")
    d = sub.add_parser("download")
    d.add_argument("--results", required=True)
    d.add_argument("--index", type=int, required=True, help="position (à partir de 1) dans le fichier de résultats")
    d.add_argument("--dest", required=True)
    d.add_argument("--name")
    d.add_argument("--alt", default="")
    d.add_argument("--caption", default="")
    d.add_argument("--allow-nc", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "search":
            res = search(a.query, a.provider, max(1, min(a.limit, 20)), a.allow_nc)
            if a.output:
                out = Path(a.output)
                if out.exists():
                    raise ImageError(f"{out} existe déjà")
                out.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
            for i, r in enumerate(res, 1):
                print(f"{i}. {r['title'][:70]} | {r['creator'][:40]} | {r['license'].upper()} | {r['width']}x{r['height']} | {r['landingUrl']}")
            if not res:
                print("Aucun résultat sous licence ouverte : reformuler, changer de fournisseur ou créer un schéma SVG.")
        else:
            res = json.loads(Path(a.results).read_text(encoding="utf-8"))
            if not 1 <= a.index <= len(res):
                raise ImageError("index hors résultats")
            print(json.dumps(download(res[a.index - 1], a.dest, a.name, a.alt, a.caption, a.allow_nc), ensure_ascii=False, indent=2))
    except (ImageError, OSError, json.JSONDecodeError) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
