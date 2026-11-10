# Vérifier le cours et l’application

## 1. Contenu : contrôle humain raisonné

Pour chaque objectif, trouver l’endroit où il est expliqué, pratiqué et évalué. Vérifier les calculs indépendamment de la formule utilisée par le code. Les nombres d’une correction doivent correspondre à ceux de l’énoncé.

Tester les interprétations : un résultat peut être arithmétiquement correct et pédagogiquement trompeur. Exemples : moyenne positive présentée comme vélo garanti ; corrélation présentée comme cause ; score avec solution consultée annoncé comme autonomie.

Vérifier chaque question : réponse unique si annoncée, alternatives crédibles, aucune ambiguïté d’unité, difficulté adaptée, indices réellement progressifs. Le dernier indice donne une solution expliquée. Pour un sujet à forts enjeux ou une information mouvante, utiliser les sources autorisées et les vérifications appropriées au domaine.

## 2. Validateur fourni

```bash
python3 <skill>/scripts/validate_course.py <projet>/course.json
```

Le validateur vérifie format, nombres finis, identifiants/révisions, graphe de prérequis, références d’objectifs, réponses dans les bornes, niveaux et contenu requis. Il refuse les démonstrations marquées comme telles sans `--allow-sample`. Il échoue sur les erreurs et explique leur chemin dans le JSON.

Il ne prouve pas : correction scientifique, clarté du français, qualité des distracteurs, accessibilité du rendu ou fonctionnement du JavaScript. Compléter ces contrôles.

## 3. Parcours fonctionnels critiques

| Parcours | Invariant à observer |
|---|---|
| Première visite | objectif clair, progression vide réelle, activité accessible |
| Réponse correcte | correction cohérente et un seul enregistrement |
| Réponse incorrecte | explication utile, possibilité de reprise, aucun blocage permanent |
| Saisie invalide | message près du champ, aucune erreur de connaissance comptée |
| Indices puis réussite | aide conservée ; pas de fausse autonomie |
| Deux réussites autonomes | difficulté proposée plus élevée, dans les niveaux disponibles |
| Erreur en niveau avancé | proposition plus simple, retour manuel possible |
| Quiz interrompu puis rechargé | même question/révision, réponses et indices cohérents |
| Nouvel essai | ancien résultat comparable conservé ; nouvel état séparé |
| Mise à jour du cours | aucun ancien index interprété contre de nouvelles options |
| Stockage bloqué | site utilisable, avertissement précis, pas de promesse de sauvegarde |
| Lien direct/retour | module correct et navigation récupérable |

Pour une banque générative, tester les bornes et plusieurs tirages. Pour les questions d’interprétation, vérifier le raisonnement et pas seulement les indices de réponse.

## 4. Interface et accessibilité

Tester les largeurs réellement utiles au projet. Pour un site grand public, 375, 768, 1024 et 1440 px sont des repères utiles ; ajouter plus petit ou paysage selon le public. Vérifier texte agrandi et zoom, touches Tab/Entrée/Espace, flèches pour les vrais onglets, et focus après changement de question.

Contrôler dans les thèmes supportés : contraste réel, aide, erreur, bouton actif, champs et graphique. L’outil automatique doit tenir compte du fond effectif et des tailles. Une réussite automatique n’est pas une certification.

Observer les commandes : pas de dépendance au survol, de zone cliquable trop petite, de contenu masqué par un bandeau fixe, ni de dialogue sans échappatoire. Les graphes ont aussi une lecture textuelle.

Respecter le mouvement réduit. Ne pas annoncer une vérification en lecteur d’écran si aucun test de ce type n’a été réalisé.

## 5. Déploiement

Vérifier les fichiers réellement publiés et les liens depuis le hub. Si l’accès est privé, une redirection vers la connexion est attendue sans session ; cela ne prouve pas à elle seule le rendu après connexion. Distinguer test des fichiers locaux, test du chemin HTTP et test avec session authentifiée.

Préserver les données et le fonctionnement des services hors périmètre. Ne pas relancer un collecteur de production pour tester une interface statique. Conserver un retour arrière adapté à la modification.

## 6. Critère de fin

Un parcours complet est fini lorsque tous les modules annoncés ont leur contenu réel, leurs activités prévues et leurs corrections ; que les parcours critiques fonctionnent ; et que le résultat est livré à l’endroit demandé. Si une limite subsiste, la nommer concrètement sans la masquer derrière une liste de tests réussis.

## Bilan, remédiation et productions ouvertes

Vérifier qu’une erreur sur un objectif reste visible même si le total est bon ; que le lien de remédiation mène à la bonne leçon sans effacer l’essai ; et qu’une case d’auto-évaluation ne valide pas le quiz. Un brouillon doit survivre au rechargement. Après changement de consigne ou de critères, il reste dans l’historique et ne remplit pas automatiquement le nouveau défi.

## Fonctions d’accompagnement choisies

Si retenues, vérifier : sélection contextuelle encore valide et aide réellement disponible ; raccourci qui ne devient pas une compétence fictive ; séance sans prérequis oublié ni exercice tronqué ; première erreur unique dans un raisonnement ; notes conservées et supprimables ; comparaison avant/après sans mélange de conditions ou d’aides. Une fonction seulement décrite dans le skill ne doit pas être annoncée comme déjà implémentée dans le starter.

## Épreuves, recherche et supports complémentaires

Charger les contrôles détaillés de [extensions.md](extensions.md) seulement pour les capacités retenues :

| Capacité | Résultat concret à vérifier |
|---|---|
| [Examen et consignes](extensions.md#examens-et-consignes) | attentes et barème identifiés, verbe compris, réponses et aides conservées, remise cohérente |
| [Recherche](extensions.md#recherche-dans-le-parcours) | formulations du public menant au bon passage, absence de résultat utile, index et accès à jour |
| [Sources modifiées](extensions.md#suivi-des-changements-de-sources) | impact examiné jusqu’aux corrigés et supports, résultats historiques préservés, éléments indépendants conservés |
| [Fiches et hors connexion](extensions.md#fiches-et-hors-connexion) | export lisible, contenu et versions identifiables, fonctions annoncées testées sans réseau |
| [Préparation enseignant](extensions.md#espace-enseignant) | aperçu isolé des vrais résultats, publication cohérente et droits vérifiés si un espace privé existe |

Un guide de conception ou une validation JSON ne prouve pas que ces fonctions ont été développées. La livraison distingue les ressources du skill des capacités réellement réalisées dans le site.

## Images et personnalisation

- Chaque image a un alt utile, un crédit visible, une licence compatible et un fichier local déployé ; le texte suffit sans elle.
- Les préférences recueillies (ton, intérêts, couleurs, format) sont visibles dans le contenu livré, et les hypothèses non confirmées sont listées.

## Mémoire et évaluations configurables

Exécuter les tests Python du backend et les scénarios navigateur `scripts/test_starter.cjs` si Playwright est disponible. Vérifier reprise avec compte neuf, panne réseau puis rechargement, séparation des comptes, conflits d’écriture, import d’un autre cours refusé et restauration sans score. Sur l’intégration finale, tester réellement l’authentification du proxy. Vérifier les trois modes d’évaluation, seuil entier 2/3, lien direct vers un prérequis verrouillé et invalidation d’une ancienne réponse après modification du contenu.
