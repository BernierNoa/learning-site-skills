# Particularités des maths et de la prédiction

## Ne pas simplifier au point de devenir faux

- Moyenne : total divisé par le nombre d’observations ; elle peut être non observée et décimale.
- Médiane : milieu après tri ; avec un nombre pair, préciser la convention utilisée.
- Variance descriptive et estimation de variance d’une population ne prennent pas toujours le même dénominateur. Nommer la convention.
- Écart-type : dispersion, dans l’unité d’origine ; ce n’est pas l’erreur du modèle.
- Probabilité conditionnelle : préciser le contexte et le groupe de référence. Une fréquence observée sur deux cas est fragile.
- Espérance d’un stock et probabilité d’en trouver au moins un ne sont pas interchangeables.
- Corrélation et coefficient appris ne prouvent pas une cause.
- Une estimation peut être décimale sans prétendre qu’un demi-vélo existe. Traiter les contraintes physiques du stock.

## Calculs et représentations

Présenter d’abord les données et l’opération en mots, puis le calcul étape par étape, puis la notation compacte. Lire les symboles et nommer les unités. Montrer les signes et priorités d’opérations.

Pour les cycles, expliciter la convention : un cercle mathématique n’est pas forcément orienté comme une montre. Pour une pente ou un gradient, indiquer ce que représentent les axes. Une courbe dont l’échelle change sans annonce peut donner une fausse intuition.

Tester dénominateur nul, valeurs négatives, bornes de capacité, approximations flottantes et tolérance des réponses. Ne pas introduire `eval` pour accepter des expressions arbitraires. Si un moteur symbolique est réellement nécessaire, choisir un outil adapté et borner son usage.

## Exemple fil rouge : vélos

La cible peut être le stock à l’heure d’arrivée, ou la probabilité qu’il reste un vélo. Le nombre de vélos et le nombre de places libres sont deux cibles possibles ; les informations disponibles doivent correspondre à l’instant de départ.

Les disponibilités successives mesurent un stock, pas les trajets individuels. Une baisse nette de deux vélos ne prouve pas que deux personnes seulement sont parties.

Une heure d’arrivée future est connue au départ ; une pluie réellement mesurée à cette heure ne l’est pas. Une prévision météo déjà publiée est une information différente de la météo réalisée.

## Évaluation temporelle

Séparer entraînement, validation et test dans le temps. Vérifier que les cibles d’entraînement ne débordent pas dans la validation. Calculer les transformations à partir des seules données autorisées ; une moyenne glissante centrée peut regarder dans le futur.

Comparer à des références simples sur les mêmes cas : stock inchangé, historique de créneaux comparables calculé sur le passé. Évaluer par horizon, station et situation pertinente, pas seulement par une moyenne générale.

MAE : moyenne des valeurs absolues des écarts. RMSE : racine carrée de la moyenne des carrés, avec les parenthèses au bon endroit. Les deux s’expriment dans l’unité de la cible et ne bornent pas l’erreur individuelle.

Pour les stations rarement vides, un bon taux global peut cacher un rappel nul des stations vides. Pour les probabilités, vérifier la calibration sur des groupes de cas ; une chance de 80 % n’est pas une garantie individuelle.

Un intervalle de prédiction concerne une observation future. Ne pas le confondre avec un intervalle sur une moyenne estimée. Vérifier la couverture et la largeur ; un intervalle immense peut être peu utile.

## Activités utiles

- Modifier une valeur extrême et comparer moyenne/médiane.
- Restreindre le groupe d’un pourcentage et expliquer le nouveau dénominateur.
- Avancer dans une chronologie sans révéler les points futurs.
- Régler le pas d’une descente et observer convergence ou divergence sur une fonction connue.
- Changer le seuil d’alerte sans changer la probabilité produite.
- Créer une grosse erreur et comparer MAE et RMSE.

Les valeurs pédagogiques doivent être marquées fictives. Un beau simulateur ne constitue pas un modèle entraîné sur les données réelles.
