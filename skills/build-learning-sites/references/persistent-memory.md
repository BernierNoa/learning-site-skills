# Progression persistante et reprise

Choisir le mode selon le besoin : navigateur pour un site statique personnel, serveur pour retrouver les données entre appareils. Ne pas promettre de synchronisation avec le seul localStorage.

## Deux modes réellement fournis

- Défaut : `persistence: {"mode":"browser"}` (champ facultatif). Copie navigateur, export et import JSON.
- Serveur : `persistence: {"mode":"server","endpoint":"/api/learning/progress"}`. API sur la même origine, identité par la session du site, SQLite hors répertoire public. Le backend facultatif est `scripts/progress_server.py` ; il n’est jamais copié dans le site statique.

```bash
python3 <skill>/scripts/init_course.py --destination <site> --course-id mon-cours --storage server --endpoint /api/learning/progress
# Créer un dossier privé hors racine web, puis démarrer derrière un proxy authentifié :
python3 <skill>/scripts/progress_server.py --database <private>/progress.sqlite3 --course-id mon-cours --origin https://learn.example.org --port 8766
```

Ce démarrage manuel sert à intégrer et vérifier. Pour une installation durable, créer un service avec redémarrage automatique, accès au seul dossier de données, sauvegardes SQLite cohérentes et test de restauration. Ne pas réutiliser un port déjà occupé.

Le backend écoute uniquement sur 127.0.0.1. Il exige `X-Learning-User` : le proxy doit **écraser** cet en-tête avec l’identité authentifiée, protéger GET et POST, vérifier la session et ne jamais faire confiance à un nom envoyé par le navigateur. Configurer une limite de requête de 2 Mio. Aucun secret ne va dans course.json. Ne pas exposer le port ni copier la base dans le dossier web. Le serveur standard Python est une base d’intégration à placer derrière le proxy, pas un serveur public autonome.

Chaque clé SQLite est `(courseId, utilisateur)` ; le backend refuse un autre courseId. Utiliser des identifiants stables différents pour deux parcours. Une base et un service séparés conviennent aussi si l’exploitation le nécessite ; ne pas imposer un service par cours.

## Contrat HTTP et conflits

- GET : `{courseId, accountId, revision, state}` ; `state:null`, révision 0 si aucune donnée.
- POST JSON : `{courseId, accountId, revision, state}`. `accountId` est l’empreinte opaque fournie par GET ; le serveur la compare au compte authentifié pour détecter un changement de session. Elle ne remplace jamais l’authentification. `state` utilise le format v1 existant du starter.
- Succès : `{revision}` ; écriture atomique, numéro augmenté.
- 409 : une autre session a écrit. **Ne pas écraser ni réessayer aveuglément** : exporter la copie de cette page, recharger la version serveur, puis importer après vérification si nécessaire.
- Origin obligatoire sur POST, égal à l’origine configurée. Pas de CORS ni d’identité fournie dans le JSON.

Le cache serveur est séparé par compte à partir de accountId. Une ancienne copie navigateur sans compte est transférée au premier accès **après confirmation explicite**, pour éviter d’importer les données d’une autre personne. Une copie serveur existante prévaut sur une copie locale déjà synchronisée. Une copie locale en attente est conservée : elle est renvoyée si sa révision est toujours actuelle ; sinon un conflit est signalé et cette copie reste exportable. « Reprendre la version serveur » demande confirmation du remplacement. Ce n’est pas une fusion automatique des essais.

En cas d’échec réseau, la copie reste dans la page et, si possible, dans le navigateur. L’état affiché distingue sauvegarde confirmée, en attente et conflit. Bouton de nouvelle tentative et export disponibles. Garder la page ouverte tant que la sauvegarde n’est pas confirmée. Au rechargement, les changements en attente restent lisibles et exportables ; une révision différente entraîne un conflit plutôt qu’une perte silencieuse. Aucun moteur hors connexion n’est fourni.

## Export, import et restauration

Exporter produit `{format:"learning-progress",version:1,courseId,exportedAt,state}`. Importer vérifie le parcours et le format, demande confirmation du remplacement, puis normalise les réponses selon les signatures actuelles. Conserver une copie avant remplacement ; les exports peuvent contenir du texte personnel.

Pour restaurer une validation déclarée perdue, sans inventer de quiz : ouvrir le module, exporter, puis :

```bash
python3 <skill>/scripts/restore_progress.py --input progress.json --output restored.json --module statistiques --reason "Restauration demandée par l’apprenant"
```

Importer le résultat. Le script refuse l’écrasement du fichier de sortie et ne modifie ni réponses, ni scores, ni récompenses. Le champ `restored` porte signature, motif et date ; l’interface le distingue d’un quiz réussi. Il peut ouvrir un prérequis demandé, mais devient inactif quand la signature du module change. La donnée ancienne est conservée. Ce marquage, comme les résultats du starter, n’est pas une certification ni une preuve antifraude.

## Vérifier avant livraison

Reprise avec navigateur vierge ; conservation après redémarrage du backend ; transfert d’une ancienne copie ; export/import d’un autre parcours refusé ; deux sessions concurrentes donnent un conflit ; une erreur réseau n’annonce pas une sauvegarde confirmée ; historique gardé après nouvelle version ; restauration sans faux score. Tester aussi l’accès public sans session sur l’API réelle de l’intégration. Ne pas déclarer une protection de session vérifiée à partir des seuls tests locaux injectant un en-tête.
