# Poser des questions et personnaliser au maximum

Un site réellement utile ressemble à la personne qui l'utilise. Les informations qui permettent cela (but, vécu, blocages, goûts, contraintes) n'apparaissent presque jamais dans la demande initiale : **les demander est une partie du travail, pas une perte de temps.** Ne pas deviner quand une question coûte dix secondes à l'utilisateur et évite de refaire un parcours.

## Posture

- Poser des questions **tôt, en une fois, et de façon concrète**, plutôt que de livrer un site générique puis de le corriger.
- Une demande courte (« fais-moi un site sur X ») mérite presque toujours un premier tour de questions. Une demande déjà riche en contexte demande moins : ne pas reposer ce qui est connu (documents fournis, intérêts cités, mémoire, échanges précédents).
- Les questions sont un **enrichissement, jamais un péage** : si l'utilisateur dit « vas-y », « comme tu veux » ou ne répond pas, proposer des valeurs par défaut explicites, les écrire dans le profil de travail et avancer. Les hypothèses restent annoncées et modifiables.
- Garder le ton humain : questions courtes, avec des exemples de réponses, sans jargon pédagogique.

## Comment poser

- Si un outil de question interactive est disponible (par exemple `AskUserQuestion`), l'utiliser : 1 à 4 questions par tour, 2 à 4 options distinctes chacune, une recommandation en premier avec son motif, et le champ libre toujours possible. Sinon, une liste numérotée dans le message suffit.
- Regrouper les questions d'un tour, ordonnées de la plus structurante à la plus cosmétique. Plusieurs tours sont normaux sur un gros parcours (cadrage, puis contenu, puis retours sur le prototype).
- Préférer des choix concrets à des questions ouvertes abstraites : « tu préfères voir un schéma que tu manipules, ou un exemple chiffré pas à pas ? » plutôt que « quel est ton style d'apprentissage ? ».
- Éviter les questions auxquelles on peut répondre soi-même (lire les fichiers, le dépôt, les documents fournis). Ne pas demander des données sensibles ; ne jamais assigner de « style d'apprentissage » ni d'étiquette.

## Ne jamais poser deux fois la même question

- Tenir un **registre des questions** (dans le profil de travail ou les notes de conception) : question, réponse, date, ou « par défaut, non confirmé ». Le relire avant chaque tour de questions.
- Avant de demander, chercher la réponse : message initial, tours précédents, documents fournis, fichiers du projet, mémoire de l'utilisateur, profil existant. Une réponse implicite (« j'adore le foot », « pas de vert ») compte comme une réponse.
- Si une réponse est ambiguë, reformuler **une seule fois**, en citant ce qui a été dit, plutôt que de repartir de zéro.
- Si la réponse peut être déduite d'un choix déjà fait, ne pas la redemander ; la rappeler brièvement pour confirmation si l'impact est fort.
- Après une reprise de session ou un changement de contexte, relire le registre au lieu de recommencer l'entretien. Redemander seulement si la situation a réellement changé (nouveau but, nouvelle échéance) et le dire.
- Une question refusée ou ignorée reste tranchée par le défaut annoncé : ne pas la reposer, sauf si l'utilisateur revient dessus.

## Ce qui vaut la peine d'être demandé

| Domaine | Exemples de questions | Ce que ça change |
|---|---|---|
| But et échéance | examen à quelle date ? projet ? curiosité ? | ordre des modules, raccourcis, difficulté finale |
| Point de départ réel | « qu'est-ce qui te semble du chinois dans le cours ? », dernier exercice réussi seul | prérequis à ajouter, vocabulaire à expliquer d'abord |
| Blocages précis | chapitre, notation, type d'exercice | modules prioritaires, erreurs fréquentes à traiter |
| Centres d'intérêt | sport, jeux, musique, métier, séries | analogies, exemples, noms et décor (avec leurs limites) |
| Format préféré | schémas à manipuler, texte, exercices, audio | équilibre leçon / laboratoire / pratique |
| Rythme | minutes par séance, mobile ou ordinateur, hors ligne | taille des unités, séances, interface |
| Ton et densité | tutoiement/vouvoiement, plus direct ou plus rassurant, long ou concis | rédaction de tout le contenu |
| Identité visuelle | couleurs à éviter ou aimées, sobre ou vivant, sombre ou clair | jetons de style, illustrations |
| Illustrations | photos réelles, schémas, aucune image ? thèmes ? | recherche d'images (voir [illustrations](illustrations.md)) |
| Vérifications et évaluations | passage obligatoire, conseillé ou libre ? combien de questions ? évaluation jamais, à la fin, à chaque module ? | `moduleGate`, `assessments`, taille des quiz (voir [vérifications](checkpoints-and-assessments.md)) |
| Périmètre | tout couvrir ou seulement certains chapitres ? | couverture, durée de production |
| Mode de publication | local, hub existant, nom du site, accès privé | intégration et déploiement |

Adapter à l'échelle : une petite notion peut se contenter de deux questions ; un parcours complet en justifie plus.

## Boucles de personnalisation

1. **Avant** : premier tour de questions (but, point de départ, blocages, intérêts, format, contraintes visuelles). Écrire le profil de travail ([format](intake-and-scaling.md)).
2. **Pendant** : après lecture des sources, remonter les ambiguïtés qui changent le contenu (deux sources qui divergent, chapitre hors programme ?, notation différente de celle attendue).
3. **Après le prototype** : montrer **un module réel** et demander ce qui doit changer (ton, longueur, analogies, exercices, visuel) avant de généraliser aux autres modules. Ce retour est plus fiable que toute enquête préalable.
4. **À la livraison** : proposer des ajustements concrets et peu coûteux (« veux-tu des analogies plus ou moins présentes ? plus d'exercices sur tel chapitre ? ») et noter ce qui reste à personnaliser.

Quand la personne répond, **utiliser vraiment** la réponse : une préférence déclarée qui ne se voit nulle part dans le site est pire qu'une question non posée. Relire le profil avant d'écrire chaque module.

## Personnaliser sans trahir la pédagogie

- Les intérêts nourrissent des analogies **avec leurs limites** ; la notion reste exacte et on revient au domaine cible.
- Une préférence de format change la présentation, pas la vérification : la compréhension se mesure par les réponses et productions.
- Ne pas publier le profil personnel dans un dépôt ni l'envoyer à un tiers ; il reste dans les documents de conception ou le navigateur de la personne.
- Si une demande de personnalisation dépasse ce que le produit fait réellement (suivi multi-appareils, adaptation automatique), le dire.

## Sessions non interactives

Si aucune question ne peut être posée (tâche automatique, utilisateur absent) : choisir des valeurs par défaut raisonnables, les lister clairement dans la livraison, et proposer les questions à poser pour la version suivante.
