import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import alerte
from alerte import *
# Hacoo, 25/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style A « Alerte stickers »,
# accent rouge sapin (alertes) et vert pin (bons réflexes), flocons dans les gribouillis. Fiche « Vidéo 2 » du brief du 25/12, sujet R retours :
# « Cadeau pas à ta taille ? Lis ça avant » : ① les conditions de retour dans l'appli (sans chiffre), ② l'offrir à un proche (un retour en moins),
# ③ la prochaine fois : guide des tailles + avis avec photos, puis le code avant de payer (deux lettres O) -> Appliquer -> ligne -14 % (le seul ralenti).
# Sans témoignage, sans « compte bloqué », sans cadenas ; le retour n'est jamais présenté comme interdit ou risqué.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : Manon (cartesia, 2f8e82c4-…), speed 1.08, une synthèse par réplique, aucune réplique refaite ; réplique 7 du brief retirée (durée) ;
# silences internes plafonnés à 0,16 s, atempo 1.15, -19 LUFS, 0,2 s au début et 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo107'
TITLE = 'Alerte retours cadeau rouge sapin vert pin'
MINLEN = 1.6
GAP = 0.22
TAIL = 1.9
alerte.DOODLES = [('❄', 60, 330), ('?', 900, 300), ('★', 820, 640), ('❄', 70, 900), ('✓', 930, 1000), ('❄', 120, 1560), ('★', 860, 1620), ('?', 640, 1760), ('❄', 300, 470)]

PR = '#c0262d'   # rouge sapin
MT = '#1f7a4d'   # vert pin
CODE = '<u>HACOO846</u>'
LINES = [
 ("Code promo Hacou, huit cent quarante-six, sur l'appli Hacou. Ton cadeau n'est pas à ta taille ? Écoute ça avant un retour.",
  [(kara("<em>Code promo</em>"), "Code promo Hacou,"), (CODE, "huit cent quarante-six,"), (kara("sur l'appli."), "sur l'appli Hacou."),
   (kara("Ton cadeau"), None), (kara("n'est pas <em>à ta taille ?</em>"), None), (kara("Écoute ça"), None), (kara("avant <i>un retour.</i>"), None)]),
 ("Un : lis les conditions de retour, elles sont dans l'appli.",
  [(kara("<em>Un :</em> lis les"), None), (kara("<em>conditions de retour,</em>"), None), (kara("elles sont dans l'appli."), None)]),
 ("Deux : si ça ne te va pas, ça ira peut-être à un proche. Un retour en moins.",
  [(kara("<em>Deux :</em> si ça"), None), (kara("ne te va pas,"), None), (kara("ça ira peut-être"), None), (kara("<em>à un proche.</em>"), None), (kara("Un retour en moins."), None)]),
 ("Trois, pour la prochaine fois : le guide des tailles, et les avis avec photos.",
  [(kara("<em>Trois,</em> pour la"), None), (kara("prochaine fois :"), None), (kara("le <em>guide des tailles,</em>"), None), (kara("et les <em>avis avec photos.</em>"), None)]),
 ("Et avant de payer : code promo Hacou, huit cent quarante-six. Deux lettres O.",
  [(kara("Et <i>avant de payer :</i>"), None), (kara("<em>code promo</em>"), "code promo Hacou,"), (CODE, "huit cent quarante-six."), (kara("<em>Deux lettres O.</em>"), None)]),
 ("Appliquer, et la ligne moins quatorze pour cent s'affiche, selon les conditions de l'appli.",
  [(kara("<em>Appliquer,</em>"), None), (kara("et la ligne <em>-14&nbsp;%</em>"), "et la ligne moins quatorze pour cent"), (kara("s'affiche,"), None),
   (kara("selon les conditions"), None), (kara("de l'appli."), None)]),
 ("Liens des articles tendance en bio. Envoie-la à celui qui a reçu un pull trop petit.",
  [(kara("Liens des articles"), None), (kara("tendance <em>en bio.</em>"), None), (kara("<em>Envoie-la</em> à celui"), None), (kara("qui a reçu un pull"), None), (kara("<i>trop petit.</i>"), None)]),
]
SPLITS = [(0.2, 6.463), (6.763, 9.179), (9.479, 13.085), (13.385, 16.763), (17.063, 20.752), (21.052, 25.449), (25.749, 29.843)]

F = "font-family=\"Inter,Arial Black,sans-serif\" font-weight=\"900\""
# paquet cadeau ouvert (couvercle soulevé, ruban), sans marque
GIFT = f'''<path class="ol" d="M80 200 H320 V370 H80 Z" fill="{PR}"/>
<path class="ol" d="M178 200 H222 V370 H178 Z" fill="#ffd84a"/>
<g transform="rotate(-16 120 120)"><path class="ol" d="M60 120 H300 V180 H60 Z" fill="#e0454b"/><path class="ol" d="M158 120 H202 V180 H158 Z" fill="#ffd84a"/>
<path class="ol" d="M180 120 Q130 50 110 90 Q100 120 180 120 Q230 50 250 90 Q262 120 180 120 Z" fill="#ffd84a"/></g>
<path d="M100 230 L130 220" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".5"/>'''
# sweat beaucoup trop petit (manches courtes comiques), sans marque
SWEAT = f'''<path class="ol" d="M140 120 L175 100 Q200 125 225 100 L260 120 L290 150 L262 172 L255 165 L255 300 L145 300 L145 165 L138 172 L110 150 Z" fill="{MT}"/>
<path d="M175 100 Q200 140 225 100" fill="none" class="ol"/><path d="M150 285 H250" stroke="#0f4a2d" stroke-width="10" stroke-linecap="round"/>
<path d="M60 240 L110 210 M340 240 L290 210" stroke="{PR}" stroke-width="9" stroke-linecap="round"/>
<text x="200" y="370" text-anchor="middle" {F} font-size="54" fill="{PR}">?!</text>'''
# téléphone avec la page des conditions (lignes, aucun chiffre)
COND = f'''<rect class="ol" x="70" y="10" width="300" height="500" rx="44" fill="#141414"/><rect x="90" y="54" width="260" height="420" rx="22" fill="#fff"/>
<rect x="90" y="54" width="260" height="70" rx="22" fill="{MT}"/><rect x="90" y="100" width="260" height="24" fill="{MT}"/>
<text x="220" y="100" text-anchor="middle" {F} font-size="27" fill="#fff">Conditions</text>
''' + ''.join(f'<rect x="114" y="{150+k*44}" width="{212-(k%3)*40}" height="20" rx="10" fill="#e6e1d8"/>' for k in range(7)) + f'''
<path d="M290 400 L310 420 L340 380" fill="none" stroke="{MT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'''
# deux bonshommes qui se passent le paquet
def person(cx, shirt, skin, hair, mouth):
    return (f'<path class="ol" d="M{cx-80} 400 Q{cx-80} 250 {cx} 245 Q{cx+80} 250 {cx+80} 400 Z" fill="{shirt}"/>' + avatar(cx, 170, skin, hair, mouth))
SHARE = person(120, PR, '#f2c59a', '#3b2a20', 'flat') + person(480, MT, '#c98d5e', '#1d1410', 'smile') + f'''
<path class="ol" d="M255 290 H345 V360 H255 Z" fill="{PR}"/><path d="M290 290 H310 V360 H290 Z" fill="#ffd84a"/><path class="ol" d="M248 272 H352 V292 H248 Z" fill="#e0454b"/>
<path d="M210 120 Q300 60 390 120 M372 96 L392 122 L362 134" fill="none" stroke="#141414" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'''
REVIEW = f'''<rect class="ol" x="20" y="20" width="360" height="300" rx="26" fill="#fff"/>
<text x="200" y="88" text-anchor="middle" font-size="56" fill="#ffb400">★★★★★</text>
<rect x="50" y="120" width="130" height="120" rx="14" fill="#cfe9ff" stroke="#141414" stroke-width="5"/>
<path d="M60 230 L105 175 L135 205 L155 185 L175 230 Z" fill="{MT}"/><circle cx="150" cy="152" r="14" fill="#ffd84a"/>
<rect x="200" y="130" width="150" height="20" rx="10" fill="#e6e1d8"/><rect x="200" y="170" width="120" height="20" rx="10" fill="#e6e1d8"/><rect x="200" y="210" width="140" height="20" rx="10" fill="#e6e1d8"/>
<text x="200" y="295" text-anchor="middle" {F} font-size="30" fill="#141414">Avis + photos</text>'''
SIZES = f'''<rect class="ol" x="20" y="20" width="360" height="300" rx="26" fill="#fff"/>
<text x="200" y="78" text-anchor="middle" {F} font-size="30" fill="#141414">Guide des tailles</text>
''' + ''.join(f'''<rect x="{50+k*78}" y="110" width="66" height="66" rx="12" fill="{MT if k == 2 else '#fff'}" stroke="#141414" stroke-width="5"/>
<text x="{83+k*78}" y="156" text-anchor="middle" {F} font-size="30" fill="#141414">{s}</text>''' for k, s in enumerate(['S', 'M', 'L', 'XL'])) + '''
<path d="M50 230 H350" stroke="#141414" stroke-width="10"/>''' + ''.join(f'<path d="M{60+k*29} 230 V{250 if k%2 else 266}" stroke="#141414" stroke-width="5"/>' for k in range(11))
# téléphone : case code + Appliquer + ligne verte (aucun montant)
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


BODY = chrome() + '''
  <div class="scene" data-s="0">''' + tag('MON CONSEIL') + ban('Cadeau pas à ta taille ?', 290, 'yel', rot=-3, size=68) + ban('Lis ça avant ⚠', 420, 'red', size=66, rot=2) + \
    stk(130, 560, 360, 360, GIFT, vb='0 0 400 400') + stk(580, 560, 340, 360, SWEAT, vb='0 0 400 400') + \
    code(920, size=80) + '''</div>
  <div class="scene" data-s="1" data-in="right">''' + tag('RÉFLEXE ①') + ban('① Les conditions de retour', 300, 'yel', g='1.0', size=54, rot=-2) + \
    stk(330, 420, 400, 460, COND, g='1.0', vb='0 0 440 520') + ban("dans l'appli", 950, 'grn', g='1.2', size=56, rot=2) + '''</div>
  <div class="scene" data-s="2" data-in="pop">''' + tag('RÉFLEXE ②') + ban('② Pour un proche ?', 300, 'grn', g='2.0', size=64, rot=2) + \
    stk(190, 470, 700, 420, SHARE, g='2.2', vb='0 0 600 400') + \
    ban('un retour en moins', 920, 'yel', g='2.4', size=54, rot=-1) + '''</div>
  <div class="scene" data-s="3" data-in="right">''' + tag('RÉFLEXE ③') + ban('③ La prochaine fois', 290, 'grn', g='3.0', size=62, rot=-2) + \
    stk(110, 470, 400, 340, SIZES, g='3.2', vb='0 0 400 340') + stk(560, 470, 400, 340, REVIEW, g='3.3', vb='0 0 400 340') + \
    ban('avant de commander', 900, 'yel', g='3.3', size=50, rot=1) + '''</div>
  <div class="scene" data-s="4" data-in="pop">''' + tag('CODE PROMO') + ban('Avant de payer', 290, 'red', g='4.0', size=64, rot=-2) + \
    code(450, g='4.1', fx='stamp', inner='HAC<em>OO</em>846', size=100) + \
    ban('2 lettres O, pas des zéros', 760, 'yel', g='4.3', size=50, rot=1) + '''</div>
  <div class="scene" data-s="5" data-in="pop">''' + tag('CODE PROMO') + ban('Appliquer ✔', 280, 'grn', g='5.0', size=64, rot=-2) + \
    stk(340, 400, 400, 470, DONE, g='5.0', vb='0 0 440 520') + \
    '<div data-g="5.1" data-fx="stamp" data-slow="5.1">' + red_circle(420, 625, 260, 100, '5.1') + '</div>' + \
    '<div class="note" style="top:930px" data-g="5.3" data-fx="fade">-14 % sur la commande, selon les conditions de l\'appli</div></div>' + '''
  <div class="scene" data-s="6" data-in="pop">''' + tag('À GARDER') + \
    stk(440, 290, 200, 260, BOOKMARK, g='6.0', vb='0 0 260 320') + ban('Enregistre cette vidéo', 590, size=52, g='6.0', rot=-2) + ban('Envoie-la ↗', 700, 'red', g='6.2', rot=2, size=56) + \
    code(830, size=78) + '''
   <div class="ban" style="top:1420px" data-g="6.0" data-fx="up"><span class="pill" style="background:#fff;font-size:34px">-14 % · liens des articles tendance en bio</span></div>
   <div class="cond" style="top:1495px">Offre soumise aux conditions de l'appli</div></div>
'''
