# Démo générée : « Python, ligne par ligne »

Un parcours complet de 3 modules (variables, conditions, boucles), produit avec le skill `build-learning-sites` à partir du starter. Il montre ce que donne le skill au-delà du starter : coque « académie », identité visuelle propre (`theme.css`), exécution pas à pas (`trace`), questions sur du code et tâche de transfert.

- **En ligne** : <https://berniernoa.github.io/learning-site-skills/demo/>
- **Contenu** : 3 modules, 20 questions, 3 laboratoires pas à pas, 1 tâche ouverte. Texte et exemples écrits pour cette démo (aucun document tiers).
- **Fichiers** : `course.json` (contenu), `theme.css` (identité), `build_course.py` (générateur).

## Ce qui a été vérifié

- `validate_course.py` passe sans `--allow-sample`.
- Chaque extrait de code des leçons, exercices et quiz est **exécuté** par `build_course.py`, qui compare la sortie à la réponse attendue : une réponse fausse fait échouer la génération (et le CI).
- Rendu testé dans Chrome (bureau, mobile 390 px, mode sombre) : navigation, traces pas à pas, saisie d'une réponse, aucune erreur JavaScript.
- Contrastes du thème contrôlés (≥ 4,5:1 pour le texte, ≥ 3:1 pour les contrôles) en clair et en sombre.

## Ce qui n'a pas été vérifié

- Aucun apprenant n'a testé ce parcours ; l'efficacité pédagogique n'est pas mesurée.
- Pas de test sur Firefox, Safari ni lecteur d'écran.

## Régénérer

```bash
python3 demo/build_course.py demo/course.json
python3 skills/build-learning-sites/scripts/validate_course.py demo/course.json
```

Le déploiement (voir `.github/workflows/pages.yml`) publie le starter à la racine du site et cette démo sous `/demo/`, en réutilisant le même moteur : seuls `course.json` et `theme.css` diffèrent.
