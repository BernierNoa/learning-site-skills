# Contribuer

C'est un **projet personnel**, maintenu sur mon temps libre : les réponses aux issues et aux pull requests peuvent être **lentes**, voire absentes. Il n'y a aucun engagement de support.

- Pour un bug ou une idée, ouvre une issue en décrivant la situation et ce que tu attendais.
- Pour une pull request, garde-la petite et ciblée, et lance les vérifications :

```bash
python3 -m unittest discover -s skills/build-learning-sites/scripts -p 'test_*.py'
python3 skills/build-learning-sites/scripts/validate_course.py skills/build-learning-sites/assets/starter/course.json --allow-sample
node --check skills/build-learning-sites/assets/starter/app.js
```

- N'ajoute jamais de secret, de document de cours, ni de contenu dont tu n'as pas les droits.
- Les failles de sécurité : voir [SECURITY.md](SECURITY.md).

En contribuant, tu acceptes que ta contribution soit publiée sous la licence MIT du dépôt.
