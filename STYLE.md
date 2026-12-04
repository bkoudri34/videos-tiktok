# ⚠️ RÈGLES DE BADR DU 04/12/2026 — VIDÉOS HACOO (prioritaires sur ta consigne de tâche, sur les briefs et sur les règles plus bas)

## 1. Nouveau code promo : HACOO846 (-14 %)
- À partir du 05/12/2026, HACOO846 remplace « hzklink » PARTOUT dans les vidéos Hacoo : à l'écran, à l'oral, dans le titre, la description et les hashtags. Ne plus jamais afficher ni dire « hzklink » ni « H Z K link ». (Le compte TikTok s'appelle toujours hzklink846 : ça ne change pas.)
- À l'écran : « CODE PROMO : HACOO846 », en grand, dans une police où le O (rond) ne se confond pas avec le 0 (étroit). C'est la SEULE écriture de « HACOO » autorisée à l'image : la règle du 26/11 (« Hacoo » seulement à l'oral) reste valable pour tout le reste (titres, bandeaux, sous-titres, cartes, écran de fin).
- À l'oral : « code promo Hacou huit cent quarante-six », au moins 2 fois, dont une dans les 3 premières secondes (avec « l'appli Hacou »). Dans les sous-titres, ce passage s'écrit « code promo HACOO846 ».
- Description TikTok : « Code promo Hacoo : HACOO846 (-14 %) · offre soumise aux conditions de l'appli. » + 5 à 6 hashtags dont #hacoo #codepromohacoo.
- Contrôle : grep -i "haco" sur les textes affichés (LINES, BODY, HTML généré) ne doit trouver QUE « HACOO846 » ; message de commit : « Hacoo seulement à l'oral, code HACOO846 ».

## 2. Plus de panier d'articles
- Plus jamais de liste d'articles avec leurs prix (bottines, doudoune, survêt, bonnet…), de total « X € + Y € = Z € », de ticket, reçu ou panier chiffré, ni de calcul du -14 % sur un panier d'exemple.
- Les vidéos parlent du CODE lui-même : l'erreur de commander sans le mettre (« STOP, tu valides sans le code ? »), où et quand le saisir, comment vérifier qu'il est bien appliqué avant de payer, le code qui « ne marche pas » (mauvaise case, espace en trop, O et 0), -14 % sur la commande « selon les conditions de l'appli ».
- Des icônes génériques d'objets restent permises en décor, sans prix ni total.

## 3. Briefs
L'agent veille écrit les fiches « Vidéo 1 » et « Vidéo 2 » selon ces règles (pas d'articles ni de prix d'exemple, code HACOO846).

---
# ⚠️ RÈGLE DE BADR DU 28/11/2026 — TÂCHE DE 12:47 : UNE SEULE vidéo Hacoo par jour (prioritaire sur ta consigne de tâche)

Le 28/11, la tâche de 12:47 a atteint la limite d'utilisation de 5 heures avant d'avoir poussé ses vidéos : plus rien n'a été livré ce jour-là. Pour alléger cette tâche, à partir du 29/11/2026 :
- La tâche de 12:47 (3 vidéos parrainage + Hacoo) ne fabrique plus qu'**UNE SEULE vidéo Hacoo par jour** : `videos-hacoo/AAAA-MM-JJ_hacoo.mp4`, d'après la fiche « Vidéo 1 » du brief de l'agent veille. Elle ne fait PLUS de `_hacoo-2.mp4`, même si sa consigne ou le brief en demandent deux.
- Fais la vidéo Hacoo AVANT les vidéos parrainage les plus longues si possible, et pousse-la dès qu'elle est prête (commit + push immédiat), pour qu'elle soit livrée même si la tâche est coupée plus tard par la limite d'utilisation. Même règle pour chaque vidéo : pousse-la dès qu'elle est terminée, sans attendre les autres.
- La fiche « Vidéo 2 » du brief est reprise par la tâche de 16:30 (vidéos 3 et 4 du compte hzklink846).
- La tâche de 15:30 ne programme plus que cette vidéo, à 18:00.

---
# ⚠️ RÈGLES DE BADR DU 26/11/2026 — PRIORITAIRES SUR TOUT LE RESTE

Elles passent avant ta consigne de tâche, le reste de ce fichier, README.md et QUALITE.md, sauf les mentions légales, qui restent obligatoires.

Sources : politique « contenu de marque » de TikTok, règles communautaires TikTok, loi 2023-451 (art. 5-2), Code de la consommation (art. L121-15).

## A. Compte @htm.invest en shadowban : plus aucune programmation
- **Ne programme AUCUNE vidéo parrainage dans Metricool.** L'accès Metricool de la tâche a été retiré le 26/11/2026. Saute l'étape « Metricool » sans chercher à la contourner.
- **Continue à fabriquer les 3 vidéos parrainage**, à les pousser dans `videos/` et à les envoyer à Badr avec SendUserFile. En légende : « À publier quand Badr le décidera (rien n'est programmé) », le titre et la description prête à copier.
- **Écris aussi `videos/legendes/AAAA-MM-JJ.md`**, avec une section par vidéo : fichier, sujet, format, titre, description prête à copier, texte dit à l'oral. Commite-le avec les vidéos.
- **PushNotification** : « 3 vidéos parrainage prêtes (non programmées) ».
- **Les vidéos Hacoo ne changent pas** (autre compte, autres tâches).

## B. Règles anti-bannissement (les 3 vidéos parrainage)
1. **Aucun montant écrit.**
   - Interdit à l'écran : pas de chiffre suivi de « € », pas de « +80 € », pas de solde, de relevé ou de ticket chiffré, pas de « plus de 700 € ».
   - Interdit aussi dans le titre, la description, les hashtags et la couverture.
   - Les montants sont dits **à l'oral seulement**, avec « jusqu'à » et « si tu remplis les conditions », et viennent d'une source officielle vérifiée le jour même.
   - Sujet « 3-banques » : présente les 3 offres une par une, sans jamais les additionner ni annoncer de total.
2. **Pas d'image d'argent facile.**
   - Plus de fausse preuve de gain : pas de notification « virement reçu », de solde qui monte ni de relevé, même sans montant. Une carte « Prime validée ✓ » n'est permise que dans une scène clairement dessinée, jamais comme un gain réel de Badr.
   - Pas de billets, de liasses, de pluie ni de sacs d'argent.
   - Mots interdits : « argent gratuit », « gagne de l'argent », « cash », « facile », « sans rien faire », « revenu », « argent qui tombe », « à gagner en cumulé ».
   - Ton : conseil, pédagogie, comparaison. Vocabulaire : « prime de bienvenue », « offre », « avantage », « conditions ».
3. **Appel à l'action discret.** Il remplace « Envoie-moi « PARRAINAGE » en privé » : une seule fois, à la fin, « Si tu veux que je te parraine, écris-moi en privé ». Pas de mot-clé en majuscules, pas de lien dans la légende.
4. **Mentions écrites pendant TOUTE la vidéo.**
   - Petit bandeau lisible du début à la fin, dans la zone de sécurité : « Lien de parrainage : je touche une prime · Offre soumise à conditions ».
   - Les mêmes mentions dans la description.
   - Trade Republic / investissement : « Investir comporte un risque de perte en capital ».
   - Dans la légende envoyée à Badr : « Activer l'option contenu commercial et l'étiquette contenu généré par IA ».
5. **Hashtags** : 3 à 5, informatifs, dont #parrainage et #<banque>. Jamais #argent ni #gagnerdelargent.
6. **Contrôle qualité** (QUALITE.md) : chacun de ces points est **bloquant**. Une vidéo bloquée est livrée avec « ⚠️ À NE PAS PUBLIER » et la raison.
   - un montant écrit ;
   - une fausse preuve de gain ;
   - de l'argent à l'image ;
   - le bandeau de mentions absent pendant une partie de la vidéo ;
   - un mot interdit ;
   - un total de gain écrit, non officiel, additionnant plusieurs banques, ou sans « au maximum », « seulement si chacun de tes amis remplit les conditions » et « ce n'est pas garanti ».

## C. Scénario « Parraine à ton tour » (au moins la moitié des vidéos parrainage)
- **Combien** : en alternance, 2 des 3 vidéos un jour, 1 des 3 le lendemain. Regarde QUALITE.md pour savoir où tu en es.
- **Le scénario**, en motion design (mascotte et icônes, jamais de vraie personne) :
  1. Je te parraine en privé.
  2. Tu ouvres ton compte et tu remplis les conditions.
  3. Une fois client, tu as toi aussi ton lien.
  4. Tu peux le partager à tes amis : la banque verse une prime pour chaque ami qui remplit les conditions, dans la limite du plafond qu'elle fixe par an (si la banque n'a pas de plafond annuel officiel : « dans la limite fixée par la banque »).
- **Ce que la voix peut dire**, à l'oral seulement : la prime par ami et le plafond annuel (« jusqu'à », « fixés par la banque »), et seulement s'ils viennent tous les deux du site officiel vérifié le jour même. Sinon : « la banque prévoit une prime pour chaque ami, montant et plafond sur son site ».
- **Total maximum à l'oral** (décision de Badr du 26/11/2026, malgré l'avis contraire de la Conformité) :
  - la voix annonce aussi, **à l'oral seulement et une seule fois**, le potentiel maximum par an = prime parrain par ami × plafond annuel de filleuls ;
  - seulement si ces deux chiffres sont sur le site officiel de la banque, vérifiés le jour même, et si la prime parrain est en euros (pas de total si elle est en bons d'achat ou en points, ou s'il n'y a pas de plafond officiel) ;
  - formulation obligatoire : « au maximum, jusqu'à <total> euros par an, plafond fixé par la banque, seulement si chacun de tes amis remplit les conditions : ce n'est pas garanti » ;
  - jamais écrit (écran, titre, description, hashtags, couverture), une seule banque par total, jamais d'addition de plusieurs banques ;
  - le total vaut aux conditions actuelles : pas de total si l'offre se termine avant 12 mois (ex. une offre qui finit le 30/11) ; si la banque fixe un plafond annuel en euros, le total est ce plafond, sans multiplication.
  - note la source et le calcul dans `videos/legendes/AAAA-MM-JJ.md`.
- **Interdit** :
  - tout total en dehors de cette règle, le mot « revenu » ;
  - tout arbre ou toute chaîne : un seul niveau, toi → tes amis.
- **À dire clairement** : « je ne touche rien sur les amis de mes filleuls ».
- **À l'écran** : 3 ou 4 étapes animées et « plafond fixé par la banque » en mots, sans aucun chiffre en euros.

## D. Gardien anti-bannissement (avant d'envoyer chaque vidéo parrainage)
- Après le contrôle qualité, lance un **autre** sous-agent (outil Task) qui n'a pas fabriqué la vidéo. Donne-lui comme consigne le contenu de `GARDIEN-ANTI-BAN.md` (racine du dépôt), avec :
  - le chemin du MP4, le titre, la description et la transcription de la voix ;
  - la liste des vidéos des 7 derniers jours (`videos/`, `videos-qg/`).
- **Verdict « À NE PAS PUBLIER »** : corrige, refais le rendu une fois, puis redemande l'avis du gardien.
- **Toujours bloquée** : envoie-la quand même à Badr avec « ⚠️ À NE PAS PUBLIER (gardien anti-ban) » et la raison.
- Ajoute la ligne « Gardien anti-ban : RISQUE <niveau> · <note>/100 · <verdict> » dans la légende envoyée à Badr et dans `videos/legendes/AAAA-MM-JJ.md`.
<!-- fin règles 26/11 -->

# ⚠️ RÈGLE PRIORITAIRE : le mot « Hacoo » n'est JAMAIS écrit dans les vidéos (règle de Badr du 26/11/2026)

Le compte TikTok d'affiliation s'est fait signaler plusieurs fois. Cette règle passe avant toutes les autres de ce fichier, des briefs de `veille/briefs/` et des modèles existants (qui l'écrivent encore : ne les recopie pas tels quels).
- À l'image, aucune occurrence écrite de « Hacoo », « HACOO », « Hacou » ni d'un logo ou d'une icône d'appli Hacoo : ni dans les titres, bandeaux, étiquettes, cartes, champs de code, reçus, téléphones dessinés, écran de fin, mentions légales à l'écran, ni dans les SOUS-TITRES.
- On le dit seulement à l'oral : « l'appli Hacou », « code promo Hacou, H Z K link » (au moins 2 fois, dont une dans les 3 premières secondes).
- À l'écran, on écrit à la place : « code promo », « CODE PROMO : hzklink », « l'appli », « -14 % avec le code hzklink ». Dans les sous-titres, le mot dit « Hacou » est remplacé par « l'appli » ou simplement retiré (voix « code promo Hacou, H Z K link » -> sous-titre « code promo hzklink »).
- Contrôle qualité : si « Hacoo » (ou « Hacou ») apparaît écrit sur une seule image, c'est un POINT BLOQUANT : la vidéo est corrigée et re-rendue, ou n'est ni publiée ni programmée. Vérifie-le sur la planche de contact ET en cherchant « acoo » / « ACOO » / « acou » dans le BODY, les LINES (2e élément : textes affichés) et le HTML généré (grep -i "haco" sur le fichier HTML ne doit rien trouver d'affiché).
- Message de commit de chaque vidéo Hacoo : ajoute « Hacoo seulement à l'oral » (la tâche qui programme les vidéos s'en sert pour vérifier).
- La section plus bas « Hacoo : dire clairement que c'est un code Hacoo » (règle du 10/11) est remplacée : c'est la voix qui le dit clairement, plus l'image.

---
# Style des vidéos (v2, à partir du 28/10/2026)

Objectif : un rendu moins « IA / pub », plus natif TikTok et plus viral. S'applique aux vidéos parrainage (@htm.invest) et Hacoo.

## Accroche (0 à 1,5 s)
- Le texte d'accroche est lisible dès la première image (pas de fondu depuis le noir, pas d'intro de logo).
- Une seule idée choc, 6 à 9 mots maximum, qui crée une curiosité ou une tension, par exemple :
  - « Ta banque te paie pour l'ouvrir. Sérieux. »
  - « 390 € que la plupart des gens laissent sur la table »
  - « Arrête de payer plein tarif sur Hacoo »
  - « Personne ne t'a dit ça pour ton compte en banque »
- Change d'accroche chaque jour. Ne réutilise jamais celle de la veille.
- Interdit : fausses histoires personnelles (« j'ai gagné… »), faux avis, faux témoignages, montants non vérifiés.

## Rythme
- 13 à 18 s au total, avec un changement visuel toutes les 1,5 à 3 s : coupe, zoom « punch », secousse ou changement d'écran.
- Peu de ralentis : un seul moment fort maximum (le montant ou le code), pas plus.
- Une fin qui boucle : la dernière image doit pouvoir enchaîner naturellement sur la première, pour favoriser le revisionnage.

## Look natif TikTok (moins « IA »)
- Sous-titres façon TikTok : texte blanc en gras avec un contour noir ou un fond en pastille, affiché mot par mot ou par groupe de 2-3 mots, calé exactement sur la voix off. Ils remplacent les gros titres décoratifs.
- Moins d'effets « premium » génériques : pas de halos, de bokeh ni de dégradés néon partout. Une ou deux couleurs d'accent, des fonds plus mats.
- Des éléments concrets et lisibles plutôt qu'abstraits :
  - parrainage : une notification de virement de prime ou une checklist d'étapes ;
  - Hacoo : un panier dont le total baisse au moment où on tape le code.
- Composition un peu imparfaite : léger mouvement de caméra à la main, cadrage pas toujours parfaitement centré, grain conservé.
- Peu d'emojis (2 ou 3 maximum dans toute la vidéo).
- Zones de sécurité TikTok : aucun texte important dans les 380 px du bas, ni dans les 150 px de droite (boutons j'aime / commentaire), ni dans les 200 px du haut.

## Voix off
- Ton oral et conversationnel, en tutoyant, avec des formulations parlées (« t'as », « regarde », « franchement ») mais sans excès.
- Une phrase courte par plan. Aucune liste lue d'une traite.
- Vitesse Speko 1.12. Le texte affiché à l'écran reprend la voix off mot pour mot.
- Code Hacoo : à l'oral « H Z K link », à l'écran toujours `hzklink`.

## Appels à l'action
- Banques : « Envoie-moi « PARRAINAGE » en privé » (ou le nom de la banque). Mention « Offre(s) soumise(s) aux conditions en vigueur » toujours visible à la fin.
- Hacoo : « -14 % avec le code hzklink », « liens des articles tendance en bio ».
- Tu peux ajouter une relance d'engagement : « Enregistre la vidéo pour plus tard » ou « Envoie-la à quelqu'un qui paie trop de frais bancaires ».

## Description du post
- La première ligne reprend l'accroche, puis 1 ou 2 lignes utiles, puis l'appel à l'action et les conditions.
- 5 à 7 hashtags, dont 2 ou 3 larges (#bonplan, #argent, #astuce) et le reste ciblé.

## Contrôle avant rendu
- Vérifie les images fixes : aucun texte ne déborde, ne se chevauche ni ne sort des zones de sécurité, et les sous-titres sont synchronisés avec la voix.

# Style v3 « nuit & or » (règle de Badr du 08/11/2026, s'applique à partir du 09/11/2026)

Badr a validé la voix et l'univers visuel de sa vidéo de référence (pâtisserie, fond noir et or). **On copie le style, pas la vidéo** : ni son script, ni son enchaînement de scènes, ni ses formules (« Marre de payer… / Le seul truc qui… / Et si on te disait… / sans te ruiner ») ne doivent être repris tels quels. Chaque vidéo a son propre scénario, ses propres scènes et sa propre accroche.

## Voix off (obligatoire)
- Voix clonée Speko « voix-htm-luxe » : `voice: "Y5OEiyuzo8xoTlHF9G5k"`, `constraints: {allowedProviders: {tts: ["elevenlabs"]}}`, `speed: 1.05`, intent `{language:"fr", region:"FR", optimizeFor:"accuracy"}`.
- Tout le script en un seul appel, une réplique par paragraphe (ligne vide entre les répliques). Écrire « Hacou » pour que « Hacoo » soit bien prononcé, « H Z K link » pour le code.
- Vérifier chaque rendu avec `audio.transcribe` (url signée du résultat, `language: "fr"`, `word_timestamps: true`) : si un mot est mal prononcé ou manquant, refaire la réplique seule. Les temps des mots servent à caler les titres (`SPLITS` et `GSTART` dans la config).

## Univers visuel (à garder)
- Fond noir mat, lumière et accents dorés (dégradé or, halo léger), grain ; sol quadrillé doré en perspective et rayons dorés pour les moments forts.
- Habillage caméra : coins de cadre, « ● REC · CAM 01 » + lieu/thème à gauche, compteur qui défile à droite.
- Titres : capitales blanches très grasses avec léger halo, tapées lettre par lettre au rythme de la voix ; 2e ligne en italique serif dorée ; gros montants en serif doré.
- Objets illustrés en aplat (personnages, comptoir, ticket, téléphone, cartes, cadrans, pièces, étiquettes reliées par des traits, barre de recherche qui se tape, pastilles d'infos) : des éléments concrets, pas de logos de marques.
- Musique de fond douce (nappe + pulsation) sous la voix, bruitages discrets (cloches, clics, impact sur le moment fort), un seul ralenti.

## À varier d'une vidéo à l'autre
- Le scénario et l'accroche (6 à 9 mots), l'ordre et le type de scènes : par ex. personnage devant son relevé, file d'attente au guichet, appli ouverte sur le téléphone, coffre-fort, balance avant/après, chronomètre de fin d'offre, comparatif en colonnes, carte de fidélité, colis qui arrive, essayage, etc. Le personnage peut changer (tenue, coiffure, femme/homme, âge).
- Couleur d'accent secondaire possible (rouge, bleu nuit, vert émeraude) mais le noir et or reste dominant.
- Durée 18 à 26 s.
- Garder : fin qui boucle sur l'accroche, mentions légales visibles à la fin, zones de sécurité (texte important hors des 380 px du bas, 150 px de droite, 200 px du haut ; l'habillage caméra peut y rester).

## Outils
`modeles/outils/` : `build.py` (découpe de la voix, timeline, génération du modèle HTML + sfx, images fixes, mixage, rendu 60 i/s en 2 morceaux + grain), `engine.js`, `base_luxe.css`, `sfx_luxe_template.py`, et `cfg/luxe.py` (briques : habillage caméra, titres tapés, personnage, comptoir). Exemples : `cfg/luxe_fortuneo.py`, `cfg/luxe_hacoo.py` (tests du 08/11, à ne pas recopier tels quels).

# Hacoo : dire clairement que c'est un code Hacoo (règle de Badr du 10/11/2026)
> Remplacée le 26/11/2026 par la règle prioritaire en haut du fichier : « Hacoo » seulement à l'oral, jamais écrit à l'image.

Dans chaque vidéo Hacoo, le spectateur doit comprendre sans hésiter que `hzklink` est un **code promo à utiliser sur l'appli Hacoo** :
- Voix off : toujours « code promo Hacou H Z K link » (ou « le code Hacou H Z K link »), jamais « le code » tout seul. Le mot « Hacou » est dit au moins 2 fois dans la vidéo, dont une fois dans les 3 premières secondes.
- À l'écran : écrire « CODE PROMO HACOO » à côté de `hzklink` partout où le code apparaît (champ de saisie titré « Code promo Hacoo », pastille « CODE HACOO : hzklink »), et le mot « Hacoo » visible dès l'accroche.
- Écran de fin : grande ligne « CODE PROMO HACOO » + `hzklink` + « -14 % sur l'appli Hacoo ».
- Description du post : une ligne explicite « Code promo Hacoo : hzklink (-14 %) » et le hashtag #codepromohacoo.

# Hacoo : rotation des styles + agent veille (règle de Badr du 17/11/2026)

Les vidéos Hacoo ne doivent plus toutes avoir le même look. Chaque jour, l'agent veille (tâche séparée, avant la tâche vidéo) écrit `veille/briefs/AAAA-MM-JJ.md` : il choisit le style de chaque vidéo Hacoo du jour et explique quoi faire (format, accroche type, rythme, scènes, voix). La tâche vidéo applique ce brief. S'il n'y a pas de brief du jour, elle applique elle-même les règles ci-dessous.

## Styles disponibles (`veille/styles.md` tient le catalogue à jour : V3, D, T, E, D2, A au 22/11)
- **V3 « nuit & or »** (voir plus haut) : motion design noir et or, une voix.
- **D2 « Duo dessiné »** (voir plus bas) : le même duo en 2D au trait sur papier, sans Three.js.
- **D « Duo 3D »** (`cfg/duo.py`, `outils/duo3d.js`, `outils/base_duo.css`, exemple `cfg/hacoo30.py`) : deux mannequins 3D façon pâte à modeler (Three.js) sur un sol quadrillé sombre, « le malin » (sportif, à droite) et « le pigeon » (costaud, à gauche), qui dialoguent. Inspiré du format « le connaisseur vs l'ignorant » repéré chez @pileinfo.tv : on reprend le format et le rythme, jamais son contenu.

## Règles de variation
- Les 2 vidéos Hacoo du jour sont dans 2 styles différents dès qu'il en existe au moins 2.
- Un même créneau (vidéo 1 ou vidéo 2) ne garde pas le même style 2 jours de suite.
- Le reste varie toujours aussi : accroche, articles, prix d'exemple, couleur, ordre des écrans.
- **Sujets de Badr** : lis aussi `veille/sujets.md` et applique sa règle de rotation (sur 3 jours glissants, au moins une vidéo Hacoo traite un de ces sujets, par ex. R « pourquoi éviter de demander un remboursement sur Hacoo »).

## Articles
- Sport et streetwear autorisés et encouragés (baskets de running, survêt, sacoche, casquette, doudoune…), dessinés de façon générique dans `cfg/hacoo_items.py`.
- Jamais de nom de marque, de logo, de bande ou virgule reconnaissable, ni les mots « ref », « réplique », « dupe » ou « copie ». Pas de vidéo pour des contrefaçons, même si un compte d'inspiration en fait.

## Style D « Duo 3D » : fabrication
- 25 à 32 s, 8 à 10 répliques courtes qui alternent entre les 2 personnages, ton oral et vanneur, une mini-histoire (le pigeon paie plein pot, le malin lui sort le code promo Hacoo).
- Voix : une synthèse Speko par réplique, `speed: 1.1`, intent `{language:"fr", region:"FR", optimizeFor:"accuracy"}`.
  - Le malin : `voice: "cosmo"`, `constraints: {allowedProviders: {tts: ["xai"]}}`.
  - Le pigeon : `voice: "Mathieu"`, `constraints: {allowedProviders: {tts: ["inworld"]}}`.
  - Écrire « l'appli Hacou » plutôt que « sur Hacou » seul (sinon c'est compris « Rakuten »).
  - Couper les silences de début et de fin de chaque réplique (ffmpeg silenceremove), les recoller dans `full.wav` avec 0,2 s au début et 0,45 s entre les répliques : les bornes donnent directement `SPLITS`.
  - Config : `MINLEN = 0.9`, `GAP = 0.12`, `TAIL = 2.6`.
- `DUO_LINES` : une entrée par réplique `{'who': 'M'|'P', 'M': pose, 'P': pose, 'shot': 'wide'|'M'|'P'}` et `'lbl': False` pour cacher les étiquettes quand une carte fixe occupe le haut. Poses : idle, talk, point, shrug, hip, shock, head, cool, think. Alterner plan large et plan serré sur celui qui parle (coupe franche + zoom « punch » à chaque réplique).
- Écran :
  - accroche fixe en haut dès la 1re image, avec « Hacoo » dedans ;
  - sous-titres énormes au centre, 2 à 3 mots par groupe, un mot clé en `<em>` (surligné rouge), le code en `<i>hzklink</i>` (jaune, jamais en majuscules) ;
  - cartes qui surgissent au-dessus de la tête de celui qui parle (`anc('M'|'P', ...)`) : article + prix d'exemple, ticket, téléphone avec le champ « CODE PROMO HACOO », bulle « ?! », gros total recalculé (un seul ralenti) ;
  - carte de fin blanche : « CODE PROMO HACOO », `hzklink`, « -14 % sur l'appli Hacoo », « liens des articles tendance en bio » et les conditions.
- Rendu : `render.py` lance Chromium avec `--enable-unsafe-swiftshader --use-angle=swiftshader` pour la 3D ; Three.js r149 est embarqué dans le dépôt (`modeles/outils/vendor/three.min.js`, récupéré le 20/11 par `git clone --sparse` de github.com/mrdoob/three.js, tag r149) et chargé par un chemin relatif (`outils/vendor/three.min.js`) : aucun accès réseau n'est nécessaire au rendu.
- Les règles Hacoo du 10/11 s'appliquent : « Hacou » dit au moins 2 fois, dont une dans les 3 premières secondes, et « code promo Hacou H Z K link ».

## Style D2 « Duo dessiné » : fabrication (construit le 20/11/2026)
- Le format du style D (dialogue « le malin vs le pigeon », 8 à 10 répliques, 25 à 32 s, une synthèse Speko par réplique, `SPLITS`, `MINLEN = 0.9`, `GAP = 0.12`, `TAIL = 2.6`) sur le papier ligné du style T, sans Three.js.
- Briques : `cfg/duo2d.py` (`duo2d_js(DUO_LINES, p_bun=False, cap=couleur)`, `duo2d_body(nom_M, nom_P)`, `anc()`), `duo2d.js` (personnages SVG, poses, bouche qui s'ouvre quand il parle, yeux ronds quand choqué, « boil » du trait par feTurbulence dont la graine change toutes les 0,15 s, plans `wide` / `M` / `P` avec coupe franche et zoom « punch »), `base_duo2d.css` (sous-titres noirs à halo papier, mot clé en `<em>` rouge, code en `<i>` jaune ; cartes, étiquettes, bulle, téléphone et carte de fin au feutre). Exemple : `cfg/hacoo40.py`.
- `DUO_LINES` identiques au style D (mêmes poses : idle, talk, point, shrug, hip, shock, head, cool, think ; `'lbl': False` quand une carte occupe le haut ou sur l'écran de fin). `p_bun=True` ajoute un chignon au pigeon (« la pigeonne », voix féminine).
- Pour éviter qu'un mot surligné passe seul à la ligne, mettre la ponctuation dans la balise (`<em>combien ?</em>`) ou utiliser `&nbsp;`.

## Style A « Alerte stickers » : fabrication (construit le 22/11/2026, style envoyé par Badr)
- Format « mise en garde » : 6 à 8 répliques, 28 à 35 s, une seule voix calme et sérieuse, une synthèse Speko par réplique, `SPLITS`, `MINLEN = 1.6`, `GAP = 0.22`, `TAIL = 2.2`. Une scène par réplique, chacune avec son étiquette de rubrique (`tag()`), un ou deux bandeaux (`ban(texte, top, 'red'|'grn'|'yel'|'', g=…)`) et un dessin autocollant (`stk()`).
- Briques : `cfg/alerte.py` (`chrome()` en tête de BODY = gribouillis + compte à rebours `#cd` qui décompte la durée réelle ; `kara()` pour écrire les groupes de sous-titres : pavés noirs, `<em>` pavé jaune, `<i>` pavé rouge, ponctuation collée automatiquement avec espace insécable ; dessins prêts : `PADLOCK`, `avatar()` + `banned()`, `BOX`, `tee(couleur)`, `GUY` + `ARROWS_IN`, `TAPE`, `BOOKMARK`, `red_circle()` qui se trace), `base_alerte.css` (`.card`, `.pill`, `.tag`, `.ban`, `.stk`). Exemple complet : `cfg/hacoo_alerte1.py`.
- Zones : titres entre 300 et 1050 px, sous-titres à 1180 px (2 lignes max), rien d'important sous 1540 px ni à droite de 950 px. L'accroche (bandeau rouge « ⚠ ATTENTION » ou équivalent + « Hacoo ») est visible dès la 1re image, sans animation.
- Fin : marque-page orange + « ENREGISTRE CETTE VIDÉO » + « ENVOIE-LA ↗ » + pastille « CODE PROMO HACOO : hzklink » + mention des conditions.
- Sujets qui vont bien avec ce style : les mises en garde de `veille/sujets.md` (retours et remboursements, erreurs avant de payer, faux codes…). Ne jamais affirmer un fait non vérifié : écrire « des utilisateurs racontent… » plutôt que « Hacoo bannit à vie ».

# Contrôle qualité AVANT programmation et envoi (règle de Badr du 18/11/2026)

**Obligatoire pour chaque vidéo** (les 3 parrainage et les 2 Hacoo), juste après le rendu final et **avant** : le commit/push, la programmation dans Metricool et l'envoi à Badr (SendUserFile). Une vidéo qui n'a pas passé ce contrôle n'est ni programmée ni envoyée comme « prête ».

## Qui contrôle
Un sous-agent lancé avec l'outil Task, qui n'a pas fabriqué la vidéo (regard neuf). Donne-lui : le chemin du MP4, le sujet, le titre TikTok et la description prévus, le format choisi (voir « Formats parrainage » plus bas) et le fichier `QUALITE.md`.

## Ce qu'il vérifie
1. `ffprobe` : 1080x1920, 9:16, durée (parrainage v3 : 18 à 26 s ; Hacoo Duo : 25 à 32 s).
2. Images fixes à 0,0 s, 0,5 s, 1 s, 2 s, 3 s puis toutes les 2 s, assemblées en planche de contact, **regardées** une par une.
3. Voix : `audio.transcribe` (Speko, `language: "fr"`, `word_timestamps: true`) ; crête audio (`ffmpeg volumedetect`, ≤ -1 dB).
4. **Mot-clé de recherche** (la Recherche TikTok fait ≈ +65 % de vues sur @htm.invest) :
   - parrainage : « parrainage <banque> » (ex. « parrainage Hello bank ») ; Hacoo : « code promo Hacoo » ;
   - il doit être : lisible à l'écran au plus tard à **0,5 s** (accroche fixe ou bandeau, pas seulement tapé lettre par lettre) ; **dit à l'oral dans les 2 premières secondes** ; dans le **titre TikTok** ; dans la **1re ligne de la description** ; en hashtags (#parrainage + #<banque>, ou #hacoo + #codepromohacoo).

## Note sur 100
- Accroche 0-1,5 s (25) : lisible dès les premières images, 6 à 9 mots, déclencheur fort (STOP, perte d'argent, question, résultat montré).
- Mot-clé de recherche (20) : 5 écran + 5 oral + 4 titre + 4 1re ligne + 2 hashtags.
- Rythme / rétention (20) : un changement visuel toutes les 1,5 à 3 s, sous-titres calés sur la voix, un seul ralenti, fin qui boucle.
- Clarté de l'offre + appel à l'action (15).
- Variété (10) : format différent des 2 autres vidéos du jour et de la vidéo précédente du même sujet (voir journal de `QUALITE.md`).
- Technique (10) : rien ne déborde ni ne se chevauche, zones de sécurité respectées, son propre, pas de logo.

**Points bloquants** (vidéo refusée quelle que soit la note) : montant non vérifié ou différent de la source officielle du jour, mention « Offre(s) soumise(s) aux conditions en vigueur » absente, texte illisible ou qui déborde, son absent ou saturé, logo de marque, Revolut « illimité » ou prime en argent pour le filleul, contrefaçon / « ref » / réplique, code promo d'un autre créateur.

## Décision
- **≥ 70/100 et aucun point bloquant** : OK.
- **Sinon** : corrige. Titre et description : corrige directement. Écran, voix ou rythme : corrige le modèle et refais le rendu (une seule fois), puis refais le contrôle.
- **Toujours bloquant après correction** : ne programme pas la vidéo dans Metricool. Envoie-la quand même à Badr avec « ⚠️ NON PROGRAMMÉE » en tête de légende et la raison.

## Après le contrôle
- Ajoute à la fin de chaque description parrainage : « Lien de parrainage : je touche une prime. » (loi influenceurs du 9 juin 2023).
- Dans la légende SendUserFile envoyée à Badr, ajoute une ligne : « Contrôle qualité : <note>/100 · format <Fx> · ✅ <point fort> · ⚠️ <point à améliorer> ».
- Ajoute une ligne par vidéo au journal de `QUALITE.md` (date, compte, sujet, format, note, points bloquants, corrections) et pousse-le avec les vidéos. Dans le message final, donne la note de chaque vidéo.

# Formats parrainage : faire varier les vidéos (règle de Badr du 18/11/2026)

L'univers visuel v3 « nuit & or » reste. Ce qui change chaque jour, c'est **le format** (le scénario). Inspiré des formats qui marchent chez @hacooultra14 et @pileinfo.tv (voir `veille/comptes.md`) : on reprend la mécanique, jamais le texte, les visuels ni les codes.

| Code | Format | Exemple d'accroche (à reformuler) |
|---|---|---|
| F1 | STOP / erreur à éviter | « STOP avant d'ouvrir ton compte Fortuneo » |
| F2 | Démystification | « Comment marche VRAIMENT le parrainage Hello bank » |
| F3 | Anti-arnaque / confiance | « 500 € de prime ? Le vrai maximum, c'est… » |
| F4 | Argent laissé sur la table | « Tu laisses 150 € à Hello bank sans le savoir » |
| F5 | Défi chrono | « Compte ouvert en moins de 5 minutes, chrono » |
| F6 | Le chemin de ta prime | de l'ouverture au virement, étape par étape, avec les délais |
| F7 | Tuto écran 1-2-3 | téléphone illustré, étapes numérotées, sans logo |
| F8 | Résultat d'abord | notification « Virement reçu +80 € » ou solde avant/après en plein écran dès la 1re image |
| F9 | Duel / comparatif | « Gold ou Fosfo ? », « BoursoBank ou Fortuneo ? » |
| F10 | Le connaisseur vs l'ignorant | 2 personnages qui dialoguent (peut réutiliser le style Duo 3D) |

Règles :
- Les 3 vidéos parrainage du jour ont **3 formats différents**, et au moins 1 sur 3 est un F8 (résultat d'abord).
- Un sujet ne reprend pas le format de sa vidéo précédente (regarde le journal de `QUALITE.md`).
- Le mot-clé « parrainage <banque> » est dans l'accroche quel que soit le format.
- Hacoo : la rotation des styles de l'agent veille (`veille/briefs/`) s'applique toujours ; les formats F1 à F10 peuvent servir de scénario à l'intérieur de ces styles.
