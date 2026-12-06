# Série « Jojo, 7 jours pour bien s'habiller » (demande de Badr du 06/12/2026)

Mini-série de 7 épisodes (Jour 1 à Jour 7), un par jour du 06/12 au 12/12/2026, fabriquée par la tâche « Série Jojo (22h) » et LIVRÉE à Badr (il les poste lui-même : rien n'est programmé dans Metricool). L'épisode 0 (pilote) est cfg/hacoo_glow1.py (05/12).

## Règles (toujours)
- « Hacoo » seulement DIT à l'oral (« l'appli Hacou »), JAMAIS écrit à l'image ni dans les sous-titres, sauf dans le code promo. À l'écran : « l'appli », « Appli shopping ».
- Code promo HACOO846 (-14 %) : à l'écran « CODE PROMO : HACOO846 » (police Arial Black, O rond ≠ 0), à l'oral « code promo Hacou huit cent quarante-six ». Dans les sous-titres : « HACOO846 ».
- Les 3 étapes de Badr (rappel à la fin de chaque épisode, en carte récap de 4 à 6 s) : 1 installe l'appli · 2 tape hzklink dans la barre de recherche · 3 code promo HACOO846 (-14 %). À l'oral : « H Z K link ».
- Pas de panier d'articles ni de prix, pas de marque ni de logo, rien de « ref » / réplique / dupe. Conseils de style génériques et vrais (pas de promesse de résultat).
- Format repris de @imzeno.ai (storytime glow up) : on reprend la mécanique, jamais leur personnage (« Eugène la larve »), leur texte ni leur voix.
- Chaque épisode : 30 à 38 s, 7 à 9 répliques, accroche « JOUR N / 7 » + titre visible dès la 1re image, « l'appli Hacou » dit dans les 3 premières secondes, une question à commenter à la fin (cartes « A ou B »), récap des 3 étapes, carte « CODE PROMO : HACOO846 · -14 % ».
- Personnage : Jojo (scène modeles/outils/glow3d.js, tenue réglable via GLOW.J / GLOW.A). Voix : Etienne (cartesia c6ccfe32-6bee-484a-a8a2-7a51bee93f99, vitesse 1.05), la même sur toute la série (c'est le narrateur).

## Épisodes
| Jour | Titre | Idée | Tenue de Jojo (GLOW.J) | Question de fin |
|---|---|---|---|---|
| 1 | Le grand tri | Il ouvre son armoire : que des joggings gris. Il garde l'essentiel et retient la règle des 3 basiques (t-shirt blanc, jean droit, baskets blanches). Il ouvre l'appli Hacou pour les trouver. | défaut (jogging, casque, boutons, cheveux en bataille) | « Tu garderais quoi : le jogging ou le jean ? » |
| 2 | Sa vraie taille | Il mesure à plat un t-shirt qui lui va (épaules, poitrine, longueur) et compare au guide des tailles en cm, pas à la lettre. | jogging, sans casque (headset:false) | « Tu connais ta taille en cm ? Oui ou non » |
| 3 | Les bonnes couleurs | Règle des 3 couleurs maximum, des neutres (blanc, noir, beige, marine) + une couleur. | t-shirt blanc + jean : {top:0xf2f2ee, bottom:0x2f4b7c, hood:false, headset:false} | « Plutôt beige ou marine ? » |
| 4 | La première commande | STOP avant de payer : les 3 étapes en détail (installer l'appli, hzklink dans la recherche, code promo HACOO846, vérifier la ligne -14 %). | t-shirt blanc + jean, cheveux toujours en bataille | « Tu mets le code avant ou après le panier ? » |
| 5 | Le colis | Il essaie : ça tombe bien grâce aux mesures du jour 2. Il range le casque, sourit pour la 1re fois. | {top:0xf2f2ee, bottom:0x2f4b7c, hood:false, headset:false, sad:false} | « T'as déjà reçu un colis trop petit ? » |
| 6 | La pièce qui change tout | Une surchemise / veste légère par-dessus le t-shirt blanc + une coupe propre. | {top:0x5b6b4a, bottom:0x2f4b7c, hood:false, headset:false, messy:false, sad:false} | « Veste ou manteau ? » |
| 7 | Avant / après | Révélation : Jojo devient son avatar ; l'avatar à côté montre le Jojo du jour 0 (jogging) pour l'avant/après. | J = {suit:true, top:0x1f2b47, bottom:0x23293a, shoe:0x15151a, headset:false, messy:false, sad:false, acne:false, thin:0.5} ; A = tenue jour 0 (jogging) | « On fait une saison 2 ? » |

## Fabrication
Partir de cfg/hacoo_glow1.py (copie en cfg/jojo_jN.py, NAME = 'jojo_jN'), changer LINES / SPLITS / GLOW_LINES / GLOW.J / BODY selon l'épisode, garder base_duo.css + glow3d.js. Rendu : build.py split / html / stills / mix / render (Three.js est dans modeles/outils/vendor/three.min.js). Livraison : videos-hacoo/serie-jojo/jour-N.mp4.
