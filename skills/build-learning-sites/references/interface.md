# Interface d’apprentissage

## Direction visuelle et hiérarchie

Partir du public, du contexte et de la marque existante. Une personne adulte débutante a besoin de clarté et d’encouragement, pas nécessairement d’une esthétique enfantine. Utiliser une analogie sportive n’impose pas un décor de stade sur chaque écran.

Avec le starter, l'identité se règle dans `assets/starter/theme.css` (jetons, polices locales, mode sombre) sans toucher au moteur : un site généré doit avoir sa propre palette et sa propre typographie, tirées du sujet et de ce que la personne a dit aimer, pas les jetons verts par défaut.

Définir un petit système cohérent : fond, surface, texte principal, texte secondaire, action, information, succès, aide et erreur ; puis typographies, tailles, espacements, rayons, ombres et transitions. Dans une refonte, mapper ces rôles sur les jetons déjà présents.

La hiérarchie met en avant : « où suis-je ? », « que vais-je apprendre ? », « que dois-je faire maintenant ? ». Un écran chargé de badges, statistiques et boutons peut cacher l’action pédagogique.

## Composants qui servent la compréhension

| Composant | Rôle | Éviter |
|---|---|---|
| Carte de module | objectif, prérequis conseillés, état réel | confondre visité et réussi |
| Micro-leçon | une idée et un exemple | scinder artificiellement chaque phrase en clic |
| Exemple décomposé | rendre les étapes visibles | montrer un résultat sans chemin |
| Expérience | observer une relation en changeant une entrée | animation sans question ni interprétation |
| Indices | permettre de continuer sans honte | indice générique ou réponse révélée sans étiquette |
| Correction | expliquer la confusion et la méthode | rouge/vert seuls, « faux » sans explication |
| Bilan | expliquer ce qui est réussi et ce qui reste à essayer | score global présenté comme maîtrise |
| Progression | retrouver le bon endroit et reprendre | remise à zéro à chaque changement de page |

Préférer des commandes natives quand elles conviennent. Les onglets nécessitent des états, des panneaux associés et une navigation clavier correcte ; sinon de simples liens de sections sont souvent plus robustes.

## Lisibilité

Pour un parcours débutant, viser généralement un texte de leçon autour de 18 px, ajusté au dessin de la police et à la densité. Garder les textes de commande lisibles ; les petites métadonnées ne doivent pas contenir la consigne principale. Utiliser des lignes d’environ 60–75 caractères sur ordinateur et laisser le mobile replier naturellement.

Réserver les polices expressives aux endroits où elles ne nuisent pas à la lecture. Préférer un chargement local ou une stratégie de repli fiable. Si une police est distribuée, inclure sa licence. Ne pas annoncer qu’une police corrige un trouble de lecture sans preuve.

Pour les photos et schémas d’illustration, suivre [Illustrations](illustrations.md) (texte alternatif, crédit, copie locale).

Les formules doivent rester lisibles et accompagnées d’une traduction. Les graphiques doivent conserver axes, unités, légende et résumé textuel utiles. Une image de texte seule se redimensionne et se lit mal.

## Accessibilité vérifiable

- Un seul titre principal visible par page ou vue ; hiérarchie cohérente des sous-titres.
- Navigation clavier complète, focus visible et non masqué après un changement d’étape.
- Boutons et liens avec un nom clair ; icônes décoratives retirées de l’arbre d’accessibilité.
- Labels persistants pour les champs ; message d’erreur relié au champ ; saisie conservée après erreur.
- Contraste du texte normal d’au moins 4,5:1 ; grands textes et éléments non textuels significatifs selon leurs critères applicables. Vérifier aussi les états actifs, le fond réel et les deux thèmes s’ils existent.
- Cibles tactiles confortables, typiquement 44–48 px pour ce type d’outil ; espacement qui évite les mauvais appuis. Ne pas confondre cette recommandation avec les unités natives ou le minimum exact d’un critère WCAG.
- Réponses correctes et incorrectes identifiées par texte/symbole, pas uniquement par couleur.
- Solution compréhensible sans déplacer précisément une poignée : curseur au clavier, champ ou boutons alternatifs selon l’interaction.
- Mise à jour annoncée par une région de statut pertinente, sans lire toute la page à chaque mouvement.
- Zoom autorisé, texte agrandi, affichage étroit et orientation paysage ; aucun contrôle essentiel coupé.
- Respect de `prefers-reduced-motion`. Ni confettis bloquants, ni carrousel automatique sans contrôle.

Un scan automatique seul ne prouve pas une conformité d’accessibilité. Tester les parcours critiques manuellement et rapporter les limites.

## Responsive et continuité

Sur téléphone, mettre l’activité et la consigne avant les informations secondaires. Une longue sidebar peut devenir un sélecteur de modules ou une navigation compacte. Les en-têtes fixes doivent laisser de la place au focus et au contenu.

Préserver la position logique lors d’un retour au module. Après le passage à une nouvelle question, placer le focus sur son intitulé si le contexte l’exige. Ne pas déplacer le focus vers un badge de récompense.

Une légère transition peut montrer une correction ou un changement d’état. Elle ne doit jamais être nécessaire pour que le calcul ou la sauvegarde s’effectue.

## Autres modalités

Si l’utilisateur demande de l’audio ou de la vidéo, vérifier les outils disponibles et fournir une alternative textuelle, ainsi que les contrôles adaptés. Ne pas ajouter un faux bouton de lecture ni promettre une narration qui n’a pas été générée. Une préférence de modalité peut orienter le parcours sans exclure les autres représentations utiles.
