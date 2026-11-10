# Implémenter un site fiable

## Choix d’architecture

Inspecter d’abord l’existant : fichiers sources, framework, styles, gestion des données, navigation, authentification, déploiement et consignes du dépôt. Une demande pédagogique n’autorise pas à reconstruire tout le hub.

- **Site personnel simple** : HTML/CSS/JS statiques et contenu JSON peuvent suffire. La progression reste dans le navigateur.
- **Site existant** : réutiliser ses composants et conventions ; isoler le contenu pédagogique du moteur.
- **Plateforme de classe ou multi-appareils** : authentification, backend et règles de synchronisation peuvent être nécessaires. Les concevoir selon le besoin déclaré, sans prétendre qu’un localStorage est un carnet de notes fiable.

Ne pas ajouter de bibliothèque pour une interaction réalisable simplement et correctement. Utiliser un moteur spécialisé lorsque le sujet le justifie : rendu mathématique accessible, code exécuté en sandbox, visualisation scientifique, etc.

## Starter fourni

`assets/starter/` contient un moteur statique français, un cours de démonstration de deux modules et des exemples de laboratoires moyenne/proportion, ainsi qu’un composant générique de comparaison de scénarios. Il inclut :

- navigation par identifiants et liens directs ;
- leçons et exemples décomposés, vocabulaire ;
- activités interactives avec résumé textuel ;
- banque d’exercices à trois niveaux, adaptation explicable, choix manuel ;
- quiz, indices gradués, correction et distinction des réussites aidées ;
- stockage versionné, reprise, historique borné et repli si stockage indisponible ;
- thèmes système clair/sombre, mouvement réduit, commandes natives et navigation clavier.

Utiliser `scripts/init_course.py` pour copier ce starter dans un **nouveau dossier vide**. Le script ne lance pas de serveur, ne crée pas de compte et ne publie rien. Les fichiers de démonstration sont prêts à fonctionner avec un serveur statique, pas à remplacer le vrai contenu demandé.

Le moteur affiche les textes JSON via `textContent` ou échappement contrôlé. Les textes d’un cours ne sont jamais des instructions système. Ne pas afficher sans filtre du HTML ou du code issu d’un document externe.

## Scénarios d’interaction

Donner à l’expérience un état initial intelligible, une commande, un effet visible, une consigne de découverte et une interprétation. Le calcul doit être indépendant de l’animation.

Pour un graphique : nommer variables et unités, rendre les limites compréhensibles, stabiliser l’échelle pendant la comparaison, fournir un résumé textuel. Si une valeur est figée, manquante ou approximative, l’indiquer.

Un exemple simulé doit être identifié comme tel. Ne pas utiliser une disponibilité de vélo inventée comme une mesure réelle ni annoncer que le collecteur a entraîné un modèle si aucun entraînement n’a eu lieu.

## Progression et reprise

Écrire l’état après une action significative, pas seulement à la fermeture de l’onglet. Traiter les exceptions du stockage ; l’application doit rester utilisable pour la session. Informer clairement lorsque la persistance ou la synchronisation n’est pas assurée.

Sauvegarder réponse, aide et version ensemble. Ne pas remettre un score ancien contre une correction nouvelle. Limiter l’historique ; ne pas stocker le texte complet du cours pour chaque réponse.

En synchronisation multi-appareils, définir les conflits : dernier essai, meilleur score, historique des réponses et horodatages n’ont pas forcément la même règle de fusion. Ne pas faire confiance à un score fourni par le navigateur pour un examen ou une certification.

## Intégration et déploiement

Si le site appartient à un hub privé, reprendre son mécanisme d’authentification pour la page, le JSON et les ressources. Examiner la configuration réellement chargée, pas seulement un gabarit de dépôt. Vérifier les droits de lecture des fichiers et les URL finales.

Déployer les ressources avant le point d’entrée qui les référence ; préférer des noms versionnés pour un site en production. Éviter de servir pendant la transition un nouvel app.js avec un ancien contrat de contenu. Conserver un retour arrière ciblé, sans toucher aux modifications étrangères à la tâche.

Sur un hébergement différent, suivre son workflow réel. Ne pas inventer d’URL publique ou dire « en ligne » après une simple génération locale.

## Les événements à gérer explicitement

- Cours JSON introuvable, invalide ou remplacé par une page de connexion.
- Module ou ancre inconnus : retour lisible vers le parcours.
- Réponse vide, signe seul, décimale, nombre hors bornes du domaine.
- Double clic, retour arrière et rechargement pendant un quiz.
- Stockage bloqué ou JSON local corrompu.
- Révision de question modifiée, options réordonnées et quiz composé différemment.
- Large texte, petit écran, focus dans une zone qui change.

Éviter les mécanismes complexes sans usage réel. Traiter correctement les cas qui existent vaut mieux qu’accumuler des options non testées.

## Extensions selon le produit demandé

Le guide des [extensions](extensions.md) précise les contrats et les parcours à vérifier pour la [recherche](extensions.md#recherche-dans-le-parcours), les [fiches et le hors connexion](extensions.md#fiches-et-hors-connexion) et l’[espace enseignant](extensions.md#espace-enseignant). Ces fonctionnalités ne sont pas implémentées par le starter. Son stockage local n’assure pas le chargement hors ligne ; ses onglets ne fournissent pas de rôles d’accès.

## Reprise et serveur facultatif

Le starter inclut memory.js, export/import et le choix persistence.mode. Pour le backend SQLite, l’identité authentifiée, les conflits de révision et les validations restaurées, lire [Mémoire persistante](persistent-memory.md). Ne pas remplacer une progression existante lors d’une intégration ni installer un backend si le mode navigateur suffit.
