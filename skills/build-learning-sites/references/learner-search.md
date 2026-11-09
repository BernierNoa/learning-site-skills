# Retrouver une notion avec ses propres mots

## Partir des formulations de l’apprenant

Pour une fiche courte, des titres et un petit glossaire peuvent suffire. Pour plusieurs modules ou PDF, proposer une recherche qui accepte aussi « pourquoi on divise par cinq ? » et mène à l’explication du groupe de référence.

Indexer le contenu réellement disponible : titre, court extrait, vocabulaire, questions fréquentes rédigées, formulations usuelles, module, leçon et objectif. Associer des formulations aux notions sans déclarer synonymes des concepts différents : moyenne et médiane ne sont pas interchangeables.

Préparer quelques requêtes représentatives à partir du public et du sujet. Réutiliser les difficultés déjà exprimées, sans transformer automatiquement les notes privées des apprenants en contenu de recherche partagé.

## Choisir un moteur proportionné

- **Recherche locale** : mots, variantes, accents et formulations associées ; fonctionne sans service distant si l’index est disponible.
- **Recherche sémantique** : utile si les paraphrases dépassent le petit dictionnaire préparé ; nécessite un service ou modèle réellement utilisable et un index à maintenir.
- **Réponse générée** : capacité supplémentaire, avec sources et gestion des limites selon [l’aide contextuelle](contextual-help.md). Trouver une leçon ne signifie pas avoir produit une explication fiable.

Présenter honnêtement le mécanisme. Ne pas qualifier une liste de mots clés d’intelligence artificielle, ni imposer un service distant pour un petit site. Les messages d’absence de résultat doivent rester utiles si le moteur ou le réseau est indisponible.

## Contrat minimal d’un résultat

Définir dans le moteur ou un index séparé : identifiant et révision du cours, module et leçon, titre, extrait, formulations associées et lien vers le passage. Ajouter une localisation de source vérifiée si elle sert à retrouver l’origine. Ce sont des données de recherche à implémenter ; ne pas inventer de nouveaux champs acceptés par `course.json` sans adapter son contrat et son validateur.

Normaliser casse, accents et variantes utiles pour la recherche, en gardant le texte original à l’affichage. Préserver le sens des nombres, unités et symboles : `P(A|B)` ne doit pas devenir indiscernable de `P(A)` par suppression de ponctuation.

Ranger les correspondances directes de titre ou de notion avant les rapprochements plus faibles. Ne pas afficher un pourcentage de certitude inventé. Pour une demande ambiguë, proposer deux notions clairement nommées plutôt qu’une seule réponse assurée.

## Une interface qui ramène au cours

Afficher le titre du passage, son module et un extrait permettant de choisir. Le clic ouvre la bonne leçon sans effacer la réponse ou le brouillon en cours. Les mots surlignés sont du texte échappé, pas du HTML extrait exécuté.

Prévoir clavier, libellé du champ, annonce sobre du nombre de résultats et bouton d’effacement. Éviter une sélection automatique qui ouvre une leçon dès la première frappe. Sans résultat, suggérer un mot plus général, un thème proche ou la navigation par modules ; conserver la requête modifiable.

L’index doit respecter le public du site. Un corrigé réservé à l’espace de préparation ne devient pas accessible par la recherche apprenant. Pour un site privé, une route masquée ne remplace pas un contrôle d’accès sur ses données.

## Révisions de contenu

Reconstruire ou invalider les entrées lorsque les leçons changent. Un résultat ancien ne doit pas citer une page ou ouvrir un identifiant qui désigne désormais un autre contenu. Si la recherche utilise un service distant, définir le traitement des requêtes et documents dans l’architecture retenue ; ne pas envoyer automatiquement tout le corpus pour rendre le champ fonctionnel.

## Vérifier

Tester : terme exact, paraphrase préparée, faute courante, accent absent, mot ambigu, formule, aucun résultat, requête longue et symbole HTML. Vérifier la pertinence des résultats sur les requêtes du public, le retour au passage, les versions anciennes, le clavier et le mode hors connexion annoncé. Un index structurellement valide ne prouve pas que la recherche aide à retrouver les bonnes explications.
