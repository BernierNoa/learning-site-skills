# Sécurité

## Signaler une faille

Merci de **ne pas ouvrir d'issue publique** pour une faille de sécurité.

Utilise le signalement privé de GitHub : onglet **Security → Report a vulnerability** de ce dépôt (« Private vulnerability reporting »). Décris le problème, comment le reproduire et son impact.

Projet personnel : je réponds quand je peux, sans délai garanti.

## Périmètre

- Les scripts Python (`skills/build-learning-sites/scripts/`) : téléchargement d'images, inventaire de sources, validation.
- Le starter statique (`assets/starter/`) : affichage du contenu de cours dans le navigateur.
- Le serveur de progression facultatif (`scripts/progress_server.py`) : API locale SQLite destinée à être placée derrière un proxy authentifié.
- Les instructions du skill : une faille de type **prompt injection** (un document de cours qui détourne l'IA) est dans le périmètre.

## Ce que le skill ne fait pas

Il ne gère pas l'authentification : le serveur de progression facultatif fait confiance à l'identité fournie par ton proxy et n'est pas conçu pour être exposé directement sur Internet. Par défaut, la progression est enregistrée dans le navigateur ; le verrou de module (`moduleGate`) est une aide pédagogique, pas une protection.
