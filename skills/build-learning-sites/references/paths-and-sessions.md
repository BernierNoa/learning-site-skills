# Raccourcis utiles et séances à taille humaine

## Reconnaître ce qui est déjà connu

Une déclaration comme « je connais les fractions » oriente le départ mais ne prouve pas tous les objectifs qui en dépendent. Si cela change sensiblement le parcours, proposer une vérification courte avec des exemples nouveaux et les critères adaptés.

Distinguer les états : non examiné, déclaré connu, réussi avec aide, réussite sans indice observée, à revoir et passé volontairement. Un module sauté par choix n’est pas enregistré comme un module réussi.

Proposer un raccourci, ne pas imposer une décision opaque : « Ce repère semble acquis sur cet exercice ; voulez-vous passer à son application ? ». Les leçons restent consultables. Si une difficulté apparaît, proposer le prérequis ciblé sans remettre tout le parcours à zéro.

Le chemin court doit préserver l’objectif final et les prérequis réellement nécessaires. Ne pas sauter une compétence entière grâce à une bonne moyenne sur des questions plus faciles ou portant sur d’autres objectifs.

## Demander un budget de séance quand c’est utile

Réutiliser le temps déjà déclaré. Sinon, offrir un choix simple comme 10, 20 ou 30 minutes et une option libre, sans prétendre que ces durées conviennent universellement.

Une séance courte doit rester une unité de sens : une idée, une exploration et un essai, ou une activité plus longue dont le point de reprise est explicite. Ne pas couper une démonstration au milieu d’une étape ni imposer un compte à rebours.

Les temps sont des estimations d’activité, pas une garantie de durée ni une limite de compréhension. L’utilisateur peut continuer, ralentir ou s’arrêter. Une séance de dix minutes ne signifie pas dix minutes pour maîtriser la notion.

## Modèle d’unités pour planifier

Pour un grand parcours, décrire des unités atomiques avec identifiant stable, titre, estimation de durée et dépendances. Une unité peut être une micro-leçon, une expérience, un exercice, une vérification ou un morceau de projet. Une petite notion n’a pas besoin de tout ce dispositif.

Le helper facultatif `scripts/plan_session.py` consomme un plan séparé du contenu du site :

```bash
python3 <skill>/scripts/plan_session.py <plan.json> --minutes 10
python3 <skill>/scripts/plan_session.py <plan.json> --minutes 15 --target moyenne-check --completed moyenne-idee
```

Un exemple complet se trouve dans `assets/session-plan.example.json`. Les unités décrites doivent correspondre au parcours réellement disponible ; le helper ne vérifie pas le contenu de la leçon à leur place.

Le fichier est un objet JSON avec `schemaVersion: 1` et une liste non vide `units`. Les champs racine facultatifs sont `id`, `description` et `samplePlan` (booléen). Chaque unité contient exactement `id`, `title`, `minutes` (nombre strictement positif et fini) et `requires` (liste d’identifiants de prérequis). Les identifiants sont uniques, sans espaces, composés de lettres, chiffres, points, tirets ou soulignés et commencent par une lettre ou un chiffre. Les dépendances manquantes et les cycles sont refusés.

Le helper valide les dépendances, ordonne les unités nécessaires et retient un préfixe cohérent dans le budget. Il ne coupe pas une unité et ne prétend pas calculer un parcours optimal. Les unités déclarées terminées sont des entrées du planificateur, pas une certification de compétence. Pour un raccourci décidé d’après une vérification, conserver cette preuve séparément.

Si la prochaine unité ne tient pas, le résultat propose le temps estimé du prochain bloc. Il n’insère pas une activité dépendante en sautant son prérequis pour remplir artificiellement le temps restant. La liste restante sert de point de reprise ; elle ne doit pas être marquée terminée au simple affichage du plan.

Le script écrit seulement si `--output` est demandé et refuse d’écraser un fichier. Il ne crée pas d’événement, de notification ni de tâche planifiée.

La sortie JSON fournit `selected`, `estimatedMinutes`, `remainingUnitIds` et `nextUnit` (ou `null`), avec la durée estimée du prochain bloc. Les états sont `planned` (au moins une unité retenue), `needs-larger-block` (la première unité requise dépasse le budget) et `nothing-to-plan` (aucune unité restante pour les cibles indiquées). Aucun état ne signifie « compétence maîtrisée ». Sans cible explicite, toutes les unités sont visées ; une déclaration terminée sur une unité ne déclare pas automatiquement ses ancêtres terminés pour les autres cibles.

## Reprendre sans friction

À la fin de la séance, montrer une synthèse brève : ce qui a été travaillé, la question encore ouverte et le prochain point utile. Sauvegarder l’unité, l’étape et les données de l’exercice si le moteur les gère. Le retour peut commencer par un rappel actif facultatif, pas par un questionnaire d’entrée répété.

Si le corpus ou la version des unités change, vérifier que le point de reprise et les dépendances restent valides. Ne pas interpréter un ancien identifiant contre un autre contenu.

## Vérifier

Tester un petit budget, une unité plus longue que la séance, un prérequis non terminé, un objectif ciblé, un raccourci volontaire, une durée invalide, un cycle, une reprise après interruption et un utilisateur qui revient sur une leçon passée. Vérifier les cas limites de durée ; ne pas déclarer un déficit pédagogique sur la base d’un dépassement de temps.
