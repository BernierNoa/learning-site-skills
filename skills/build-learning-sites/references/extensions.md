# Extensions facultatives

Cinq capacités complémentaires que le starter ne fournit pas. Les réaliser quand le projet les retient, et lire seulement la section concernée. Une petite notion se contente souvent d’une fiche imprimable et d’une consigne expliquée.

| Besoin | Section |
|---|---|
| Préparer une épreuve, apprendre à décoder des consignes | [Examens et consignes](#examens-et-consignes) |
| Retrouver une explication avec ses propres mots | [Recherche dans le parcours](#recherche-dans-le-parcours) |
| Mettre à jour des PDF sans perdre la progression | [Suivi des changements de sources](#suivi-des-changements-de-sources) |
| Imprimer, exporter, travailler sans réseau | [Fiches et hors connexion](#fiches-et-hors-connexion) |
| Prévisualiser et relire côté auteur | [Espace enseignant](#espace-enseignant) |

Règle commune : annoncer ce qui est réellement réalisé. Un guide de conception ou une validation JSON ne prouve pas qu’une fonction existe dans le site livré.

---

## Examens et consignes

### Cadrer

Activer ce mode quand le but est de préparer une épreuve, jamais comme passage obligatoire d’un parcours de découverte. Réutiliser le diplôme, le programme, l’échéance et les documents déjà connus ; demander seulement ce qui change la préparation (format, outils autorisés, thèmes, durée, attentes).

Partir du programme et des annales réellement disponibles, en vérifiant version et périmètre : une annale illustre une épreuve, elle ne prédit pas le prochain sujet. Sans programme ou barème officiel, construire un barème d’entraînement et le présenter comme tel. Les exigences d’un établissement viennent de ses documents, pas de son nom.

### Construire un sujet d’entraînement

- Tenir une table de conception : objectif → question → forme de réponse → critères → points → durée estimée. Le total correspond au barème annoncé. Couvrir les compétences importantes plutôt que la proportion de chapitres des PDF.
- Choisir la forme attendue (calcul, justification, interprétation, démonstration, code, production). Un QCM ne remplace pas une justification si l’épreuve exige un raisonnement écrit. Utiliser des situations nouvelles de difficulté comparable ; changer les nombres ne suffit pas toujours.
- Pour les réponses ouvertes, définir les points partiels, accepter une méthode alternative correcte et nommer l’évaluateur qui peut vraiment appliquer les critères. Distinguer barème proposé, auto-évaluation et correction notée : le starter ne note pas une démonstration ni un texte libre.

### Deux expériences distinctes

- **Apprendre les consignes** : aides disponibles, exemples de réponses, correction expliquée, reprise ciblée.
- **S’entraîner en conditions choisies** : consignes et outils annoncés au départ, réponses sauvegardées, correction à la remise si ce fonctionnement est retenu.

La durée est facultative. Si elle est retenue, expliquer le décompte, la pause, la reprise et ce qui se passe à l’expiration ; prévoir les aménagements demandés. Une coupure de connexion n’est pas une erreur de connaissance.

Un quiz statique dont les réponses sont dans le navigateur n’est ni un examen sécurisé ni une certification. Pour une épreuve officielle, concevoir à part comptes, règles et validation côté serveur.

### Apprendre ce que demande le verbe

Adapter ce tableau à la discipline et aux consignes fournies ; ce n’est pas un barème universel.

| Verbe | Action attendue | Réponse souvent insuffisante |
|---|---|---|
| Calculer | Montrer le calcul utile, le résultat, l’unité et l’arrondi demandé | Un nombre seul quand la démarche est demandée |
| Justifier | Donner une raison ou une propriété et la relier aux données | Répéter la conclusion |
| Interpréter | Traduire le résultat dans la situation, avec sa portée et ses limites | Réécrire la formule sans dire ce qu’elle signifie |
| Comparer | Choisir des critères communs, examiner les deux cas, conclure sur ces critères | Décrire un seul cas ou comparer des groupes non comparables |
| Démontrer | Construire un raisonnement valable sous les hypothèses annoncées | Quelques exemples numériques |

Décomposer une consigne difficile : verbe, objet, données, condition, forme de réponse. Expliquer un mot à la fois sans remplacer la consigne d’origine par une reformulation qui en change le sens.

Exemple : « Justifier le dénominateur pour calculer le taux de victoire à domicile. » Avec dix matchs dont cinq à domicile, une réponse utile est « On divise par cinq car la condition domicile définit le groupe étudié ; ses défaites comptent aussi ». « 80 % » seul ne répond pas à la justification demandée.

Faire ensuite décoder une autre consigne avant de calculer. Dans le retour, séparer consigne mal comprise, notion à reprendre et calcul incorrect : toute difficulté n’est pas un manque de connaissances. Pendant un entraînement autonome, une clarification qui révèle la méthode ou la réponse est une aide à conserver. Le mode d’apprentissage peut montrer un exemple complet ; le mode épreuve annonce les aides qu’il autorise.

### Reprise et bilan

Garder sujet/révision, questions/révisions, réponses, aides, critères et état de remise. Une copie remise ne devient pas un nouveau sujet après actualisation. Après correction, relier chaque difficulté à l’objectif et à une activité utile ([évaluation](assessment.md)).

Le bilan montre les points obtenus selon les critères réellement évalués, les types d’erreurs et les prochaines actions ; il ne prédit ni note d’examen ni admission. Pour comparer deux essais, appliquer les conditions de [comparaison des progrès](notebook-error-hunting-and-progress.md).

### Vérifier

Tester : programme absent ou ancien, total de points incohérent, réponse alternative correcte, consigne ambiguë, aide pendant l’épreuve, remise répétée, rechargement, coupure réseau, changement de version. Une correction vue en apprentissage ne compte pas comme réponse autonome.

---

## Recherche dans le parcours

### Partir des formulations de l’apprenant

Pour une fiche courte, des titres et un petit glossaire suffisent. Pour plusieurs modules ou PDF, la recherche doit accepter « pourquoi on divise par cinq ? » et mener à l’explication du groupe de référence.

Indexer le contenu réellement disponible : titre, extrait, vocabulaire, questions fréquentes rédigées, formulations usuelles, module, leçon, objectif. Associer des formulations à une notion sans déclarer synonymes des concepts différents (moyenne et médiane). Préparer quelques requêtes représentatives du public ; les notes privées des apprenants n’alimentent pas un index partagé.

### Choisir un moteur proportionné

- **Locale** : mots, variantes, accents, formulations associées ; fonctionne sans service distant si l’index est disponible.
- **Sémantique** : utile quand les paraphrases dépassent un petit dictionnaire ; demande un service ou modèle réellement utilisable et un index à maintenir.
- **Réponse générée** : capacité en plus, avec sources et limites ([aide contextuelle](contextual-help.md)). Trouver une leçon ne revient pas à produire une explication fiable.

Présenter honnêtement le mécanisme : une liste de mots clés n’est pas de l’intelligence artificielle, et un petit site n’a pas besoin d’un service distant. Les messages sans résultat restent utiles si le moteur ou le réseau est indisponible.

### Contrat minimal d’un résultat

Identifiant et révision du cours, module et leçon, titre, extrait, formulations associées, lien vers le passage, et localisation de source vérifiée si elle aide à retrouver l’origine. Ce sont des données de recherche à implémenter ; adapter le contrat et le validateur avant d’ajouter des champs à `course.json`.

Normaliser casse, accents et variantes pour la recherche, en gardant le texte original à l’affichage. Préserver nombres, unités et symboles : `P(A|B)` ne devient pas indiscernable de `P(A)`. Classer les correspondances directes de titre ou de notion avant les rapprochements faibles, sans pourcentage de certitude inventé. Pour une demande ambiguë, proposer deux notions clairement nommées.

### Une interface qui ramène au cours

Afficher titre, module et extrait pour permettre le choix. Le clic ouvre la bonne leçon sans effacer la réponse ou le brouillon en cours. Les mots surlignés sont du texte échappé, jamais du HTML exécuté. Prévoir clavier, libellé du champ, annonce sobre du nombre de résultats, bouton d’effacement, et pas d’ouverture automatique dès la première frappe. Sans résultat, suggérer un mot plus général, un thème proche ou la navigation par modules, en gardant la requête modifiable.

L’index respecte le public : un corrigé réservé à l’espace de préparation reste hors de la recherche apprenant. Pour un site privé, une route masquée ne remplace pas un contrôle d’accès sur les données.

Reconstruire ou invalider les entrées quand les leçons changent, pour qu’un résultat ancien n’ouvre pas un identifiant devenu autre chose. Avec un service distant, définir le traitement des requêtes et documents dans l’architecture retenue ; ne pas envoyer tout le corpus pour faire marcher un champ de recherche.

### Vérifier

Tester : terme exact, paraphrase préparée, faute courante, accent absent, mot ambigu, formule, aucun résultat, requête longue, symbole HTML. Mesurer la pertinence sur des requêtes du public, le retour au passage, les versions anciennes, le clavier et le hors connexion annoncé. Un index valide ne prouve pas que la recherche aide.

---

## Suivi des changements de sources

À réserver aux corpus qui évoluent ; une petite fiche sans source évolutive n’a pas besoin de suivi documentaire.

### Conserver une base comparable

Garder l’ancien inventaire, les versions publiées et la carte de couverture, et comparer chaque nouvel inventaire à cette base ([travail sur les sources](source-corpus.md)).

Attention : `inventory_sources.py` construit son champ `id` à partir de l’empreinte du fichier. Cet identifiant représente une version de contenu et change avec le fichier. Pour suivre un même document dans le temps, tenir une identité stable dans une table de travail séparée, reliée aux empreintes et localisations successives.

| Document stable | Version/empreinte | Passage vérifié | Élément du cours | Lien pédagogique |
|---|---|---|---|---|
| poly-probabilites | empreinte de l’ancien inventaire | section 3, p. 12 | leçon `proportion/condition` | définition utilisée |
| poly-probabilites | même version | section 3, p. 12 | question `ratio-quiz-two` | dénominateur et correction |

Les références de leçons ne couvrent pas automatiquement questions, fiches et laboratoires : nommer ces dépendances dans la carte.

### Classer les changements

Distinguer : inchangé, nouvelle version probable, ajout, disparition, déplacement, identité incertaine. Un même nom ne prouve pas un contenu identique ; une empreinte différente ne prouve pas qu’une notion a changé (une mise en page ou des métadonnées PDF suffisent à changer les octets). Une empreinte identique reconnaît une copie déplacée sans prouver le même rôle pédagogique. Conserver les doublons et leur provenance, et ne jamais apparier deux documents sur un titre ressemblant.

Signaler un fichier disparu sans supprimer en cascade ses leçons ni les réponses des apprenants. Une extraction défaillante ou une comparaison impossible reste un cas à examiner.

### Évaluer l’impact, puis relire

1. Repérer les passages potentiellement changés et leurs liens dans la carte de couverture.
2. Examiner les modifications, y compris figures, symboles et hypothèses : un décalage de pagination impose de revérifier les repères, et un diff de texte peut manquer un signe.
3. Classer l’impact : présentation, référence, explication, données, méthode, réponse attendue, objectif.
4. Lister les éléments dépendants : leçons, activités, questions, corrigés, fiches, index de recherche, exemples d’épreuve. Les prérequis donnent des candidats à vérifier, pas la preuve que tout est devenu faux.
5. Corriger, mettre à jour références et révisions, puis revalider le parcours concerné.

L’inventaire ne compare pas le sens. Un futur automatisme produit des candidats et un rapport vérifiable ; il ne prétend ni avoir lu les nouvelles pages ni garantir les corrections par simple empreinte.

### Préserver la progression

Conserver réponses, aides, barème et versions des essais passés. Ne pas recalculer un ancien score avec une nouvelle réponse correcte ; si une ancienne correction était fausse, le signaler et proposer une vérification ciblée. Un titre modifié n’invalide pas une compétence, une méthode ou une hypothèse modifiée peut exiger un nouvel essai : décider explicitement, par objectif concerné, sans remettre toute la progression à zéro.

Le starter archive les essais selon ses signatures de contenu ; il n’a ni migration par objectif ni moteur d’analyse documentaire. Adapter ces mécanismes si une mise à jour plus fine est demandée ([contrat de contenu](content-contract.md)).

### Rapport et retour arrière

Livrer : sources comparées, zones réellement examinées, éléments modifiés, éléments à revérifier, limites restantes. Garder une version récupérable avant publication. Suivre le mode de validation du projet ; une modification déjà autorisée ne demande pas un nouvel accord.

### Vérifier

Essayer : fichier renommé identique, même nom avec nouvelle formule, PDF repaginé, tableau modifié sans différence textuelle claire, source absente, doublon, extraction échouée, question dépendante oubliée. Un ancien essai garde son contexte et un module indépendant reste utilisable.

---

## Fiches et hors connexion

### Choisir ce qui doit être emporté

Identifier le besoin réel : imprimer une synthèse, télécharger quelques fiches, travailler sans réseau, reprendre sur un autre appareil. Ce sont quatre capacités distinctes qu’un bouton « télécharger » ne fournit pas ensemble. Une micro-notion se contente d’une vue imprimable ; un long parcours peut offrir des fiches par objectif et une partie du site hors connexion. Réutiliser les contenus validés, et respecter les droits des sources : l’export ne permet pas de republier les PDF originaux.

### Une fiche qui permet encore d’apprendre

Selon l’objectif : titre, objectif et prérequis utiles ; idée essentielle et vocabulaire indispensable ; exemple décomposé avec unités et hypothèses ; erreur fréquente et raison de la correction ; petit exercice nouveau, corrigé à part si utile ; références vérifiées, version et lien de retour.

Ne pas recopier toute l’interface. Une fiche de révision peut contenir des exemples corrigés ; un sujet à remettre peut exiger une version sans réponses. Nommer clairement chaque export et n’y ajouter ni notes personnelles ni résultats. Fournir du texte lisible, des graphes avec légende et description, et une explication statique pour toute expérience qui ne peut plus être manipulée. Une image de formule seule n’est pas accessible.

### Impression et fichier téléchargeable

Vue imprimable : styles d’impression, navigation retirée, contrastes lisibles en noir et blanc, marges, retours de page, aucun bloc coupé ni texte masqué ; tester les formats demandés (A4) et les pages longues. La fonction « enregistrer en PDF » du navigateur peut suffire ; ne pas annoncer un PDF si seul un HTML est livré. Quand un PDF est demandé, le générer, puis vérifier texte sélectionnable, formules, pagination et liens. Un HTML autonome est une autre option, avec ressources intégrées ; tester le format livré, car un `course.json` ne se charge pas toujours en ouvrant un fichier local.

### Définir la portée du hors connexion

Lister ce qui sera réellement disponible (leçons, images, polices, laboratoires, quiz, réponses, sauvegarde locale, recherche) et ce qui exige encore un réseau (tuteur distant, synchronisation). Le starter demande un serveur statique et récupère `course.json` : ni cache hors connexion, ni export de fiches, ni PWA. Son stockage local de progression ne prouve pas que le cours se charge sans réseau.

Si un cache applicatif est retenu : le limiter au chemin du site d’apprentissage (pas tout le hub), garder ensemble versions du moteur, du cours, de l’index et des ressources, et ne pas remplacer le contenu pendant un essai sans gérer version et reprise. Afficher un état honnête (téléchargement en cours, prêt, incomplet, mise à jour disponible) et expliquer ce qui manque lors d’un premier accès hors ligne. Pour un cours privé, définir ce qui reste sur l’appareil et son retrait, sans promettre une révocation distante immédiate.

### Reprendre et synchroniser

Conserver la progression locale même sans synchronisation et annoncer le résultat réel de la reprise au retour du réseau. Avec plusieurs appareils ou comptes, définir les conflits ; ne pas compter deux fois un même essai ni fusionner silencieusement des réponses de versions différentes.

### Vérifier

Tester : impression longue, noir et blanc, formule, graphe, lien de retour, fichier ouvert sur un autre appareil, premier chargement sans réseau, téléchargement interrompu, cache ancien, stockage saturé, retour de connexion. Couper réellement le réseau : une page déjà ouverte n’est pas un parcours hors ligne.

---

## Espace enseignant

### Choisir un outil à la bonne taille

Un auteur seul travaille dans les fichiers du cours, lance le validateur et prévisualise le site. Une plateforme d’établissement peut justifier un espace de préparation multi-personnes ; un site personnel n’a besoin ni de comptes ni de tableau de bord. Clarifier les tâches retenues (préparer un module, corriger une question, ajuster les indices, composer une épreuve, vérifier les sources, publier une révision). L’accès aux résultats individuels des élèves est une capacité distincte, à prévoir seulement sur demande.

### Contenu de travail et contenu publié

Si un workflow éditorial est retenu, choisir des états simples (brouillon, à relire, prêt, publié) et définir qui modifie ou publie selon les rôles nécessaires. Un état « prêt » ne prouve pas que les corrections sont vérifiées. Chaque révision garde identifiants stables, contenu modifié, références et état des vérifications ; afficher un aperçu des différences avant publication quand cela aide, et conserver une version récupérable. Un éditeur seul se contente d’un aperçu et d’un contrôle cohérent. Une mise à jour ou publication déjà demandée ne nécessite pas de nouvelle confirmation.

### Vérifier le cours comme l’apprenant

La prévisualisation permet de tester niveau débutant, indices, erreurs, nouvelle tentative, petit écran et aides, avec un état et un stockage séparés des vrais résultats : « réinitialiser l’aperçu » n’efface jamais le travail d’un élève.

Montrer à l’auteur ce qui l’aide vraiment : objectif non évalué, corrigé absent, réponse numérique impossible, lien de leçon invalide, source non revue, difficulté incohérente. Réutiliser le validateur fourni sans le présenter comme une preuve de vérité scientifique.

Pour chaque item relu : ce que l’énoncé demande, réponses acceptables, explication, aides, confusions visées ; tester au moins un chemin de réussite et une erreur pertinente. Les retours d’élèves sont des signaux de revue, pas la preuve qu’une question est mauvaise ou qu’un élève est faible.

### Faire évoluer une question publiée

Une correction significative crée une nouvelle révision ; un ancien résultat reste lié à l’ancien énoncé et à ses critères, et réordonner les options ne réinterprète jamais les indices enregistrés. Si une question était erronée, le signaler et décider explicitement du sort des essais concernés. Quand le changement vient d’un PDF, appliquer [le suivi des changements de sources](#suivi-des-changements-de-sources), reconstruire fiches et index dépendants, et publier ensemble sujet et corrigé. Avec plusieurs auteurs, détecter les révisions concurrentes avant d’enregistrer et proposer comparaison ou fusion plutôt qu’un écrasement.

### Accès et données réellement protégés

Un espace privé vérifie les droits sur pages, fichiers, API et exports : masquer un onglet enseignant ne protège pas les corrigés. Le starter n’a ni authentification ni rôles, et une interface d’édition locale n’est pas un espace enseignant sécurisé. Garder les résultats de prévisualisation à part. Un enseignant ne reçoit ni les notes personnelles ni l’historique complet des demandes d’aide ; si des résultats sont nécessaires, montrer l’utile pour accompagner en distinguant données observées, auto-évaluation et interprétations.

### Vérifier

Tester : brouillon sans effet public, aperçu sans impact sur les vrais essais, changement de corrigé, publication cohérente, retour arrière, édition concurrente. Pour une plateforme privée, vérifier l’accès refusé aux données réservées, y compris par lien direct ou export. Nommer précisément les contrôles non réalisés.
