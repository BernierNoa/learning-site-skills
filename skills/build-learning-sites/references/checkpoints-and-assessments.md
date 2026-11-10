# Vérifications de passage et évaluations : demander quand et combien

Le rythme des vérifications fait partie de la personnalisation. Certains veulent avancer librement, d'autres un contrôle avant de continuer, d'autres un bilan final. **Demander**, puis appliquer ([questions](personalization-and-questions.md)).

## Deux décisions distinctes

1. **Vérification de passage** : faut-il réussir un petit contrôle pour passer au module suivant ?
2. **Moment des évaluations** : jamais, à la fin du parcours, ou à la fin de chaque module ?

Ne pas les confondre : on peut vouloir des évaluations à chaque module sans aucun verrou, ou un bilan final seul.

## Poser les questions (une seule fois)

Proposer des choix concrets, avec une recommandation :

- « Pour passer d'un module au suivant, préfères-tu : **aucune vérification** (tout reste ouvert), **un conseil** (on te recommande de réussir un mini-test mais rien n'est bloqué), ou **une vérification obligatoire** ? »
- Si vérification : « Combien de questions par module ? (par exemple 3 à 5) et quel seuil ? (par exemple 2 sur 3) »
- « Quand veux-tu des évaluations : **jamais**, **seulement à la fin**, ou **à la fin de chaque module** ? »

Recommandation par défaut quand la personne n'a pas de préférence : évaluation à chaque module, vérification de passage **conseillée** (non bloquante). Un verrou bloquant n'est utile que si la personne le demande ou si le parcours le justifie (prérequis stricts, préparation d'examen) : il peut frustrer et pousse à chercher les réponses. Toujours permettre de refaire une vérification autant que nécessaire.

## Réalisation dans le contrat

| Choix | Réglage du cours | Effet |
|---|---|---|
| Évaluation à chaque module | `assessments: "each-module"` (défaut) | chaque module a un quiz couvrant tous ses objectifs |
| Jamais | `assessments: "never"` | aucun quiz ; les objectifs doivent être couverts par des exercices ; l'onglet « Se tester » disparaît |
| Seulement à la fin | `assessments: "end"` | modules sans quiz, plus un module-bilan (prérequis = les modules à vérifier) dont le quiz revisite les objectifs de tout le parcours ; seul le dernier module porte un quiz, et ses questions couvrent explicitement les objectifs de tous les modules précédents avec `assesses` |
| Aucune vérification de passage | `moduleGate: {"mode": "none"}` (défaut) | tout reste ouvert |
| Conseil | `moduleGate: {"mode": "recommended"}` | un message propose de réussir le quiz du prérequis, sans bloquer |
| Obligatoire | `moduleGate: {"mode": "required"}` | un module s'ouvre quand le quiz de chacun de ses **prérequis** atteint son `passCount` (ou `passRatio` si le nombre n’est pas précisé) |

- Le **mini-test de passage** est le quiz du module : le régler à 3 à 5 questions et un `passCount` dans chaque module (par exemple `"passCount": 2` pour 2 bonnes réponses sur 3). Sans ce champ, le seuil historique `passRatio` reste appliqué : `0.67` exige **3 sur 3**, car 2/3 est inférieur à 0,67. Les questions du quiz sont indépendantes des exercices d'entraînement, avec aide possible mais comptée comme réussite accompagnée.
- Le verrou s'appuie sur les `prerequisites` : bien les renseigner. `moduleGate` différent de `none` exige `assessments: "each-module"` (le validateur le vérifie).
- `moduleGate: required` ne protège rien côté sécurité : c'est une aide pédagogique dans le navigateur, contournable. Ne pas le présenter comme une certification.

## Concevoir de bonnes évaluations

- Chaque objectif est évalué par au moins une question qui demande **de faire**, avec de nouveaux cas, pas une question déjà vue dans les exercices. Voir [évaluation et adaptation](assessment.md).
- Un mini-test de 3 questions ne diagnostique pas un niveau : l'annoncer comme un point de contrôle, et relier un échec à la leçon à revoir (`reviewLessonId`) plutôt qu'à un jugement sur la personne.
- Un bilan final couvre tous les modules visés, varie les difficultés, et dit clairement quels objectifs sont revisités ; il ne remplace ni un examen officiel ni une certification.
- Pour « jamais » : proposer quand même, sans pression, des défis ouverts à auto-évaluer ou des exercices à indices, pour que l'apprenant puisse vérifier sa compréhension s'il le souhaite.
- Après l'évaluation : afficher les objectifs à reprendre et un chemin court vers les leçons utiles, sans verrouiller le reste quand la personne a choisi « conseil » ou « aucun ».

## Rester cohérent dans le temps

Si la personne change d'avis (« finalement je veux un test à chaque module »), modifier les réglages, régénérer les quiz manquants et revalider ; ne pas supprimer les résultats déjà enregistrés sans l'annoncer.

## Décrire la couverture du bilan final

En mode `end`, seul le dernier module a un quiz. Ses `prerequisites` incluent directement tous les modules précédents. Chaque question reste rattachée à un objectif du bilan via `objectiveId` et peut ajouter :

```json
"assesses": [{"moduleId": "moyenne", "objectiveId": "calculer"}]
```

Le validateur exige que l’ensemble des questions du bilan référence ainsi chaque objectif des modules précédents. Il rejette les références inconnues et les doublons dans une question. Cette couverture déclarée doit être relue : une référence ne prouve pas que la question mesure bien l’objectif. Le moteur conserve ces références dans la signature des questions ; changer la couverture ne réutilise pas silencieusement l’ancien résultat.

## Restaurer une validation sans inventer un score

Dans la progression du module, `restored: {signature, reason, date}` indique une validation restaurée explicitement. `signature` est la signature courante du quiz, `reason` explique la restauration et `date` est une date ISO `YYYY-MM-DD`. L’interface affiche cette origine séparément du résultat mesuré. Ne pas remplir de réponses ni de score pour simuler une réussite. Une restauration ne débloque plus les prérequis si la signature change ; conserver l’enregistrement pour l’historique.
