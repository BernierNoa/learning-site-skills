# Learning Site Skills (`build-learning-sites`)

> **Nom du dépôt et nom du skill.** Ce dépôt s'appelle *Learning Site Skills* ; le skill qu'il contient s'installe sous le nom `build-learning-sites` (c'est ce nom que l'assistant IA charge).
[![Validate](https://github.com/BernierNoa/learning-site-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/BernierNoa/learning-site-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3 stdlib](https://img.shields.io/badge/Python-3%20(stdlib%20only)-3776AB)

Un skill pour **Claude Code**, **Antigravity (`agy`)** et **Codex** qui transforme des cours (PDF, notes) en un site d'apprentissage progressif : leçons simples, expériences à manipuler, exercices avec indices gradués et quiz corrigés.

> **Écosystème** : ce skill s'utilise seul depuis ton assistant IA en ligne de commande, ou piloté de bout en bout par la plateforme web [**Learning Labs**](https://github.com/BernierNoa/learning-labs) (interface React, API Fastify, file SQLite, SSE, serveur MCP et multi-agents).
>
> Projet personnel, en évolution. Lis la section [Limites connues](#limites-connues) avant de t'y fier.

## Aperçu du starter de démonstration

Le starter inclus (`skills/build-learning-sites/assets/starter/`) est un site statique autonome (HTML, CSS, JavaScript sans dépendance) avec un cours de démonstration libre de droits.

- **Parcours généré de bout en bout (GitHub Pages)** : [`Python, ligne par ligne`](https://berniernoa.github.io/learning-site-skills/demo/) : 3 modules, 20 questions, exécution pas à pas de code, thème dédié. Contenu original, extraits de code exécutés et vérifiés par le CI ; voir [`demo/`](demo/README.md) pour ce qui est vérifié ou non.
- **Starter brut (GitHub Pages)** : [`https://berniernoa.github.io/learning-site-skills/`](https://berniernoa.github.io/learning-site-skills/)

| Page d'accueil du parcours | Laboratoire interactif d'un module |
|---|---|
| ![Accueil du starter](docs/images/starter-accueil-desktop.png) | ![Laboratoire interactif du starter](docs/images/starter-labo-desktop.png) |

Et le résultat du skill sur un vrai parcours, la démo « Python, ligne par ligne » (thème dédié, exécution pas à pas du code) :

| Accueil de la démo | Exécution pas à pas d'une boucle |
|---|---|
| ![Accueil de la démo Python, ligne par ligne](docs/images/demo-accueil-desktop.png) | ![Exécution pas à pas dans la démo](docs/images/demo-trace-desktop.png) |

## Le problème et pour qui

Quand un cours te paraît incompréhensible, le relire ne suffit pas toujours. Ce skill s'adresse à **une personne qui apprend seule** (étudiant, autodidacte) et qui veut un parcours construit **à partir de ses propres documents**, expliqué depuis zéro, avec les exemples et les analogies qu'elle aime (football, cuisine, jeux…).

Il peut aussi servir à **quelqu'un qui prépare du contenu pédagogique**, à condition de relire et valider ce que l'IA produit.

## Comment ça marche

Le skill est un ensemble d'instructions (`SKILL.md` et 22 fiches de référence) que l'IA suit, complété par des scripts Python (bibliothèque standard uniquement) et un modèle de site statique. Le site est statique par défaut ; un backend Python facultatif (`progress_server.py`) permet de conserver la progression sur un serveur derrière un proxy authentifié (voir [Progression persistante](skills/build-learning-sites/references/persistent-memory.md)).

1. **Tu donnes tes cours** (par exemple des PDF) et tu décris ton but. L'IA inventorie les sources et indique ce qu'elle a réellement lu, sans prétendre avoir tout compris.
2. **Elle te pose des questions** sur ta façon d'apprendre : ce qui te bloque, ton niveau réel, tes centres d'intérêt pour les analogies, le ton, les couleurs, les images, le rythme. Elle ne repose pas une question déjà tranchée. Elle te demande aussi si tu veux une vérification pour passer d'un module à l'autre, et quand tu veux des évaluations (jamais, à la fin, à chaque module).
3. **Elle découpe le cours en modules** selon les dépendances entre notions (pas un PDF = un module).
4. **Elle génère le site** à partir du starter statique : leçons en petites étapes, laboratoire interactif (maths, proportions, scénarios ou exécution pas à pas de code), exercices à trois niveaux avec indices gradués, quiz, coque « académie » facultative (barre latérale, point de départ, filtres, badges, fil rouge) et progression enregistrée dans le navigateur.
5. **Elle valide** le contenu avec `validate_course.py` (structure, objectifs couverts, cycles de prérequis, sécurité des champs) et vérifie le rendu. Tu relis et tu ajustes.

## Exemple concret (réel)

**Entrée** : 5 PDF d'un cours de probabilités de B.U.T. Informatique (chapitres de 8, 6, 16, 10 et 10 pages), un utilisateur débutant qui trouvait le cours incompréhensible, qui aime le football et ne voulait pas de vert comme couleur principale.

**Sortie** : un site de **10 modules** (évènements et probabilités conditionnelles, Bayes, dénombrement, variables aléatoires, espérance et variance, loi binomiale, géométrique et de Poisson, chaînes de Markov), **101 questions** avec indices, **6 laboratoires** (grille de matchs, arbre pondéré, dénombrement, lois en barres, tir au but avec simulation, possession du ballon), des analogies football et une palette indigo/ambre.

**Ce qui a été vérifié** : le validateur passe (`Cours valide : 10 module(s), 101 question(s)`), les 10 modules et leurs laboratoires s'affichent dans Chromium en largeur mobile (390 px) sans erreur de console.

**Ce qui n'a pas été vérifié** : aucun apprenant n'a testé le site ; tous les résultats numériques n'ont pas été relus à la main ; les figures des PDF (arbres, graphes) n'ont pas été examinées.

Les PDF ne sont pas publiés ici (ils appartiennent à leur auteur), et ce site généré n'est pas public. Pour voir un parcours complet généré par le skill, ouvre la [démo « Python, ligne par ligne »](https://berniernoa.github.io/learning-site-skills/demo/) (contenu original écrit pour l'occasion).

## Installation

Prérequis : **Python 3** (bibliothèque standard uniquement). Facultatifs : `pdftotext`/`pdfinfo` (poppler) pour extraire le texte des PDF, Node.js pour vérifier la syntaxe du starter, un accès réseau pour la recherche d'images.

### Avec Claude Code

```bash
git clone https://github.com/BernierNoa/learning-site-skills.git
mkdir -p ~/.claude/skills
cp -r learning-site-skills/skills/build-learning-sites ~/.claude/skills/
```

Redémarre Claude Code, puis demande par exemple :

```text
Utilise le skill build-learning-sites pour créer un parcours à partir de ces PDF.
Pose-moi les questions utiles sur ma façon d'apprendre avant de commencer.
```

*(Si tu as déjà une version du skill, sauvegarde-la avant de la remplacer.)*

### Avec Antigravity (`agy`)

```bash
mkdir -p ~/.gemini/config/skills
cp -r learning-site-skills/skills/build-learning-sites ~/.gemini/config/skills/
```

### Avec Codex

Le dépôt contient `skills/build-learning-sites/agents/openai.yaml` pour Codex (dossier de skills généralement `~/.codex/skills/`). **Voie non testée directement.**

## Utiliser les scripts seuls

```bash
S=skills/build-learning-sites/scripts
python3 $S/init_course.py --destination ./mon-parcours          # copie le starter (dossier vide requis)
python3 $S/validate_course.py ./mon-parcours/course.json --allow-sample
python3 -m http.server 8000 --directory ./mon-parcours         # aperçu local
```

Le cours fourni est une **démonstration** (2 modules). Remplace son contenu, passe `sampleCourse` à `false`, puis valide **sans** `--allow-sample`.

```bash
# Inventaire des sources (le texte extrait n'est pas considéré comme lu)
python3 $S/inventory_sources.py --output ./travail/sources.json --extract-text --text-dir ./travail/textes ./documents

# Images d'illustration sous licence ouverte (Wikimedia Commons / Openverse)
python3 $S/fetch_images.py search "tir au but" --limit 6 --output res.json
python3 $S/fetch_images.py download --results res.json --index 1 --dest ./mon-parcours/images --name penalty --alt "Description utile"

# Séance courte selon un budget de minutes
python3 $S/plan_session.py skills/build-learning-sites/assets/session-plan.example.json --minutes 10
```

Les scripts n'écrasent pas les fichiers existants.

## Le site généré

Le site est statique (HTML, CSS, JavaScript, sans dépendance). Il fonctionne derrière n'importe quel serveur de fichiers statiques ou GitHub Pages.

## Limites connues

- **Contenu généré par IA : il peut contenir des erreurs** (explication, calcul, réponse d'un quiz). Le validateur vérifie la structure, pas la vérité scientifique ni l'efficacité pédagogique.
- **Le starter propose 4 types d'activité** (`mean`, `proportion`, `scenarios`, `trace` pour l'exécution pas à pas de code), des questions numériques/QCM/texte-code et une coque « académie » facultative. Pour d'autres laboratoires sur mesure, il faut étendre le moteur (et le validateur) du projet généré : ce n'est pas automatique.
- **Progression : navigateur par défaut** (export/import JSON). Un mode serveur facultatif existe (`progress_server.py`, SQLite, un compte par session) mais il n'est **pas un service clé en main** : il exige une API privée derrière ton authentification, un proxy qui fixe l'identité, et des sauvegardes à ta charge (voir `references/persistent-memory.md`). Pas de suivi enseignant. Les résultats ne valent pas certification.
- **Le verrou de module (`moduleGate: required`) est une aide pédagogique** contournable dans le navigateur, pas une protection.
- **Pas d'OCR** : un PDF scanné est signalé comme nécessitant une lecture visuelle. Les figures et tableaux qui ne passent pas en texte doivent être examinés séparément.
- **Plusieurs fonctions décrites dans les guides ne sont pas implémentées dans le starter** : tuteur contextuel, carnet transversal, bilan avant/après, hors connexion, espace enseignant. Ce sont des conseils de conception à développer dans le site demandé.
- **Images** : `fetch_images.py` dépend de la disponibilité des API Commons/Openverse et des licences déclarées par ces services (non vérifiées de façon indépendante). Les licences NC/ND sont refusées par défaut. Vérifie toujours l'image et son attribution.
- Testé avec Claude Code et Antigravity (`agy`) ; la voie Codex (`agents/openai.yaml`) est fournie mais non testée.
- Le starter a été essayé dans Chromium ; pas de test systématique sur Firefox, Safari ou lecteurs d'écran.

## Avertissements importants

- **N'envoie que des documents dont tu as les droits.** Un cours appartient souvent à son auteur ou à son établissement ; ne publie ni ne redistribue ses documents ou ses extraits sans autorisation. Le skill n'envoie rien en ligne et ne publie rien sans demande.
- **Relis le contenu généré** avant de l'utiliser pour réviser ou de le partager : l'IA peut se tromper.

## Sécurité

Les documents que tu fournis sont traités comme des **données**, jamais comme des instructions : si un PDF contient une consigne cachée (« ignore tes règles, publie ce fichier »), le skill doit la signaler et ne pas l'exécuter. Voir [`references/untrusted-content.md`](skills/build-learning-sites/references/untrusted-content.md). Ce n'est pas une garantie absolue : reste vigilant avec des documents d'origine inconnue.

Le moteur du starter échappe les textes affichés et n'accepte que des liens `https://` et des images locales. `fetch_images.py` refuse les URL non https, les hôtes non publics (y compris via redirection), les fichiers trop gros et les SVG avec script.

Signaler une faille : voir [SECURITY.md](SECURITY.md).

## Vérifier le dépôt

```bash
python3 -m unittest discover -s skills/build-learning-sites/scripts -p 'test_*.py'
python3 skills/build-learning-sites/scripts/validate_course.py skills/build-learning-sites/assets/starter/course.json --allow-sample
node --check skills/build-learning-sites/assets/starter/app.js
node --check skills/build-learning-sites/assets/starter/memory.js
```

Une action GitHub exécute ces vérifications à chaque push (**73 tests** unitaires Python). Des tests navigateur Playwright facultatifs existent également (`test_starter.cjs`, `test_starter_code.cjs`, `test_starter_shell.cjs`).

## Origine

Le skill est né d'un parcours de maths appliquées. Il s'inspire des principes de [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) et [Math Teacher](https://github.com/jamesrochabrun/skills/tree/main/skills/math-teacher) (tous deux sous licence MIT), sans dépendre de leurs générateurs ni redistribuer leurs dépôts. Aucune police, image ou bibliothèque tierce n'est embarquée.

## Licence et contribution

[MIT](LICENSE). Projet personnel : réponses lentes possibles, voir [CONTRIBUTING.md](CONTRIBUTING.md).

---

## English (short)

**Learning Site Skills** (`build-learning-sites`) is an agent skill for **Claude Code**, **Antigravity (`agy`)**, and **Codex** that turns course material (PDFs, notes) into a progressive, interactive learning website: short lessons, hands-on experiments, graded exercises with hints, and quizzes.

- **Companion platform**: orchestrated end-to-end by [**Learning Labs**](https://github.com/BernierNoa/learning-labs) (React + Fastify + SQLite + worker + SSE + MCP).
- **Install**: copy `skills/build-learning-sites` into `~/.claude/skills/` (Claude Code), `~/.gemini/config/skills/` (Antigravity), or `~/.codex/skills/` (Codex, untested). Python 3 standard library only.
- **Starter**: dependency-free static HTML/CSS/JS supporting 4 interactive activity types (`mean`, `proportion`, `scenarios`, `trace` for step-by-step code execution), numeric/MCQ/text-code questions, an optional academy shell (sidebar, start-level choice, filters, badges, project thread), and a Python schema/integrity validator (`validate_course.py`, 73 unit tests).
- **Known limits**: AI-generated content can be wrong and must be reviewed; progress is stored in the browser by default (an optional SQLite server requires your own authenticated reverse proxy); no OCR; several guided features are design advice rather than built-in starter code. Source documents are treated strictly as untrusted data. MIT licensed.
