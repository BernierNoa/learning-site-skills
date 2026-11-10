# Illustrer le parcours : trouver et intégrer des images

Une image sert l'apprentissage quand elle rend une idée visible ou reconnaissable (un lieu, un objet, un schéma, un cas réel). Une image décorative sans lien avec la notion ne remplace ni une explication ni un laboratoire.

## Décider d'illustrer

- Demander à l'utilisateur ([questions](personalization-and-questions.md)) s'il veut des photos, des schémas ou aucune image, et sur quels thèmes ; respecter un refus.
- Une image par idée au plus, là où elle clarifie : un exemple concret, un vocabulaire visuel, un contexte qui donne envie. Pas de banque d'images « pour faire joli ».
- Pour un concept abstrait, préférer un **schéma créé sur mesure** (SVG, graphique du laboratoire) à une photo vaguement liée.
- Si les images du sujet ne se trouvent pas sous licence ouverte, créer un SVG simple ou renoncer : ne jamais utiliser une image sans droit clair.

## Trouver des images avec le script

`scripts/fetch_images.py` (bibliothèque standard Python) cherche dans **Wikimedia Commons** et **Openverse**, ne retient par défaut que les licences réutilisables avec attribution (CC0, domaine public, CC BY, CC BY-SA), télécharge en local et note l'attribution.

```bash
python3 <skill>/scripts/fetch_images.py search "tir au but football" --provider commons --limit 8 --output <work>/res.json
python3 <skill>/scripts/fetch_images.py download --results <work>/res.json --index 2 --dest <projet>/images --name penalty --alt "Un joueur frappe un penalty" --caption "Le tireur choisit un coin : 4 coins, 3 tirs, 64 séquences."
```

- `search` affiche titre, auteur, licence, taille et page source. **Regarder la page source ou l'image** avant de choisir : le titre ne garantit ni le contenu ni la qualité.
- `download` crée `images/<nom>.<ext>` et `images/credits.json`, refuse d'écraser un fichier, plafonne la taille, n'accepte que https vers des hôtes publics, rejette les SVG avec script, et exige `--alt`. Il imprime l'objet `figure` à coller dans la leçon.
- `--allow-nc` autorise CC BY-NC (usage non commercial) : seulement si le site est strictement personnel et non commercial, et à dire à l'utilisateur. Les licences ND restent refusées (une image recadrée ou redimensionnée est une modification).
- L'accès réseau peut être limité (réseau fermé, hôtes à autoriser). En cas d'échec, le dire, proposer une autre voie (images fournies par l'utilisateur, SVG) sans contourner le réseau.

Si l'utilisateur fournit ses propres images, les copier dans `images/`, marquer `origin: "original"` (ou `external` avec crédit si elles viennent d'un tiers) et ne rien republier d'un document privé sans autorisation.

## Intégrer dans le contrat

Une leçon peut porter un `figure` (voir [contrat de données](content-contract.md)) :

```json
"figure": {"src": "images/penalty.jpg", "alt": "Un joueur frappe un penalty", "caption": "…", "origin": "external", "credit": "Titre — Auteur — BY-SA", "creditUrl": "https://commons.wikimedia.org/wiki/File:…", "license": "BY-SA", "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0"}
```

Le validateur impose : chemin **relatif local** (pas d'URL distante, pas de `..`), format image, texte alternatif non vide, crédit et licence pour une image externe, liens en https. Le starter affiche l'image, la légende et le crédit.

## Qualité et respect des droits

- **Texte alternatif** : décrire ce que l'image apporte à l'apprentissage, pas « image de… ». Si elle est purement décorative, ne pas l'utiliser.
- **Attribution** : respecter les conditions de la licence (auteur, licence, lien). CC BY-SA impose de partager les adaptations de l'image sous la même licence ; ne pas modifier l'image sans y réfléchir.
- **Pas d'hotlinking** : copier localement, pour la fiabilité, la vie privée et le fonctionnement avec l'authentification du hub (les images se déploient avec la page et restent derrière la même session).
- **Poids** : viser quelques centaines de ko par image (le script demande une version de 900 px de large sur Commons), `loading="lazy"` côté page.
- **Personnes reconnaissables, marques, logos, mineurs** : éviter, sauf nécessité claire ; ne pas illustrer une leçon avec une photo qui expose une personne privée.
- **Exactitude** : une photo qui contredit la notion (mauvais sport, mauvais appareil) induit en erreur ; vérifier le contenu et la légende.
- Garder `images/credits.json` avec le projet. Ne pas annoncer « libre de droits » : dire « sous licence ouverte, avec attribution ».

## Vérifications

- Chaque image affichée a un alt utile, un crédit visible et un fichier local présent après déploiement (URL finale en 200 pour une session valide).
- Aucune image ne cache une information indispensable : le texte reste suffisant sans elle.
- Le rendu reste correct sur téléphone, en thème sombre et quand l'image ne se charge pas.
