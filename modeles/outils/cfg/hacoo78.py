import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import alerte
from alerte import *
# Hacoo, 05/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style A « Alerte stickers », accent turquoise.
# Sujet : « Ton code promo ne marche pas ? 3 erreurs » : ① la mauvaise case (barre de recherche) ; ② un espace en trop ; ③ la lettre O et le chiffre 0
# -> avant de payer, vérifier que la ligne « code promo -14 % » apparaît ; pas de ligne = ne pas valider, retaper le code -> fin « enregistre / envoie-la ».
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : Eve (xai), speed 1.08, une synthèse par réplique, aucune réplique refaite ; silences internes plafonnés à 0,14 s, atempo 1.2, -19 LUFS,
# 0,2 s au début et 0,28 s entre les répliques (SPLITS).
NAME = 'hacoo78'
TITLE = 'Alerte code qui ne marche pas turquoise'
MINLEN = 1.6
GAP = 0.22
TAIL = 1.6
alerte.DOODLES = [('%', 60, 330), ('?', 900, 300), ('★', 820, 640), ('%', 70, 900), ('✓', 930, 1000), ('?', 120, 1560), ('★', 860, 1620), ('%', 640, 1760), ('✓', 300, 470)]

CODE = '<u>HACOO846</u>'
LINES = [
 ("L'appli Hacou refuse ton code promo Hacou huit cent quarante-six ? Regarde ces trois erreurs.", [(kara("L'appli refuse"), "L'appli Hacou refuse"), (kara("ton <em>code promo</em>"), "ton code promo Hacou"), (CODE + ' <b>?</b>', "huit cent quarante-six ?"), (kara("Regarde ces <i>3 erreurs.</i>"), "Regarde ces trois erreurs.")]),
 ("Un : la mauvaise case. Le code se tape dans la case code promo, pas dans la barre de recherche.", [(kara("<em>Un :</em> la mauvaise case."), None), (kara("Le code se tape"), None), (kara("dans la case <em>code promo,</em>"), None), (kara("pas dans <i>la recherche.</i>"), "pas dans la barre de recherche.")]),
 ("Deux : un espace en trop. Copié avant ou après le code, il peut le faire refuser.", [(kara("<em>Deux :</em> un espace"), None), (kara("<i>en trop.</i>"), None), (kara("Copié avant ou après,"), "Copié avant ou après le code,"), (kara("il peut le faire <i>refuser.</i>"), None)]),
 ("Trois : la lettre O et le chiffre zéro. Dans le code, ce sont deux lettres O, puis huit, quatre, six.", [(kara("<em>Trois :</em> la lettre&nbsp;O"), None), (kara("et le chiffre <i>zéro.</i>"), None), (kara("Dans le code :"), None), (kara("<em>deux lettres O,</em>"), None), (kara("puis 8, 4, 6."), "puis huit, quatre, six.")]),
 ("Et avant de payer, vérifie qu'une ligne moins quatorze pour cent apparaît bien sur ta commande.", [(kara("Avant de payer,"), "Et avant de payer,"), (kara("vérifie la ligne"), "vérifie qu'une ligne"), (kara("<em>-14&nbsp;%</em>"), "moins quatorze pour cent"), (kara("sur ta commande."), "apparaît bien sur ta commande.")]),
 ("Pas de ligne ? Ne valide pas. Retape le code promo Hacou huit cent quarante-six, selon les conditions de l'appli.", [(kara("Pas de ligne ?"), None), (kara("<i>Ne valide pas.</i>"), None), (kara("Retape le <em>code promo</em>"), "Retape le code promo Hacou"), (CODE, "huit cent quarante-six,"), (kara("selon les conditions de l'appli."), None)]),
 ("Enregistre la vidéo. Les liens des articles tendance sont en bio.", [(kara("<em>Enregistre</em> la vidéo."), None), (kara("Les liens des articles"), None), (kara("tendance sont <em>en bio.</em>"), None)]),
]
SPLITS = [(0.2, 4.274), (4.554, 8.587), (8.867, 12.429), (12.709, 17.59), (17.87, 21.708), (21.988, 26.717), (26.997, 29.839)]

TQ = '#2ec4b6'
F = "font-family=\"Inter,Arial Black,sans-serif\" font-weight=\"900\""
# téléphone avec le champ code refusé (aucun nom d'appli : en-tête « Ma commande »)
PHONE_KO = f'''<rect class="ol" x="70" y="10" width="260" height="440" rx="40" fill="#141414"/><rect x="88" y="50" width="224" height="370" rx="20" fill="#fff"/>
<text x="200" y="92" text-anchor="middle" {F} font-size="24" fill="#141414">Ma commande</text>
<rect x="104" y="120" width="192" height="56" rx="12" fill="#f3ece0" stroke="#141414" stroke-width="4"/><rect x="104" y="190" width="192" height="56" rx="12" fill="#f3ece0" stroke="#141414" stroke-width="4"/>
<text x="112" y="282" {F} font-size="20" fill="#141414">CODE PROMO</text>
<rect x="104" y="292" width="192" height="56" rx="12" fill="#fff" stroke="#ee3b3b" stroke-width="6"/>
<text x="200" y="330" text-anchor="middle" {F} font-size="30" fill="#ee3b3b">✖</text>
<text x="200" y="384" text-anchor="middle" {F} font-size="20" fill="#ee3b3b">refusé ?</text>'''
SEARCH = f'''<rect class="ol" x="20" y="30" width="460" height="100" rx="50" fill="#fff"/>
<circle cx="88" cy="78" r="24" fill="none" stroke="#141414" stroke-width="9"/><path d="M106 96 L126 116" stroke="#141414" stroke-width="10" stroke-linecap="round"/>
<text x="150" y="94" {F} font-size="40" fill="#9a9184">Rechercher…</text>
<path d="M40 150 L460 10" stroke="#ee3b3b" stroke-width="16" stroke-linecap="round"/>'''
FIELD_OK = f'''<rect class="ol" x="20" y="20" width="460" height="170" rx="26" fill="#fff"/>
<rect x="20" y="20" width="460" height="56" rx="26" fill="{TQ}" stroke="#141414" stroke-width="8"/>
<text x="250" y="60" text-anchor="middle" {F} font-size="32" fill="#141414">CODE PROMO</text>
<rect x="50" y="98" width="330" height="70" rx="14" fill="#f3ece0" stroke="#141414" stroke-width="5"/>
<rect x="394" y="98" width="70" height="70" rx="14" fill="#2fa35a" stroke="#141414" stroke-width="5"/><text x="429" y="148" text-anchor="middle" {F} font-size="40" fill="#fff">✓</text>'''
BIGO = f'''<circle class="ol" cx="150" cy="150" r="130" fill="#fff"/><circle cx="150" cy="140" r="72" fill="none" stroke="#141414" stroke-width="34"/>
<text x="150" y="330" text-anchor="middle" {F} font-size="40" fill="#2fa35a">lettre ✓</text>'''
BIGZ = f'''<circle class="ol" cx="150" cy="150" r="130" fill="#fff"/><ellipse cx="150" cy="140" rx="44" ry="76" fill="none" stroke="#141414" stroke-width="30"/><path d="M118 196 L182 84" stroke="#141414" stroke-width="18" stroke-linecap="round"/>
<text x="150" y="330" text-anchor="middle" {F} font-size="40" fill="#ee3b3b">chiffre ✖</text>'''
ORDER = f'''<rect class="ol" x="70" y="10" width="300" height="500" rx="44" fill="#141414"/><rect x="90" y="54" width="260" height="420" rx="22" fill="#fff"/>
<text x="220" y="100" text-anchor="middle" {F} font-size="26" fill="#141414">Ma commande</text>
<rect x="110" y="126" width="220" height="62" rx="12" fill="#f3ece0" stroke="#141414" stroke-width="4"/><text x="124" y="166" {F} font-size="22" fill="#141414">Articles</text><text x="312" y="168" text-anchor="end" {F} font-size="26" fill="#2fa35a">✓</text>
<rect x="110" y="200" width="220" height="62" rx="12" fill="#f3ece0" stroke="#141414" stroke-width="4"/><text x="124" y="240" {F} font-size="22" fill="#141414">Livraison</text><text x="312" y="242" text-anchor="end" {F} font-size="26" fill="#2fa35a">✓</text>
<rect x="104" y="276" width="232" height="72" rx="14" fill="{TQ}" stroke="#141414" stroke-width="6"/><text x="118" y="322" {F} font-size="22" fill="#141414">Code promo -14 %</text>
<rect x="130" y="400" width="180" height="54" rx="27" fill="#141414"/><text x="220" y="436" text-anchor="middle" {F} font-size="24" fill="#fff">Payer</text>'''

CSS = '''
.dood span{color:#2ec4b6;opacity:.45}
#sub u{display:inline-block;padding:2px 22px 6px;margin:0 4px;border-radius:12px;background:#2ec4b6;color:#141414;border:5px solid #141414;text-decoration:none;font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:3px}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:#fff;border:7px solid #141414;border-radius:28px;box-shadow:10px 12px 0 #141414;padding:18px 40px 22px;white-space:nowrap}
.code .lab{font:900 36px Inter,'Arial Black',sans-serif;letter-spacing:3px}
.code .c{font:900 96px Inter,'Arial Black',sans-serif;letter-spacing:8px;color:#141414;line-height:1.1}
.code .c .sp{display:inline-block;width:42px;height:70px;margin:0 6px;vertical-align:middle;border-radius:10px;background:#ffd2d2;border:5px dashed #ee3b3b}
.code .c .ring{display:inline-block;border:7px solid #ee3b3b;border-radius:50%;padding:0 4px;margin:0 -4px}
.note{position:absolute;left:120px;width:840px;text-align:center;font:700 italic 34px Inter,sans-serif;color:#4a4238}
.cond{position:absolute;left:90px;width:900px;text-align:center;font:700 28px Inter,sans-serif;color:#4a4238}
'''


def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop', size=None):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    s = f' style="font-size:{size}px"' if size else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c"{s}>{inner}</div></div></div>'


BODY = chrome() + '''
  <div class="scene" data-s="0">''' + tag('CODE PROMO') + ban('⚠ STOP', 290, 'red', rot=-3, size=96) + ban('Ton code promo', 430, size=64, rot=1) + ban('ne marche pas ?', 545, 'yel', size=64, rot=-1) + \
    code(690, size=96) + ban('3 erreurs à éviter', 945, 'grn', size=50, rot=2) + '''</div>
  <div class="scene" data-s="1" data-in="pop">''' + tag('① LA CASE') + ban('✖ La barre de recherche', 300, 'red', g='1.0', size=54, rot=-2) + stk(290, 430, 500, 160, SEARCH, g='1.1', vb='0 0 500 160') + \
    ban('✔ La case « code promo »', 690, 'grn', g='1.2', size=50, rot=2) + stk(290, 820, 500, 210, FIELD_OK, g='1.2', vb='0 0 500 210') + '''</div>
  <div class="scene" data-s="2" data-in="right">''' + tag('② L\'ESPACE') + ban('✖ Un espace en trop', 300, 'red', g='2.0', size=56, rot=2) + \
    code(450, lab='✖ AVANT / APRÈS', inner='<span class="sp"></span>HACOO846<span class="sp"></span>', g='2.1', size=78) + \
    code(740, lab='✔ SANS ESPACE', inner='HACOO846', g='2.2', size=88) + '''</div>
  <div class="scene" data-s="3" data-in="pop">''' + tag('③ O ≠ 0') + ban('La lettre ou le chiffre ?', 300, 'yel', g='3.0', size=52, rot=-2) + \
    stk(170, 420, 300, 340, BIGO, g='3.0', vb='0 0 300 340') + stk(610, 420, 300, 340, BIGZ, g='3.1', vb='0 0 300 340') + \
    code(800, lab='2 LETTRES O, PUIS 8-4-6', inner='HAC<span class="ring">O</span><span class="ring">O</span>846', g='3.3', size=88) + '''</div>
  <div class="scene" data-s="4" data-in="right">''' + tag('AVANT DE PAYER') + ban('Vérifie cette ligne', 300, 'yel', size=60, rot=2) + \
    stk(330, 420, 420, 504, ORDER, g='4.1', vb='0 0 440 520') + red_circle(410, 690, 330, 120, '4.2') + \
    '<div class="note" style="top:1000px" data-g="4.3" data-fx="fade">-14 % sur la commande, selon les conditions de l\'appli</div></div>' + '''
  <div class="scene" data-s="5" data-in="pop">''' + tag('PAS DE LIGNE ?') + ban('✖ Ne valide pas', 300, 'red', g='5.0', size=64, rot=-2) + ban('✔ Retape le code', 430, 'grn', g='5.1', size=60, rot=2) + \
    code(600, g='5.2', fx='stamp') + '''
   <div class="note" style="top:900px" data-g="5.3" data-fx="fade">selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop">''' + tag('PARTAGE') + stk(430, 280, 220, 300, BOOKMARK, g='6.0', vb='0 0 260 320') + ban('Enregistre cette vidéo', 620, size=52, g='6.0', rot=-2) + ban('Envoie-la ↗', 735, 'red', g='6.1', rot=2, size=56) + \
    code(860, g='6.1', fx='up', size=80) + '''
   <div class="ban" style="top:1440px" data-g="6.2" data-fx="up"><span class="pill" style="background:#fff;font-size:34px">-14 % · liens des articles tendance en bio</span></div>
   <div class="cond" style="top:1530px">Offre soumise aux conditions de l'appli</div></div>
'''
