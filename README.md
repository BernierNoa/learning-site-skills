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
- Distinction entre lecture, pratique, réussite avec aide et réussite sans aide.
- Conservation des résultats lors des changements de questions, sans réinterpréter les anciens index.
- Interface responsive, navigation clavier, contrastes et mouvement réduit.
- Recommandations d’intégration dans un site existant, un hub ou un VPS.
- Starter statique fonctionnel et outils Python sans dépendance de paquet externe.

Les documents d’un utilisateur ne sont pas automatiquement publiés : l’inventaire et les textes extraits restent des fichiers de travail. La mise en ligne dépend de la demande et des accès réellement disponibles.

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

Le guide principal renvoie à treize références ciblées : entretien et échelle, corpus de sources, parcours, pédagogie, évaluation, interface, contrat de contenu, implémentation, qualité, mathématiques, preuves et remédiation, révisions et scénarios.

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

## Vérifier

```bash
python3 skills/build-learning-sites/scripts/test_course_tools.py
python3 skills/build-learning-sites/scripts/validate_course.py \
  skills/build-learning-sites/assets/starter/course.json --allow-sample
node --check skills/build-learning-sites/assets/starter/app.js
```

Les tests couvrent notamment les références d’objectifs et de sources, les cycles de prérequis, les réponses incohérentes, les petits et grands formats, l’inventaire et les écritures non destructives. Des essais navigateur du starter vérifient également l’adaptation, les indices, la reprise, la mise à jour du contenu et les vues responsive. Une validation structurelle ne constitue pas une preuve de vérité scientifique ou une certification d’accessibilité.

## Origine

Le skill synthétise l’expérience d’un parcours de maths appliquées à la prédiction vélo. Il s’inspire aussi des principes de [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) et [Math Teacher](https://github.com/jamesrochabrun/skills/tree/main/skills/math-teacher), sans dépendre de leurs générateurs ni redistribuer leurs dépôts. Les ressources et les limites sont détaillées dans [les scénarios](skills/build-learning-sites/references/scenarios.md#provenance).
