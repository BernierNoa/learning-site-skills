# Adapter le format et écouter l’apprenant

## Décider de la bonne taille avant de produire des écrans

La taille du corpus n’est ni la difficulté ni le nombre de modules. Dix PDF peuvent répéter trois idées ; deux pages peuvent contenir un raisonnement difficile. Faire une carte des compétences, puis choisir le format.

| Besoin réel | Format possible | Ce qui compte |
|---|---|---|
| Une petite notion, un doute précis | Fiche interactive ou micro-module | une idée, un exemple, une manipulation utile, une ou quelques vérifications |
| Une méthode à savoir refaire | Module ciblé | prérequis nécessaires, exemple travaillé, exercices variés, transfert |
| Plusieurs notions dépendantes | Parcours | progression cohérente, retours aux prérequis, synthèses et évaluations locales |
| Corpus long, plusieurs documents ou PDF | Parcours structuré ou académie | inventaire, lecture traçable, concepts dédupliqués, couverture vérifiée, recherche ou navigation adaptée |

Les volumes sont des décisions, pas des quotas : ne pas imposer quatre étapes, trois difficultés ou cinq questions à une toute petite notion. Inversement, une page de résumé et un QCM ne remplacent pas un parcours de plusieurs centaines de pages.

Pour un petit besoin, éviter un écran d’inscription, une longue enquête, une sidebar de dix rubriques et un suivi de points disproportionné. Une question de préférence et un prototype clair peuvent suffire.

## Questions utiles, courtes et facultatives quand possible

Réutiliser les réponses déjà connues. Poser volontiers des questions pour personnaliser : voir [Questions et personnalisation](personalization-and-questions.md) pour la posture, les domaines utiles et les boucles de retour. Les regrouper, continuer l’inventaire ou le travail indépendant pendant l’attente, et proposer un défaut explicite si l’utilisateur préfère commencer immédiatement.

### Premier échange, à adapter

1. **But** : « À la fin, voulez-vous surtout comprendre l’idée, savoir refaire des exercices, réussir un examen ou réaliser un projet ? »
2. **Point de départ** : « Vous repartez de zéro, avez quelques bases, ou voulez surtout approfondir ? »
3. **Préférence pratique** : « Qu’est-ce qui vous aide le plus pour commencer : exemples concrets, schémas à manipuler, explications écrites, exercices guidés ou audio si disponible ? Vous pouvez mélanger. »

Si la taille du parcours le justifie, demander ensuite : durée des séances, échéance, sujets d’analogie appréciés, niveau de détail, mode guidé ou exploration libre, accès mobile/hors ligne et contraintes de lecture ou d’interaction **que la personne souhaite partager**.

Ne pas demander des informations médicales ni assigner une étiquette de « style d’apprentissage ». Une préférence déclarée sert à choisir la présentation ; la compréhension se vérifie par les réponses et les productions. Ne pas supposer qu’une personne doit apprendre exclusivement avec son format préféré.

## Un profil de travail explicite et modifiable

Garder un profil bref, dans les documents de conception ou l’état adapté du produit :

```json
{
  "goal": "réaliser un projet",
  "startingPoint": "débutant déclaré",
  "sessionMinutes": 20,
  "preferredEntry": ["exemples concrets", "manipulations"],
  "analogyInterests": ["football"],
  "guidance": "pas à pas",
  "detail": "progressif",
  "assumptions": ["niveau exact non mesuré"]
}
```

Ne pas publier ce profil personnel dans un dépôt ni le synchroniser à un tiers sans nécessité et autorisation. Pour un site personnel, les préférences peuvent rester locales au navigateur. Un formulaire de préférences est une fonctionnalité à construire seulement si le site en a réellement besoin ; interroger l’utilisateur pendant la conception peut suffire.

## Adapter séparément quatre dimensions

- **Étendue** : quels objectifs sont inclus, facultatifs ou reportés ?
- **Granularité** : une idée par carte, une méthode par module, des projets de synthèse entre blocs.
- **Accompagnement** : vocabulaire, exemples travaillés, étapes visibles, indices.
- **Difficulté** : complexité du raisonnement, des données et du transfert, pas seulement des nombres plus grands.

Une personne peut vouloir une vue d’ensemble rapide et revenir ensuite sur les calculs. Proposer un chemin court et des approfondissements plutôt que dupliquer tous les cours.

## Ajuster pendant l’apprentissage

Partir des préférences et du niveau déclaré ; observer ensuite les résultats. Si les erreurs sont surtout du vocabulaire, expliquer les mots plutôt que réduire tous les nombres. Si un raisonnement est correct mais le calcul faux, ne pas conclure à l’échec du concept.

Proposer régulièrement un choix simple : « Un autre exemple ? Une explication plus visuelle ? Un défi ? » Ne pas interrompre chaque réponse avec une enquête.

Si un long parcours ne tient pas en une passe de travail, garder un état de couverture et des fichiers intermédiaires cohérents. Compléter les modules annoncés dans le périmètre autorisé, ou signaler concrètement ce qui reste à lire et à produire. Ne pas confondre limite de contexte et autorisation de livrer un parcours incomplet comme complet.

## Utiliser les préférences dans les fonctions du parcours

Selon le but et le temps déclaré, choisir parmi [raccourcis et séances](paths-and-sessions.md), [aide sur un passage](contextual-help.md) et [carnet ou comparaison de progrès](notebook-error-hunting-and-progress.md). Demander uniquement les préférences qui changent le produit ; ne pas ajouter six fonctions systématiques à une seule petite notion.
