# Série « Sami, J-7 avant la soirée » (demande de Badr du 12/12/2026, code HACOO847)

Mini-série TikTok de 7 épisodes pour le compte d'affiliation Hacoo, même concept que la série Jojo mais nouveau personnage, nouveau narrateur et intrigue différente (compte à rebours avant une soirée). Un épisode par jour du 12/12 au 20/12/2026 (tâche « Série Sami (HACOO847) »), LIVRÉ à Badr (il poste lui-même : rien n'est programmé, pas de Metricool). Fichiers : videos-hacoo/serie-sami/jour-N.mp4, modeles/outils/cfg/sami_jN.py.

## Règles (toujours)
- « Hacoo » seulement DIT à l'oral (« l'appli Hacou »), JAMAIS écrit à l'image ni dans les sous-titres, sauf dans le code promo. À l'écran : « l'appli », « Appli shopping ».
- Code promo de CETTE série : HACOO847 (-14 %). À l'écran « CODE PROMO : HACOO847 » (Arial Black, O rond ≠ 0), à l'oral « code promo Hacou huit cent quarante-sept », dans les sous-titres « HACOO847 ». Jamais HACOO846 ni aucun autre code.
- Récap des 3 étapes à la fin de chaque épisode (carte de 4 à 6 s) : 1 installe l'appli · 2 les meilleurs liens du moment sont dans mon canal, en bio · 3 code promo HACOO847 (-14 %). À l'oral : « l'appli Hacou, les meilleurs liens du moment dans mon canal en bio, et moins quatorze pour cent avec le code promo Hacou huit cent quarante-sept ». PAS de « hzklink » dans cette série.
- Pas de panier d'articles ni de prix, pas de marque ni de logo, rien de « ref » / réplique / dupe ; conseils de style génériques et vrais (pas de promesse de résultat).
- Inès n'apparaît jamais à l'image (on parle d'elle seulement) ; ton bienveillant, un peu drôle, jamais moqueur, rien de lourd ou de dragueur insistant.
- Format de départ : @imzeno.ai (storytime glow up) : on garde la mécanique, jamais leur personnage, leur texte ni leur voix. Sami n'est pas Jojo.
- Chaque épisode : 30 à 38 s, 7 à 9 répliques, accroche « J-x » (« LE GRAND SOIR » au jour 7) + « ÉPISODE N / 7 » + titre dès la 1re image, « l'appli Hacou » dit dans les 3 premières secondes, rappel de l'intrigue (Inès, samedi), conseil du jour, récap des 3 étapes, question finale en cartes « A ou B », pastille « CODE PROMO : HACOO847 · -14 % ». Narrateur à la 3e personne.
- Couleur d'accent : corail #ff6b5a. Rien d'important sous 1540 px ni à droite de 950 px ; les cartes ne cachent pas les visages.
- Voix : Marc (Speko audio.synthesize, voice « fr-FR-Marc:MAI-Voice-2.1 », allowedProviders.tts ["azure"], intent fr-FR, speed 1.08), une synthèse par réplique, silences coupés à -35 dB (internes plafonnés à 0,25 s), atempo 1.1, 0,2 s au début et 0,3 s entre répliques -> SPLITS. Vérifier par transcription la réplique du code et toute réplique avec « commande ».

## Personnage
- GLOW.J de base : {skin:0xc08a62, hair:0x141014, top:0xb23a3a, bottom:0x34353c, shoe:0xf0f0f0, thin:0.4, acne:false, stubble:false, headset:false, messy:true, sad:true} (sweat rouge à capuche trop grand, jogging anthracite, cheveux noirs en bataille).
- GLOW.A = « le Sami de samedi soir » (reflet) : {skin:0xc08a62, hair:0x141014, suit:false, hood:false, overshirt:true, top:0x2a3550, tee:0xf2f2ee, bottom:0x1d1f26, shoe:0xf0f0f0, messy:false, sad:false}. Attention : mettre suit:false (sinon le costume par défaut de glow3d.js s'affiche). Seulement quand il a un sens (reflet / objectif).

## Épisodes
| Ép. | Écran | Titre | Idée | Tenue de Sami (GLOW.J) | Question de fin |
|---|---|---|---|---|---|
| 1 | J-7 | L'invitation | Message d'Inès (« Anniv samedi, tu viens ? 🎉 ») ; armoire : que des sweats trop grands. Règle : une tenue = un haut + un bas + des chaussures qui vont ensemble ; il liste ce qui manque, ouvre l'appli. Le reflet A montre l'objectif. | base | « Tu irais en sweat à une soirée ? Oui ou non » |
| 2 | J-6 | La bonne coupe | Ajusté ≠ serré : couture d'épaule au bout de l'épaule, manches au poignet, pantalon qui tombe juste sur la chaussure ; il mesure un haut qui lui va et compare au guide des tailles en cm. | base, hood:true | « Slim ou coupe droite ? » |
| 3 | J-5 | La chemise | Une chemise unie (blanche ou bleu ciel) passe partout ; manches retroussées en deux tours, col ouvert d'un bouton. | {hood:false, top:0xdfe8f5, bottom:0x34353c, messy:true, sad:true} | « Chemise rentrée ou pas ? » |
| 4 | J-4 | Le code avant de payer | STOP avant de payer : les 3 étapes en détail (installer l'appli, les liens du moment dans mon canal en bio, code promo HACOO847, vérifier la ligne -14 % avant de valider). Il commande. | idem jour 3 | « Tu commandes sur ton tel ou sur ton ordi ? » |
| 5 | J-3 | Les chaussures | Le colis arrive ; chaussures propres et sobres (blanches en cuir lisse ou noires), chaussettes de la couleur du pantalon. Il sourit pour la 1re fois. | {hood:false, top:0xdfe8f5, bottom:0x1d1f26, messy:true, sad:false} | « Blanches ou noires ? » |
| 6 | J-2 | Les détails | Coupe de cheveux propre, parfum léger (2 pulvérisations, pas 10), montre simple, ongles propres. | {hood:false, top:0xdfe8f5, bottom:0x1d1f26, messy:false, sad:false} | « Parfum : oui ou non ? » |
| 7 | LE GRAND SOIR | Samedi soir | Révélation : Sami devient son reflet (tenue A) ; le reflet montre le Sami du jour 1 (avant/après). Cliffhanger : « Et Inès ? Je vous raconte si vous êtes assez nombreux en commentaire. » | J = tenue A ; A = look de base | « Tu veux savoir ce qu'Inès a dit ? Oui ou oui » |

## Fabrication
Copier le dernier cfg/sami_j*.py (ou cfg/jojo_j*.py pour le 1er), garder base_duo.css + glow3d.js. Attention : la classe .bub existe déjà dans base_duo.css (bulle ronde) : pour les bulles de message, utiliser .sbub. Les data-g="L.G" doivent viser un groupe de sous-titres qui existe (G < nombre de groupes de la réplique L), sinon l'élément n'apparaît jamais. build.py split / html / stills / mix / render.

## Journal
- 12/12/2026 : épisode 1/7 « L'invitation » (J-7).
- 13/12/2026 : épisode 2/7 « La bonne coupe » (J-6). Plans : éviter 'mid' et 'desk' sous une carte haute (la carte cache la tête) ; 'close' et 'wide' laissent le visage libre.
- 14/12/2026 : épisode 3/7 « La chemise » (J-5). Sami en chemise bleu ciel (top 0xdfe8f5) ; plans close / wide uniquement, cartes en haut.
- 15/12/2026 : épisode 4/7 « Le code avant de payer » (J-4). Les 3 étapes en détail (téléphone dessiné « Appli shopping », champ code HACOO847 + APPLIQUER, ligne « -14 % » + tampon VALIDÉ), aucun prix. En plan 'wide', garder les cartes en haut sous ~620 px de hauteur (sinon elles touchent la tête).
- 16/12/2026 : épisode 5/7 « Les chaussures » (J-3). Colis (autocollant carton), cartes « propres & sobres », baskets blanches cuir lisse / noires, chaussettes = couleur du pantalon, tampon « 1ER SOURIRE ». Pantalon foncé 0x1d1f26, sad:false.
- 17/12/2026 : épisode 6/7 « Les détails » (J-2). Cartes DÉTAIL 1 à 4 (ciseaux « coupe propre », flacon sans marque « léger : 2 pulvérisations / ~~10~~ », montre simple, main « ongles propres & courts »), tampon « PRESQUE PRÊT ✨ », question OUI/NON parfum. Cheveux coiffés (messy:false). Sous-titre long en fin de réplique : couper en 2 groupes, sinon le point passe seul à la ligne.
- 18/12/2026 : épisode 7/7 « Samedi soir » (LE GRAND SOIR). Sami en tenue A (surchemise marine, t-shirt blanc, pantalon foncé, baskets blanches), reflet = look du jour 1 (plans duo / avatar). Cartes « APRÈS » (4 pièces), « CE QU'IL A APPRIS EN 7 JOURS » (en plan 'wide' : carte compacte .chk.tight, sinon elle cache la tête), cliffhanger « Et Inès ? », question OUI ou OUI. Série terminée.
