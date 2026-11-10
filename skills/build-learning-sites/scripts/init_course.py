#!/usr/bin/env python3
"""Copy the working learning-site starter to a new empty directory. Never deploys."""
import argparse
import json
import re
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--title", help="titre initial ; le cours reste marqué comme démonstration")
    parser.add_argument("--course-id", help="identifiant initial en minuscules et tirets")
    parser.add_argument("--storage", choices=("browser", "server"), default="browser")
    parser.add_argument("--endpoint", default="/api/learning/progress", help="same-origin protected server endpoint")
    args = parser.parse_args()
    if not re.fullmatch(r"/(?!/)[a-zA-Z0-9/_-]+", args.endpoint):
        parser.error("--endpoint doit être un chemin local à la même origine")
    destination = args.destination.expanduser().resolve()
    source = Path(__file__).resolve().parents[1] / "assets" / "starter"
    if args.course_id and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.course_id):
        parser.error("--course-id doit utiliser des minuscules, chiffres et tirets")
    if destination.exists() and (not destination.is_dir() or any(destination.iterdir())):
        parser.error("la destination existe et n’est pas un dossier vide ; aucun fichier écrasé")
    if not source.is_dir():
        parser.error("starter introuvable dans le skill")
    destination.mkdir(parents=True, exist_ok=True)
    try:
        for entry in source.rglob("*"):
            target = destination / entry.relative_to(source)
            if entry.is_dir():
                target.mkdir(exist_ok=True)
            elif entry.is_file():
                data = entry.read_bytes()
                if entry.name == "course.json":
                    course = json.loads(data)
                    course["persistence"] = {"mode": args.storage}
                    if args.storage == "server":
                        course["persistence"]["endpoint"] = args.endpoint
                    if args.title:
                        course["title"] = args.title
                    if args.course_id:
                        course["id"] = args.course_id
                    data = (json.dumps(course, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
                with target.open("xb") as handle:
                    handle.write(data)
    except OSError as exc:
        parser.exit(1, f"Copie interrompue : {exc}. Les fichiers existants n’ont pas été écrasés.\n")
    print(f"Starter créé : {destination}")
    print("Deux modules de démonstration fonctionnels ; remplacer leur contenu avant livraison.")
    print("Valider course.json avec validate_course.py --allow-sample pour cet exemple.")
    if args.storage == "server":
        print("Mode serveur : configurer progress_server.py et un proxy authentifié avant utilisation ; lire references/persistent-memory.md.")
    print("Prévisualiser avec un serveur HTTP statique ; aucun déploiement n’a été effectué.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
