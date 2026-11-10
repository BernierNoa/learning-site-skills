# Learning Site Skills

Un skill Codex pour transformer une notion, un objectif de projet ou un corpus de documents en site d’apprentissage progressif, interactif et accessible.

Le skill principal est **`build-learning-sites`**, affiché comme **Learning Site Studio**.

## De la petite notion au gros parcours

Le format est choisi selon le besoin :

- **Micro-notion** : une idée, un exemple, une interaction utile et une vérification courte.
- **Module ciblé** : une méthode, des prérequis, des exercices et une application nouvelle.
- **Parcours** : plusieurs compétences organisées selon leurs dépendances.
- **Corpus volumineux** : inventaire des PDF ou autres sources, lecture traçable, concepts dédupliqués, couverture vérifiée et modules adaptés.

Le nombre de documents ne fixe pas le nombre de modules. Les questions sur le but, le niveau déclaré, le temps et les préférences d’apprentissage sont proportionnées et réutilisent ce qui est déjà connu. Les préférences ne sont pas traitées comme un diagnostic définitif.

## Ce que le skill guide et fournit

- Objectifs observables, prérequis et carte de couverture.
- Explications accessibles, analogies pertinentes et exemples décomposés.
- Expériences interactives, exercices progressifs, indices et corrections expliquées.
- Difficulté ajustable selon les réponses et choix manuel des niveaux.
- Bilan par objectif et retour direct à la leçon utile après une erreur.
- Défis ouverts facultatifs, avec brouillon sauvegardé et grille d’auto-évaluation explicite.
- Consignes pour des retours actifs et un transfert au-delà de la première séance.
- Aide « Je bloque ici », raccourcis sur des acquis vérifiés et séances selon le temps disponible.
- Recherche d’erreurs, carnet personnel et comparaison avant/après sur des cas nouveaux.
- Préparation d’examens à partir des attentes disponibles et décodage des consignes.
- Recherche avec les mots de l’apprenant et suivi de l’impact des PDF modifiés.
- Fiches à emporter, hors connexion et espace de préparation enseignant selon le besoin.
- Distinction entre lecture, pratique, réussite avec aide et réussite sans aide.
- Conservation des résultats lors des changements de questions, sans réinterpréter les anciens index.
- Interface responsive, navigation clavier, contrastes et mouvement réduit.
- Recommandations d’intégration dans un site existant, un hub ou un VPS.
- Starter statique fonctionnel, export/import et mémoire serveur SQLite facultative avec conflits de révision.
- Seuil entier par module (`passCount`), bilan final avec couverture des objectifs et validations restaurées sans score inventé.
- Outils Python sans dépendance de paquet externe.

Les documents d’un utilisateur ne sont pas automatiquement publiés : l’inventaire et les textes extraits restent des fichiers de travail. La mise en ligne dépend de la demande et des accès réellement disponibles.

Ces ressources guident la conception, selon l’utilité et la taille du parcours. Le starter fournit un exercice « trouve l’erreur » et le dépôt fournit un planificateur de séances utilisable. Le tuteur contextuel, les raccourcis de parcours, le carnet transversal et le bilan avant/après sont des fonctions à développer dans le site demandé ; ils ne sont pas annoncés comme déjà présents dans la démonstration.

Les guides [examens et consignes](skills/build-learning-sites/references/exam-and-instructions.md), [recherche](skills/build-learning-sites/references/learner-search.md), [évolution des PDF](skills/build-learning-sites/references/source-updates.md), [fiches et hors connexion](skills/build-learning-sites/references/portable-learning.md) et [préparation enseignant](skills/build-learning-sites/references/teacher-workspace.md) détaillent les six extensions complémentaires, avec exemples, choix d’implémentation et critères de vérification. Le starter ne fournit pas ces nouvelles fonctions : elles sont à réaliser si le projet les retient. Une préparation d’examen n’est pas annoncée comme officielle sans critères fournis, et l’inventaire des sources ne prétend pas effectuer une analyse automatique des changements.

## Installer dans Codex

Copier le dossier [`skills/build-learning-sites`](skills/build-learning-sites) dans votre répertoire de skills, généralement `~/.codex/skills/`. Si une version existe déjà, la sauvegarder avant de la remplacer. Le fichier d’entrée est [`SKILL.md`](skills/build-learning-sites/SKILL.md).

La découverte automatique reste autorisée par défaut. L’invocation explicite est :

```text
$build-learning-sites
```

## Exemples de demandes

```text
Utilise $build-learning-sites pour m’expliquer une petite notion : la médiane.
Je débute et je préfère manipuler un exemple plutôt que lire un long cours.
```

```text
Utilise $build-learning-sites pour créer un parcours à partir de ces dix PDF.
Commence par repérer les notions et les prérequis. Demande-moi ce que je veux
savoir faire et comment je préfère apprendre, puis adapte les modules.
```

```text
Utilise $build-learning-sites pour revoir cette plateforme de formation.
Garde les comptes et les résultats existants. Améliore la pédagogie,
les indices, la difficulté et l’interface mobile.
```

Le skill ne fixe ni huit modules, ni cinq questions, ni le football comme analogie. Il fonctionne aussi avec d’autres thèmes et s’adapte à l’architecture existante.

## Ressources

Le guide principal renvoie à vingt et une références ciblées, à lire seulement selon le besoin. Sa table de ressources oriente vers le parcours, la pédagogie, le corpus, le suivi, l’interface et les fonctions complémentaires choisies.

Le starter contient deux modules de démonstration complets. Il propose des leçons, des expériences, une banque d’exercices, des quiz et un stockage versionné. Son contenu est explicitement marqué comme exemple. Pour un projet réel, l’adapter plutôt que publier la démonstration comme le cours demandé.

```bash
python3 skills/build-learning-sites/scripts/init_course.py --destination ./mon-parcours
python3 skills/build-learning-sites/scripts/validate_course.py ./mon-parcours/course.json --allow-sample
python3 -m http.server 8000 --directory ./mon-parcours
```

Après remplacement des exemples par le vrai contenu et modification de `sampleCourse`, valider sans `--allow-sample`.

### Inventorier des sources

```bash
python3 skills/build-learning-sites/scripts/inventory_sources.py \
  --output ./travail/sources.json \
  --extract-text --text-dir ./travail/textes \
  --chunk-pages 5 ./documents
```

Pour les PDF, l’extraction utilise `pdfinfo` et `pdftotext` uniquement s’ils sont déjà disponibles. Aucun outil n’est installé automatiquement, aucun OCR n’est prétendu réalisé et aucun document n’est envoyé en ligne par ce script. L’extraction n’est pas comptée comme lecture.

### Récupérer des images d’illustration

```bash
python3 skills/build-learning-sites/scripts/fetch_images.py search "tir au but" --limit 6 --output res.json
python3 skills/build-learning-sites/scripts/fetch_images.py download --results res.json --index 1 --dest ./mon-parcours/images --name penalty --alt "Description utile"
```

`fetch_images.py` cherche des images sous licence ouverte (Wikimedia Commons, Openverse), les copie en local avec crédits (`credits.json`) et renvoie l'objet `figure` à placer dans une leçon. Voir `references/illustrations.md` et `references/personalization-and-questions.md`.

### Préparer une séance courte

```bash
python3 skills/build-learning-sites/scripts/plan_session.py \
  skills/build-learning-sites/assets/session-plan.example.json --minutes 10
```

L’outil ordonne les unités et leurs prérequis, puis retient un début de parcours cohérent dans le budget estimé. Il ne coupe pas les activités, ne valide pas de compétence et n’envoie aucune notification. `--target` cible une unité, `--completed` indique une unité déjà terminée et `--output` écrit dans un nouveau fichier sans écrasement. Ces trois options sont facultatives ; les deux premières sont répétables. Le [guide des séances](skills/build-learning-sites/references/paths-and-sessions.md) décrit le format et les limites.

## Vérifier

```bash
python3 -m unittest discover -s skills/build-learning-sites/scripts -p 'test_*.py'
python3 skills/build-learning-sites/scripts/validate_course.py \
  skills/build-learning-sites/assets/starter/course.json --allow-sample
node --check skills/build-learning-sites/assets/starter/app.js
```

Les tests Python couvrent notamment les références d’objectifs et de sources, les cycles de prérequis, les réponses incohérentes, les petits et grands formats, l’inventaire, les budgets de séance et les écritures non destructives. Des essais navigateur du starter vérifient également l’adaptation, les indices, la reprise, la mise à jour du contenu et les vues responsive. Une validation structurelle ne constitue pas une preuve de vérité scientifique ou une certification d’accessibilité.

## Origine

Le skill synthétise l’expérience d’un parcours de maths appliquées à la prédiction vélo. Il s’inspire aussi des principes de [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) et [Math Teacher](https://github.com/jamesrochabrun/skills/tree/main/skills/math-teacher), sans dépendre de leurs générateurs ni redistribuer leurs dépôts. Les ressources et les limites sont détaillées dans [les scénarios](skills/build-learning-sites/references/scenarios.md#provenance).

## Mémoire persistante et évaluations

Le mode navigateur reste le défaut. `init_course.py --storage server --endpoint /api/learning/progress` prépare le mode serveur ; le déploiement exige une API privée derrière l’authentification existante. Voir [mémoire persistante](skills/build-learning-sites/references/persistent-memory.md) pour SQLite, sauvegardes, migration, conflits, export/import et restauration. Aucun service n’est démarré par l’initialiseur.

`passCount: 2` dans un module à trois questions exprime exactement 2/3. `passRatio` reste accepté pour les cours existants. Le mode d’évaluation finale exige un dernier module avec quiz, les prérequis de tous les modules précédents et des références `assesses` couvrant leurs objectifs. La couverture déclarée est vérifiée structurellement ; l’adéquation pédagogique des questions reste à relire.

Les tests navigateur sont facultatifs et utilisent une installation Playwright existante :

```bash
node skills/build-learning-sites/scripts/test_starter.cjs
# ou PLAYWRIGHT_MODULE=/chemin/vers/playwright node skills/build-learning-sites/scripts/test_starter.cjs
```

Ils vérifient les seuils, prérequis, restaurations, changements de questions, modes sans quiz/bilan final, reprise, conflits et erreurs réseau. Le serveur de test simule l’authentification ; l’intégration réelle doit vérifier sa session sur l’API. Les tests Python exercent le backend HTTP réel et SQLite.
