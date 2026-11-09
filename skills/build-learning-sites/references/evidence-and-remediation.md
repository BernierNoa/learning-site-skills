# Du score à l’aide utile

## Observer une compétence, pas seulement une note

Un résultat global peut masquer un objectif non compris. Afficher, quand le parcours le justifie, les résultats par objectif : cas essayés, réponses correctes sans indice, réussites avec aide, erreurs et prochaine action utile.

Ne pas fusionner toutes les tentatives pour fabriquer une réussite parfaite : le détail d’un essai et le meilleur résultat comparable répondent à des questions différentes. Ne pas transformer une unique réponse correcte en « compétence maîtrisée ». Un objectif important mérite plusieurs situations, dont au moins une nouvelle application.

Pour une petite notion, une phrase peut suffire : « Le calcul est juste ; reste à expliquer ce que la moyenne ne garantit pas. » Une académie peut proposer une carte de compétences, avec son niveau de preuve explicite. Ne pas imposer cette carte à tous les produits.

## Choisir une intervention selon l’obstacle

| Observation | Hypothèse à vérifier | Aide utile |
|---|---|---|
| L’opération est correcte mais le résultat numérique est faux | calcul, signe ou priorité | décomposer les opérations, garder le même concept |
| Le dénominateur est toujours le total général | groupe de référence mal identifié | montrer visuellement les cas conservés et exclus |
| La personne réussit seulement après la solution | appui encore nécessaire | nouvel exemple avec aide plus légère, sans pénalité |
| La réponse est juste mais la justification contredit le résultat | hasard, mémorisation ou formulation ambiguë | demander une courte explication et un contre-exemple |
| Plusieurs erreurs persistent au premier niveau | prérequis manquant ou explication inadaptée | changer de représentation ou proposer un prérequis ciblé |
| Réussite immédiate sur un cas connu, échec dans un nouveau contexte | transfert non établi | comparer ce qui reste invariant entre les deux contextes |

Ce sont des hypothèses pédagogiques, pas un diagnostic sur l’intelligence ou la motivation. Vérifier plutôt que déduire une cause certaine d’un seul clic.

Après plusieurs essais infructueux, éviter une boucle de questions identiques. Proposer un choix concret : revoir une leçon précise, suivre un exemple guidé, revenir à un prérequis ou mettre cette notion de côté. Un retour en arrière ne doit pas effacer les résultats ni verrouiller le reste du parcours.

## Relier une correction à la bonne leçon

Le contenu peut nommer la leçon utile via `reviewLessonId`. Les leçons peuvent annoncer leurs objectifs via `objectiveIds`. Vérifier les références au moment de l’écriture et dans le validateur : une aide menant à une leçon inexistante ou étrangère ajoute de la confusion.

Afficher le titre de la leçon et un lien direct, pas seulement « revoir le cours ». Conserver les résultats et le brouillon quand la personne suit ce lien, puis lui permettre de revenir à l’exercice ou au bilan.

## Défis ouverts et grilles de critères

Une réponse libre, un petit projet ou une démonstration peuvent mieux correspondre au but qu’un QCM. Définir :

- une consigne dans un contexte nouveau ;
- quelques critères observables et compréhensibles ;
- un exemple de réponse ou plusieurs voies acceptables ;
- une façon honnête de juger : auto-évaluation, correction humaine ou outil adapté.

L’auto-évaluation ne constitue pas une note automatique. Cocher tous les critères ne doit pas augmenter le score du quiz ni devenir une validation indépendante. Si un exemple de réponse est affiché, garder cette information ; proposer ultérieurement une autre situation pour vérifier le transfert.

Le starter propose une tâche facultative `transferTask` : brouillon local, grille de critères et exemple replié. Il n’utilise pas une recherche de mots clés pour prétendre corriger le texte. Une modification du défi archive l’ancien brouillon au lieu de l’interpréter contre une autre consigne.

## Choisir la preuve selon le domaine

- **Maths** : calcul sur données nouvelles, justification des opérations et critique d’un cas limite.
- **Programmation** : produire ou réparer un programme avec tests et expliquer pourquoi il fonctionne ; ne pas juger seulement la ressemblance avec une solution.
- **Langues** : comprendre et produire dans un contexte nouveau ; distinguer le sens, la grammaire et la prononciation selon l’activité réellement disponible.
- **Projet professionnel** : livrable et grille de critères ; ne pas remplacer une production réelle par une succession de petites questions.
- **Corpus documentaire** : relier une conclusion à des passages examinés, reconnaître les contradictions et expliciter le périmètre.

Le moteur du starter couvre des cas simples. Adapter l’évaluateur ou choisir une autre architecture si le domaine l’exige ; ne pas inventer une capacité d’évaluation absente.
