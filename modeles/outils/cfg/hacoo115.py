import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import alerte
from alerte import *
# Hacoo, 31/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style A « Alerte stickers »,
# accent orange vif (alertes) et bleu pétrole (bons réflexes). Fiche de réserve « Vidéo 3 » du brief du 30/12, sujet R retours :
# « Personne ne lit ça… puis demande un retour » : ① la matière (description), ② les mesures du guide des tailles, ③ les avis avec photos
# (un retour en moins), puis le code avant de payer (deux lettres O) -> Appliquer -> ligne -14 % (le seul ralenti).
# Sans témoignage, sans « compte bloqué », sans cadenas ; le retour n'est jamais présenté comme interdit, risqué ou sanctionné.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : Marc (azure, fr-FR-Marc:MAI-Voice-2.1), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences de bord coupés, silences internes plafonnés à 0,16 s, atempo 1.13, -19 LUFS, 0,2 s au début et 0,28 s entre les répliques (SPLITS).
NAME = 'hacoo115'
TITLE = 'Alerte retours description orange vif bleu petrole'
MINLEN = 1.6
GAP = 0.22
TAIL = 2.0
alerte.DOODLES = [('?', 60, 330), ('✎', 900, 300), ('★', 820, 640), ('?', 70, 900), ('✓', 930, 1000), ('✎', 120, 1560), ('★', 860, 1620), ('?', 640, 1760), ('✓', 300, 470)]

PR = '#ff5a1f'   # orange vif
MT = '#0d5c6e'   # bleu pétrole
CODE = '<u>HACOO846</u>'
LINES = [
 ("Code promo Hacou, huit cent quarante-six, sur l'appli Hacou. Presque personne ne lit ça avant de commander… puis demande un retour.",
  [(kara("<em>Code promo</em>"), "Code promo Hacou,"), (CODE, "huit cent quarante-six,"), (kara("sur l'appli."), "sur l'appli Hacou."),
   (kara("Presque <em>personne</em>"), None), (kara("ne lit ça"), None), (kara("avant de commander…"), None), (kara("puis demande"), None), (kara("<i>un retour.</i>"), None)]),
 ("Un : la matière, écrite dans la description.",
  [(kara("<em>Un :</em> la matière,"), None), (kara("écrite dans"), None), (kara("<em>la description.</em>"), None)]),
 ("Deux : les mesures du guide des tailles, pas juste S, M ou L.",
  [(kara("<em>Deux :</em> les mesures"), None), (kara("du <em>guide des tailles,</em>"), None), (kara("pas juste"), None), (kara("<i>S, M ou L.</i>"), None)]),
 ("Trois : les avis avec photos. Trente secondes de lecture, et c'est un retour en moins.",
  [(kara("<em>Trois :</em> les avis"), None), (kara("<em>avec photos.</em>"), None), (kara("Trente secondes"), None), (kara("de lecture,"), None), (kara("et c'est <em>un retour en moins.</em>"), None)]),
 ("Et avant de payer : code promo Hacou, huit cent quarante-six. Deux lettres O.",
  [(kara("Et <i>avant de payer :</i>"), None), (kara("<em>code promo</em>"), "code promo Hacou,"), (CODE, "huit cent quarante-six."), (kara("<em>Deux lettres O.</em>"), None)]),
 ("Appliquer, et la ligne moins quatorze pour cent s'affiche, selon les conditions de l'appli.",
  [(kara("<em>Appliquer,</em>"), None), (kara("et la ligne <em>-14&nbsp;%</em>"), "et la ligne moins quatorze pour cent"), (kara("s'affiche,"), None),
   (kara("selon les conditions"), None), (kara("de l'appli."), None)]),
 ("Liens des articles tendance en bio. Enregistre-la avant tes commandes de janvier.",
  [(kara("Liens des articles"), None), (kara("tendance <em>en bio.</em>"), None), (kara("<em>Enregistre-la</em> avant"), None), (kara("tes commandes"), None), (kara("<i>de janvier.</i>"), None)]),
]
SPLITS = [(0.2, 6.271), (6.551, 8.782), (9.062, 12.699), (12.979, 17.18), (17.46, 21.697), (21.977, 25.685), (25.965, 29.48)]

F = "font-family=\"Inter,Arial Black,sans-serif\" font-weight=\"900\""
# page d'article dessinée : image grise, zone « Description » floutée, loupe (aucun prix, aucune marque)
PAGE = f'''<rect class="ol" x="70" y="10" width="300" height="500" rx="44" fill="#141414"/><rect x="90" y="54" width="260" height="420" rx="22" fill="#fff"/>
<rect x="110" y="74" width="220" height="150" rx="14" fill="#dfe7ea"/><path d="M150 200 L200 130 L240 175 L265 150 L300 200 Z" fill="{MT}" opacity=".55"/>
<text x="220" y="262" text-anchor="middle" {F} font-size="25" fill="#141414">Description</text>
''' + ''.join(f'<rect x="112" y="{282+k*34}" width="{216-(k%3)*36}" height="16" rx="8" fill="#e6e1d8"/>' for k in range(5)) + f'''
<circle class="ol" cx="300" cy="380" r="62" fill="#ffffff" fill-opacity=".35" stroke-width="12"/><path d="M344 424 L398 478" stroke="#141414" stroke-width="22" stroke-linecap="round"/>'''
# étiquette de vêtement (symboles d'entretien, lignes sans texte lisible)
LABEL = f'''<path class="ol" d="M60 40 H300 V330 Q180 370 60 330 Z" fill="#fff"/>
<circle cx="180" cy="80" r="14" fill="#fff" stroke="#141414" stroke-width="6"/>
<path class="ol" d="M88 130 H272 V200 H88 Z" fill="{MT}"/>''' + ''.join(f'<rect x="104" y="{148+k*24}" width="{150-k*30}" height="12" rx="6" fill="#fff"/>' for k in range(2)) + f'''
<path d="M100 250 L130 230 L160 250 Z M190 228 H240 V258 H190 Z" fill="none" stroke="#141414" stroke-width="6" stroke-linejoin="round"/>
<circle cx="270" cy="243" r="16" fill="none" stroke="#141414" stroke-width="6"/>
<rect x="96" y="285" width="170" height="14" rx="7" fill="#e6e1d8"/>'''
# mètre ruban + tableau de mesures sans chiffres
TAPE = f'''<rect class="ol" x="20" y="20" width="360" height="300" rx="26" fill="#fff"/>
<text x="200" y="72" text-anchor="middle" {F} font-size="28" fill="#141414">Guide des tailles</text>
''' + ''.join(f'<rect x="{50+c*104}" y="{96+r*40}" width="92" height="28" rx="8" fill="{MT if (r==1 and c==1) else "#e6e1d8"}"/>' for r in range(3) for c in range(3)) + f'''
<path class="ol" d="M40 232 H360 V282 H40 Z" fill="#ffd84a"/>''' + ''.join(f'<path d="M{56+k*28} 232 V{252 if k%2 else 262}" stroke="#141414" stroke-width="5"/>' for k in range(11))
REVIEW = f'''<rect class="ol" x="20" y="20" width="360" height="300" rx="26" fill="#fff"/>
<text x="200" y="88" text-anchor="middle" font-size="56" fill="#ffb400">★★★★★</text>
<rect x="50" y="120" width="130" height="120" rx="14" fill="#cfe9ff" stroke="#141414" stroke-width="5"/>
<path d="M60 230 L105 175 L135 205 L155 185 L175 230 Z" fill="{MT}"/><circle cx="150" cy="152" r="14" fill="#ffd84a"/>
<rect x="200" y="130" width="150" height="20" rx="10" fill="#e6e1d8"/><rect x="200" y="170" width="120" height="20" rx="10" fill="#e6e1d8"/><rect x="200" y="210" width="140" height="20" rx="10" fill="#e6e1d8"/>
<text x="200" y="295" text-anchor="middle" {F} font-size="30" fill="#141414">Avis + photos</text>'''
CAM = f'''<path class="ol" d="M40 90 H120 L140 60 H220 L240 90 H320 Q340 90 340 110 V260 Q340 280 320 280 H40 Q20 280 20 260 V110 Q20 90 40 90 Z" fill="{PR}"/>
<circle class="ol" cx="180" cy="180" r="66" fill="#fff"/><circle cx="180" cy="180" r="36" fill="{MT}"/><circle cx="166" cy="166" r="10" fill="#fff"/>'''
DONE = f'''<rect class="ol" x="70" y="10" width="300" height="500" rx="44" fill="#141414"/><rect x="90" y="54" width="260" height="420" rx="22" fill="#fff"/>
<text x="220" y="100" text-anchor="middle" {F} font-size="26" fill="#141414">Ma commande</text>
<rect x="106" y="124" width="228" height="58" rx="10" fill="#fff" stroke="#141414" stroke-width="5"/><text x="220" y="164" text-anchor="middle" font-family="Arial Black,Inter,sans-serif" font-weight="900" font-size="30" letter-spacing="2" fill="#141414">HACOO846</text>
<rect x="140" y="196" width="160" height="46" rx="23" fill="{PR}" stroke="#141414" stroke-width="5"/><text x="220" y="228" text-anchor="middle" {F} font-size="23" fill="#fff">Appliquer</text>
<rect x="104" y="262" width="232" height="72" rx="14" fill="#2fa35a" stroke="#141414" stroke-width="6"/><text x="220" y="307" text-anchor="middle" {F} font-size="23" fill="#fff">✔ Code promo -14 %</text>
<rect x="120" y="396" width="200" height="58" rx="29" fill="#141414"/><text x="220" y="434" text-anchor="middle" {F} font-size="26" fill="#fff">Payer</text>'''

CSS = f'''
.dood span{{color:{MT};opacity:.22}}
.ban.red b{{background:{PR}}}
.ban.grn b{{background:{MT}}}
#sub i{{background:{PR}}}
#sub u{{display:inline-block;padding:2px 22px 6px;margin:0 4px;border-radius:12px;background:#fff;color:#141414;border:5px solid #141414;text-decoration:none;font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:3px}}
#cd{{background:{PR};border:5px solid #141414;font-size:52px}}
.code{{position:absolute;left:90px;width:900px;text-align:center;z-index:4}}
.code .bx{{display:inline-block;background:#fff;border:7px solid #141414;border-radius:28px;box-shadow:10px 12px 0 #141414;padding:14px 40px 18px;white-space:nowrap}}
.code .lab{{font:900 34px 'Arial Black',Inter,sans-serif;letter-spacing:3px}}
.code .c{{font:900 84px 'Arial Black',Inter,sans-serif;letter-spacing:6px;color:#141414;line-height:1.1}}
.code .c em{{font-style:normal;color:{PR}}}
.note{{position:absolute;left:120px;width:840px;text-align:center;font:700 italic 34px Inter,sans-serif;color:#4a4238}}
.cond{{position:absolute;left:90px;width:900px;text-align:center;font:700 28px Inter,sans-serif;color:#4a4238}}
'''


def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop', size=None):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    s = f' style="font-size:{size}px"' if size else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c"{s}>{inner}</div></div></div>'




def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop', size=None):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    s = f' style="font-size:{size}px"' if size else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c"{s}>{inner}</div></div></div>'


BODY = chrome() + '''
  <div class="scene" data-s="0">''' + tag('MON CONSEIL') + ban('Personne ne lit ça…', 290, 'yel', rot=-3, size=68) + ban('…puis demande un retour ⚠', 420, 'red', size=56, rot=2) + \
    stk(330, 540, 380, 440, PAGE, vb='0 0 440 520') + \
    code(1010, size=80) + '''</div>
  <div class="scene" data-s="1" data-in="right">''' + tag('À LIRE ①') + ban('① La matière', 300, 'yel', g='1.0', size=64, rot=-2) + \
    stk(360, 430, 360, 400, LABEL, g='1.0', vb='0 0 360 380') + ban('dans la description', 900, 'grn', g='1.2', size=56, rot=2) + '''</div>
  <div class="scene" data-s="2" data-in="pop">''' + tag('À LIRE ②') + ban('② Les mesures du guide', 300, 'grn', g='2.0', size=58, rot=2) + \
    stk(290, 440, 500, 420, TAPE, g='2.1', vb='0 0 400 340') + \
    ban('pas juste S, M ou L', 920, 'yel', g='2.3', size=54, rot=-1) + '''</div>
  <div class="scene" data-s="3" data-in="right">''' + tag('À LIRE ③') + ban('③ Les avis avec photos', 290, 'grn', g='3.0', size=58, rot=-2) + \
    stk(110, 470, 420, 356, REVIEW, g='3.0', vb='0 0 400 340') + stk(590, 500, 380, 300, CAM, g='3.1', vb='0 0 360 300') + \
    ban('= un retour en moins', 900, 'yel', g='3.3', size=54, rot=1) + '''</div>
  <div class="scene" data-s="4" data-in="pop">''' + tag('CODE PROMO') + ban('Avant de payer', 290, 'red', g='4.0', size=64, rot=-2) + \
    code(450, g='4.1', fx='stamp', inner='HAC<em>OO</em>846', size=100) + \
    ban('2 lettres O, pas des zéros', 760, 'yel', g='4.3', size=50, rot=1) + '''</div>
  <div class="scene" data-s="5" data-in="pop">''' + tag('CODE PROMO') + ban('Appliquer ✔', 280, 'grn', g='5.0', size=64, rot=-2) + \
    stk(340, 400, 400, 470, DONE, g='5.0', vb='0 0 440 520') + \
    '<div data-g="5.1" data-fx="stamp" data-slow="5.1">' + red_circle(420, 625, 260, 100, '5.1') + '</div>' + \
    '<div class="note" style="top:930px" data-g="5.3" data-fx="fade">-14 % sur la commande, selon les conditions de l\'appli</div></div>' + '''
  <div class="scene" data-s="6" data-in="pop">''' + tag('À GARDER') + \
    stk(440, 290, 200, 260, BOOKMARK, g='6.0', vb='0 0 260 320') + ban('Enregistre cette vidéo', 590, size=52, g='6.0', rot=-2) + ban('Avant tes commandes de janvier', 700, 'red', g='6.2', rot=2, size=46) + \
    code(830, size=78) + '''
   <div class="ban" style="top:1420px" data-g="6.0" data-fx="up"><span class="pill" style="background:#fff;font-size:34px">-14 % · liens des articles tendance en bio</span></div>
   <div class="cond" style="top:1495px">Offre soumise aux conditions de l'appli</div></div>
'''
