# Contrat de contenu et de progression

Le format ci-dessous est celui du starter. Adapter le moteur à un format existant plutôt que convertir sans besoin. `scripts/validate_course.py` contrôle ce contrat et ses relations ; il n’évalue pas la vérité des explications.

## Cours

```json
{
  "schemaVersion": 1,
  "id": "prediction-initiation",
  "revision": 1,
  "title": "Un titre compréhensible",
  "description": "La compétence finale et son usage.",
  "language": "fr",
  "sampleCourse": false,
  "passRatio": 0.8,
  "modules": []
}
```

`sampleCourse: true` marque le contenu de démonstration ; le validateur le refuse pour une livraison normale, sauf `--allow-sample` explicite. Une copie du starter sans réécriture du contenu ne doit pas passer pour le parcours demandé.

## Module

Champs : `id`, `revision`, `title`, `objective` (résumé), `prerequisites` (identifiants d’autres modules), `objectives`, `lessons`, `vocabulary`, `activity`, `practice`, `quiz`.

- `objectives` : objets `{ "id": "calculer", "text": "Calculer une moyenne sur un cas nouveau." }`.
- `lessons` : `{ "id", "title", "explanation", "example": { "context", "steps": ["…"], "result": "…" } }`.
- `vocabulary` : objets `{ "term", "definition" }`.
- `activity` : dans le starter, `{ "type": "mean" | "proportion" | "scenarios" | "trace", "instruction", "takeaway" }`. Le type `trace` (programmation) ajoute `code` (texte multiligne) et `steps: [{ "line", "vars": { "$a": "3" }, "note", "output"? }, …]` (au moins 2) : l'apprenant avance ligne par ligne et voit les variables et l'affichage évoluer. Les valeurs de `vars` sont du texte affiché ; chaque `line` doit exister dans `code`. Les valeurs sont écrites à la main : ce n'est pas un interpréteur. Le type `scenarios` ajoute `scenarios: [{ "label", "output", "explanation" }, …]` pour comparer au moins deux situations rédigées. Il est présenté comme comparaison de cas, pas comme exécution réelle d’un moteur externe. Une nouvelle interaction demande une implémentation testée ; un type inconnu ne doit pas silencieusement afficher un faux simulateur.
- `practice` et `quiz` : banques de questions avec identifiants globalement uniques.
- `passCount` facultatif : nombre entier de bonnes réponses requis, entre 1 et la taille du quiz. Il prime sur le `passRatio` du cours ; à omettre si le module n’a pas de quiz.

### Coque « académie » (facultative)

Tous ces champs sont optionnels ; sans eux le site garde l'accueil simple d'origine.

- Cours : `eyebrow` (surtitre de l'accueil), `sidebar: true` (+ `sidebarTitle`) pour la navigation latérale sur grand écran, `startChoice: true` (+ `start: { steps: {title,text}, basics: {title,text} }` pour reformuler) pour le point de départ, `badges: true` pour quatre repères d'action (premier déclic, explorateur, en progression, sans filet : ils décrivent une action, pas une maîtrise), `project: { question | title, text, href?, linkLabel? }` pour le fil rouge (`href` en https).
- Module : `duration` (« 15–20 min »), `tagline`, `group` (au moins deux valeurs différentes affichent des filtres), `hook` (accroche affichée au-dessus de l'objectif).
- Choisir « J'ai quelques bases » place les modules encore intacts au niveau d'entraînement 2 ; ce choix reste modifiable et n'est pas un diagnostic.
- Identité visuelle : adapter seulement `theme.css` (jetons de `:root`, polices locales, mode sombre fourni par défaut).

### Questions sur du code et réponses texte

Toute question peut porter un champ `code` (extrait affiché en bloc, à lire avant de répondre). Le type `kind: "text"` attend une réponse courte écrite, par exemple « que affiche ce script ? » :

```json
{ "kind": "text", "prompt": "Que affiche ce script ?", "code": "<?php\n$a = 1 + 2;\necho $a;", "answer": "3", "alternatives": ["trois"], "caseSensitive": false, "hints": ["…", "…"], "explanation": "…" }
```

La comparaison ignore les espaces en trop (et la casse si `caseSensitive` vaut `false`). Lister dans `alternatives` les formulations réellement équivalentes ; une réponse texte n'est pas évaluée sémantiquement, donc réserver ce type aux réponses courtes et non ambiguës, sinon préférer `choice`. `options`, `tolerance` sont refusés avec ce type ; `unit` reste facultatif (consigne affichée près du champ).

Les prérequis forment un graphe sans cycle. Ce sont par défaut des conseils d’ordre, pas des verrous d’accès. Chaque objectif doit être couvert par le quiz du module ou une vraie production évaluée ; le starter vérifie la couverture par les questions du quiz.

## Question

```json
{
  "id": "moyenne-nouveau-cas",
  "revision": 1,
  "objectiveId": "calculer",
  "difficulty": 1,
  "kind": "number",
  "prompt": "Un joueur marque 1, 2 puis 6 buts. Quelle est la moyenne ?",
  "answer": 3,
  "tolerance": 0.001,
  "unit": "buts par match",
  "hints": ["La moyenne partage le total.", "Additionne les buts, puis divise par trois.", "Le total est neuf : 9 ÷ 3 = 3."],
  "explanation": "On partage les neuf buts entre trois matchs : la moyenne vaut trois."
}
```

Pour `kind: "choice"`, ajouter `options` (chaînes distinctes) ; `answer` est l’index entier, à partir de zéro, dans **cette révision**. Ne pas déplacer les alternatives sans augmenter la révision. Pour une question numérique, `answer` et `tolerance` sont des nombres finis ; la tolérance doit être positive ou nulle. `unit` reste visible mais n’est pas demandé dans le champ numérique.

Le starter accepte les difficultés 1, 2 et 3, mais un petit module peut n’en proposer qu’une ou deux. L’adaptation ne parcourt que les niveaux réellement disponibles. Le champ racine facultatif `advanceAfter` fixe le nombre de réussites indépendantes avant proposition du niveau suivant (2 par défaut). Ce sont des degrés dans ce module, pas une mesure du niveau général de l’apprenant. Les indices peuvent avoir deux étapes ou plus ; le dernier doit révéler clairement la solution. Le moteur étiquette explicitement le dernier indice comme solution.

## Révisions et historique

L’identifiant du cours nomme l’espace de stockage ; il doit être distinct pour deux parcours différents sur une même origine web. Une révision de module identifie un contrat pédagogique donné. Une révision de question identifie une consigne, un ordre de réponses et une correction donnés.

Augmenter la révision d’une question lorsque son sens, ses options ou sa correction changent. Augmenter celle du module si le quiz ou ses objectifs changent de manière à rendre les résultats non comparables. Les corrections orthographiques sans effet sur la question peuvent conserver la révision.

Le starter conserve un essai par module/révision et des résultats par question/révision. Lorsqu’un essai ne correspond plus à la signature actuelle des questions, il est archivé plutôt que réinterprété. Les anciens résultats ne valident pas automatiquement une nouvelle révision.

Un simple index de réponse stocké ne suffit pas : il faut savoir à quelle version de la question et de ses options il correspond. Pour un générateur, conserver aussi les paramètres tirés.

## État minimal

- Version du stockage, identifiant du cours et module consulté.
- Étape consultée par module ; cet état ne valide pas une compétence.
- Réponses du quiz courant, niveaux d’indices vus et statut de solution révélée.
- Tentatives terminées et meilleur résultat comparable, avec aide distinguée.
- Difficulté d’entraînement et suite de réussites indépendantes.
- Objectifs récompensés une seule fois, si des points sont utilisés.

Conserver le minimum utile. Le starter conserve au plus les vingt dernières tentatives archivées par module. Le mode navigateur n’envoie rien au serveur ; le mode serveur facultatif utilise l’identité authentifiée et transmet la progression à l’API du site. Pour une classe, les comptes, rôles, droits d’accès, suppression et conservation des données doivent être conçus explicitement ; le stockage local n’apporte pas ces garanties.

## Sources d’un cours documentaire

La racine peut déclarer `sources: [{ "id": "cours-a", "title": "Titre du document", "pageCount": 120 }]`. `pageCount` est omis si inconnu ; `url` peut contenir un lien http(s) autorisé. Ne pas y placer des chemins privés automatiquement.

Une leçon peut ajouter `sourceRefs: [{ "sourceId": "cours-a", "fromPage": 12, "toPage": 18 }]`, ou une `section` si une pagination fiable n’est pas disponible. Le validateur vérifie les sources et les bornes ; il ne peut pas vérifier que le passage a réellement été lu. Le starter affiche les titres et localisations sans republier les PDF.

## Aide ciblée et objectifs observés

Une leçon peut déclarer `objectiveIds: ["calculer"]`, avec uniquement des objectifs du module. Une question peut déclarer `reviewLessonId: "partager"`, qui doit nommer une leçon du même module. Le moteur propose alors un lien direct après une erreur ou une réponse aidée, par exemple `#module/moyenne/cours/partager`.

Le bilan détaille les observations par objectif sur l’essai courant. Les réponses aidées restent distinctes ; une bonne note globale n’est pas transformée en maîtrise de tous les objectifs.

## Tâche ouverte facultative

Un module peut déclarer :

```json
{
  "transferTask": {
    "id": "justifier-une-decision",
    "revision": 1,
    "prompt": "Expliquez votre décision sur ce nouveau cas.",
    "criteria": ["Je nomme l’information utile.", "Je justifie la limite de ma conclusion."],
    "exampleAnswer": "Un exemple de raisonnement possible, clairement annoncé comme tel."
  }
}
```

Le brouillon et les cases sont une auto-évaluation, indépendante du score du quiz. Le moteur conserve la consultation de l’exemple. La signature du défi comprend sa consigne, ses critères et son exemple : un changement conserve jusqu’à cinq anciens brouillons sans les réinterpréter contre la nouvelle tâche. Cette fonctionnalité reste facultative, notamment pour une micro-notion.

## Figure d’une leçon (facultatif)

Une leçon peut ajouter `figure: {src, alt, caption?, origin?, credit?, creditUrl?, license?, licenseUrl?}`. `src` est un chemin relatif local (png, jpg, webp, gif, svg), jamais une URL distante. `alt` est obligatoire. Une figure `external` (défaut) exige `credit` et `license` ; `origin: "original"` les rend facultatifs. Les liens sont en https. Voir [illustrations](illustrations.md).

## Vérification de passage et moment des évaluations (facultatif)

Racine : `assessments` vaut `each-module` (défaut), `end` ou `never` ; `moduleGate: {"mode": "none"|"recommended"|"required"}`. `never` : aucun quiz, objectifs couverts par les exercices. `end` : seul le dernier module (bilan) a un quiz ; ses prérequis incluent tous les modules précédents. Les questions du bilan déclarent `assesses: [{moduleId, objectiveId}]` pour couvrir chaque objectif de ces modules ; le validateur contrôle les références et la couverture. `assesses` est réservé à ces questions. Un `moduleGate` autre que `none` exige `each-module` ; il s'appuie sur les `prerequisites` et le `passCount` du prérequis (ou le `passRatio` du cours en son absence). Voir [vérifications et évaluations](checkpoints-and-assessments.md).

## Validation restaurée (progression)

Un module peut conserver `restored: {"signature": "…", "reason": "Restauration demandée après perte de progression", "date": "2026-11-10"}`. La signature doit correspondre au quiz courant pour valider le prérequis. Cet enregistrement est conservé mais ne valide plus après changement de signature. L’interface distingue restauration et réussite mesurée ; aucun score ni réponse n’est ajouté par la restauration. Ces données décrivent un suivi personnel modifiable, pas une certification protégée contre la falsification.

## Persistance configurable

Racine facultative : `persistence: {"mode": "browser"}` (défaut) ou `persistence: {"mode": "server", "endpoint": "/academy/api/progress"}`. L’endpoint est un chemin absolu de même origine, sans nom d’hôte, paramètres, fragment ni segments ambigus. La base serveur est extérieure au répertoire public. Voir [mémoire persistante](persistent-memory.md) pour l’API, l’identité, les conflits et l’export/import. Le choix du mode serveur requiert une intégration effectivement déployée et testée ; déclarer le réglage ne déploie pas le backend.
