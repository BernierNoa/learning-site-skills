# Évaluer, aider et adapter

## Contrat d’une question

Une question réutilisable possède un identifiant et une révision stables, un objectif, une difficulté locale, une consigne, des données suffisantes, une réponse vérifiée et une correction expliquée. Ajouter une tolérance numérique, une unité, des indices et les confusions visées lorsque c’est utile.

Pour les choix multiples, les distracteurs doivent correspondre à de vraies erreurs possibles. Éviter la bonne réponse beaucoup plus longue, les formulations ambiguës, les doubles négations et les alternatives absurdes. Si plusieurs réponses sont acceptables, le moteur doit le permettre ou la consigne doit lever l’ambiguïté.

Pour une question numérique : préciser l’arrondi attendu, l’unité et la tolérance. Une valeur vide n’est pas zéro. Une saisie invalide n’est pas une erreur de connaissance. Accepter le séparateur décimal adapté à la langue, et le signe moins quand il est pertinent.

## Trois usages à ne pas confondre

- **Repérage** : quelques questions pour suggérer un départ. Ne pas diagnostiquer un niveau général avec trois items.
- **Entraînement** : essais, erreurs et aides servent à apprendre. La correction peut être immédiate.
- **Vérification autonome** : nouveaux cas, aide non consultée, consigne qui couvre l’objectif visé. Le résultat apporte une preuve plus forte, toujours limitée.

Des points de pratique et un score de quiz peuvent coexister, mais ne mesurent pas la même chose. Une visite ne devient pas une compétence acquise.

## Adaptation explicable

Une règle simple est souvent suffisante :

```text
par compétence/module : niveau courant, suite de réussites, résultats récents
saisie invalide : ne rien changer au niveau
réussite : ajouter à la suite ; après k réussites, proposer le niveau suivant
échec : remettre la suite à zéro ; proposer plus simple ou plus décomposé
aide ou solution consultée : garder la trace ; proposer ensuite un exemple neuf
choix manuel : autorisé, borné aux niveaux disponibles
```

`k = 2` est un défaut possible, pas une vérité pédagogique universelle. Choisir le seuil selon le nombre et la qualité des questions. Ne pas monter de niveau après une réponse copiée à l’écran comme s’il s’agissait d’une réussite indépendante.

L’adaptation doit être locale : échouer sur une décimale ne doit pas verrouiller les huit modules. Si le niveau le plus simple reste difficile, proposer une représentation différente ou un prérequis, pas une boucle infinie de la même question.

## Aides et résultats

Conserver par tentative : question/révision, réponse, résultat, plus haut indice vu, solution révélée, instant de réponse. Le moteur peut afficher : terminé, réussi avec aide, réussi sans aide sur cet essai. Aucun de ces états ne certifie à lui seul une maîtrise durable.

Les aides ne doivent pas être cachées pour protéger une métrique. Si le produit donne autant de points avec aide, le dire ; conserver tout de même la distinction dans les preuves de compréhension.

Une nouvelle tentative ne supprime pas l’ancien meilleur score. Mais un changement de question ou de correction peut rendre un score ancien non comparable : conserver son historique, l’afficher comme résultat d’une version antérieure, et éviter de le reclasser silencieusement.

## Génération d’exercices

Choisir entre banque d’items rédigés et générateur arithmétique déterministe. La banque est souvent meilleure pour l’interprétation et les pièges conceptuels ; le générateur sert aux calculs répétitifs.

Pour un générateur :

1. Définir les bornes et les unités ; éviter divisions par zéro, résultats impossibles, doublons de réponses et arrondis contradictoires.
2. Calculer réponse et correction à partir des mêmes données.
3. Stocker les valeurs générées avec la tentative ; un rechargement ne doit pas changer la question déjà répondue.
4. Tester bornes, signes et décimales indépendamment du texte produit.
5. Utiliser des opérations explicites ou un parseur adapté, jamais `eval` sur du texte saisi.

Changer les nombres ne suffit pas à prouver le transfert. Ajouter des questions d’interprétation et des contextes nouveaux.

## Récompenses sans pression

Récompenser une première découverte, une pratique régulière volontaire, une progression ou une compétence vérifiée. Ne pas distribuer des points illimités à chaque clic ou rechargement. Les badges décrivent une action observable : « trois expériences explorées », pas « expert en statistiques ».

Éviter vitesse obligatoire, perte de série punitive, classements publics et notifications par défaut. Les animations de célébration doivent rester discrètes, interrompables et compatibles avec le mouvement réduit.

## Application dans le starter

Le starter calcule un score sur le dernier essai terminé et distingue les bonnes réponses aidées des bonnes réponses indépendantes. Les exercices adaptatifs montent après deux réussites indépendantes et redescendent après une erreur. La consultation d’une solution ne déclenche pas une montée de niveau. Le niveau manuel reste disponible.

Le quiz possède un seuil configurable, mais n’est pas présenté comme une certification. Une question de la banque peut être revue ; ne pas présenter cela comme un examen sécurisé ou un ensemble infini d’exercices nouveaux.

## Après le score

Utiliser le [bilan par objectif et la remédiation](evidence-and-remediation.md) pour choisir la prochaine aide. Pour un projet ou une réponse libre, choisir une grille de critères et un évaluateur honnêtement annoncé. Le défi ouvert du starter est une auto-évaluation locale ; il ne modifie pas le score du quiz.

Pour les compétences de raisonnement, prévoir si utile un exercice de [recherche d’erreur](notebook-error-hunting-and-progress.md). Une comparaison de départ et de fin doit porter sur des objectifs et conditions comparables, avec des cas nouveaux et les aides visibles ; ne pas confondre progression d’un score et évolution générale du niveau.

Pour un objectif d’examen, lire [examens et consignes](extensions.md#examens-et-consignes) : partir des attentes disponibles, définir les critères et distinguer difficulté de la notion, compréhension du verbe de consigne et erreur de calcul. Le quiz du starter ne constitue pas à lui seul un simulateur d’épreuve.
