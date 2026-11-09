# Mettre à jour les sources sans perdre l’apprentissage

## Conserver une base comparable

Pour un corpus amené à évoluer, garder l’ancien inventaire, les versions des contenus publiés et la carte de couverture. Comparer un nouvel inventaire à cette base, en suivant [le travail sur les sources](source-corpus.md). Une petite fiche sans source évolutive n’a pas besoin d’un système de suivi documentaire.

Attention au helper fourni : `inventory_sources.py` construit son champ `id` à partir de l’empreinte du fichier. Cet identifiant représente une version de contenu ; il change si le fichier change. Pour suivre un même document dans le temps, maintenir une identité documentaire stable dans une table de travail séparée, reliée aux empreintes et localisations successives.

Exemple de table de travail, extérieure au contrat du starter :

| Document stable | Version/empreinte | Passage vérifié | Élément du cours | Lien pédagogique |
|---|---|---|---|---|
| poly-probabilites | empreinte de l’ancien inventaire | section 3, p. 12 | leçon `proportion/condition` | définition utilisée |
| poly-probabilites | même version | section 3, p. 12 | question `ratio-quiz-two` | dénominateur et correction |

Les références des leçons ne couvrent pas automatiquement les questions, fiches et laboratoires : nommer leurs dépendances dans cette carte. Les identifiants, versions et localisations doivent correspondre aux fichiers réellement examinés.

## Classer les changements

Distinguer : contenu inchangé, nouvelle version probable, ajout, disparition, déplacement et identité incertaine. Un même nom ne prouve pas un contenu identique ; une empreinte différente ne prouve pas une modification de la notion. Une mise en page ou des métadonnées PDF peuvent suffire à changer les octets.

Une empreinte identique aide à reconnaître une copie déplacée, sans prouver que deux documents jouent le même rôle pédagogique. Conserver les doublons et leur provenance utile. Ne pas apparier silencieusement des documents différents sur un titre ressemblant.

Un fichier disparu doit être signalé ; ne pas supprimer en cascade ses leçons ou les réponses des apprenants. Une comparaison impossible ou une extraction défaillante reste un cas à examiner.

## Évaluer l’impact, puis relire

1. Repérer les passages potentiellement changés et leurs liens directs dans la carte de couverture.
2. Examiner les modifications pertinentes, y compris figures, symboles et hypothèses. Un décalage de pagination demande de revérifier les repères ; un diff de texte seul peut manquer un signe mathématique.
3. Classer l’impact : présentation, référence, explication, données, méthode, réponse attendue ou objectif.
4. Identifier les éléments dépendants : leçons, activités, questions, corrigés, fiches, index de recherche et exemples d’épreuve. Les dépendances de prérequis donnent des candidats à vérifier, pas une preuve que tous les modules sont devenus faux.
5. Corriger les éléments concernés, mettre à jour leurs références et révisions, puis revalider le parcours pertinent.

L’inventaire n’effectue pas cette comparaison ni cette analyse de sens. Un futur automatisme doit produire des candidats et un rapport vérifiable, sans annoncer que les nouvelles pages ont été lues ou que les corrections sont exactes par simple calcul d’empreinte.

## Préserver la progression avec son contexte

Conserver réponses, aides, barème et versions des essais passés. Ne pas recalculer silencieusement un ancien score avec une nouvelle réponse correcte. Si une correction ancienne était fausse, signaler le problème et proposer une nouvelle vérification ciblée.

Une modification de titre n’invalide pas forcément une compétence ; une modification de méthode ou d’hypothèse peut rendre nécessaire un nouvel essai. La décision doit être explicite et limitée aux objectifs concernés. Le changement d’une source ne signifie pas remettre toute la progression à zéro.

Le starter archive les essais selon les signatures de contenu qu’il gère ; il ne possède pas de migration automatique par objectif ou de moteur d’analyse documentaire. Adapter ces mécanismes si une mise à jour plus fine est demandée, en respectant [le contrat de contenu](content-contract.md).

## Rapport et retour arrière

Livrer les sources comparées, les zones effectivement examinées, les éléments modifiés, ceux à revérifier et les limites restantes. Conserver une version récupérable du contenu avant publication. Suivre le mode de validation choisi pour le projet ; ne pas imposer un nouvel accord utilisateur pour chaque modification déjà autorisée.

## Vérifier

Essayer : fichier renommé identique, même nom avec nouvelle formule, PDF seulement repaginé, tableau modifié sans différence textuelle claire, source absente, doublon, extraction échouée et question dépendante oubliée. Vérifier qu’un ancien essai conserve son contexte et qu’un module indépendant reste utilisable.
