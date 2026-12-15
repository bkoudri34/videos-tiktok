import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import alerte
from alerte import *
# Hacoo, 15/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style A « Alerte stickers »,
# accent corail (alertes) et bleu ciel (bons réflexes). Fiche de réserve « Vidéo 3 » du brief du 14/12 (jamais fabriquée) :
# défi chrono « le code en 10 secondes » : ① avant de valider, ② la case code promo, ③ HACOO846 deux lettres O puis 8-4-6,
# ④ appliquer -> ligne -14 % (le seul ralenti), chrono arrêté à 0:03 -> « 7 secondes, enregistre et bats mon temps ».
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : Soleil (azure, fr-FR-Soleil:MAI-Voice-2.1), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences internes plafonnés à 0,16 s, atempo 1.1, -19 LUFS, 0,2 s au début et 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo92'
TITLE = 'Alerte défi chrono corail bleu ciel'
MINLEN = 1.6
GAP = 0.22
TAIL = 2.2
alerte.DOODLES = [('⏱', 60, 330), ('?', 900, 300), ('★', 820, 640), ('✓', 70, 900), ('⏱', 930, 1000), ('?', 120, 1560), ('★', 860, 1620), ('✓', 640, 1760), ('★', 300, 470)]

CO = '#ff6f59'   # corail
SK = '#5bc0eb'   # bleu ciel
CODE = '<u>HACOO846</u>'
LINES = [
 ("Défi : sur l'appli Hacou, mettre le code promo Hacou, huit cent quarante-six, en dix secondes. Top !", [(kara("<em>Défi :</em> sur l'appli,"), "Défi : sur l'appli Hacou,"), (kara("mettre le <em>code promo</em>"), "mettre le code promo Hacou,"), (CODE, "huit cent quarante-six,"), (kara("en <i>10 secondes.</i>"), "en dix secondes."), (kara("<em>Top !</em>"), None)]),
 ("Un : avant de valider ta commande.", [(kara("<em>Un :</em> avant de valider"), None), (kara("ta commande."), None)]),
 ("Deux : trouve la case code promo.", [(kara("<em>Deux :</em> trouve"), None), (kara("la case <i>code promo.</i>"), None)]),
 ("Trois : H, A, C, O, O, avec deux lettres O, puis huit, quatre, six.", [(kara("<em>Trois :</em>"), None), (CODE, "H, A, C, O, O,"), (kara("avec <em>deux lettres O,</em>"), None), (kara("puis <em>8, 4, 6.</em>"), "puis huit, quatre, six.")]),
 ("Quatre : appliquer. La ligne moins quatorze pour cent est là, selon les conditions de l'appli.", [(kara("<em>Quatre :</em> appliquer."), None), (kara("La ligne <em>-14&nbsp;%</em> est là,"), "La ligne moins quatorze pour cent est là,"), (kara("selon les conditions"), None), (kara("de l'appli."), None)]),
 ("Sept secondes ! Code promo Hacou, huit cent quarante-six. Enregistre, et bats mon temps.", [(kara("<em>7 secondes !</em>"), "Sept secondes !"), (kara("<em>code promo</em>"), "Code promo Hacou,"), (CODE, "huit cent quarante-six."), (kara("<em>Enregistre,</em>"), None), (kara("et bats mon temps."), None)]),
]
SPLITS = [(0.2, 6.113), (6.413, 7.481), (7.781, 9.392), (9.692, 16.473), (16.773, 21.07), (21.37, 29.166)]

# chrono du défi : 0:10 jusqu'au « Top ! » (début de la réplique 2), puis décompte jusqu'à la ligne -14 % où il s'arrête sur 0:03 (7 s)
JS = alerte.JS.replace("const r=Math.max(0,Math.ceil(END-t));", "const T0=S[1],T1=G[4][1][0];const lp=t>END-0.45;const r=(t<T0||lp)?10:(t<T1?Math.max(3,Math.ceil(10-7*(t-T0)/(T1-T0))):3);cd.classList.toggle('stop',t>=T1&&!lp);")

F = "font-family=\"Inter,Arial Black,sans-serif\" font-weight=\"900\""
WATCH = f'''<circle class="ol" cx="200" cy="225" r="150" fill="#fff"/><circle cx="200" cy="225" r="122" fill="none" stroke="{CO}" stroke-width="22"/>
<rect class="ol" x="170" y="40" width="60" height="40" rx="10" fill="{CO}"/><path class="ol" d="M310 95 L340 70" fill="none"/>
<path d="M200 225 L200 135" stroke="#141414" stroke-width="16" stroke-linecap="round"/><path d="M200 225 L262 262" stroke="#141414" stroke-width="12" stroke-linecap="round"/>
<circle cx="200" cy="225" r="16" fill="#141414"/><text x="200" y="335" text-anchor="middle" {F} font-size="54" fill="#141414">10 s</text>'''
PHONE = f'''<rect class="ol" x="70" y="10" width="300" height="500" rx="44" fill="#141414"/><rect x="90" y="54" width="260" height="420" rx="22" fill="#fff"/>
<text x="220" y="100" text-anchor="middle" {F} font-size="26" fill="#141414">Ma commande</text>
<rect x="110" y="126" width="220" height="40" rx="10" fill="#e6e1d8"/><rect x="110" y="178" width="220" height="40" rx="10" fill="#e6e1d8"/><rect x="110" y="230" width="160" height="40" rx="10" fill="#e6e1d8"/>
<rect x="104" y="296" width="232" height="66" rx="14" fill="#fff" stroke="#141414" stroke-width="5" stroke-dasharray="14 10"/><text x="220" y="338" text-anchor="middle" {F} font-size="22" fill="#8a8378">code promo</text>
<rect x="120" y="396" width="200" height="58" rx="29" fill="{CO}" stroke="#141414" stroke-width="5"/><text x="220" y="434" text-anchor="middle" {F} font-size="26" fill="#fff">Valider</text>'''
HAND = '''<path class="ol" d="M60 230 L60 90 Q60 62 86 62 Q112 62 112 90 L112 160 L150 152 Q176 150 182 176 L188 196 L214 192 Q236 192 240 214 L244 234 Q268 230 272 256 L272 320 Q272 380 210 390 L120 390 Q72 380 60 330 Z" fill="#f2c59a"/>'''
FIELD = f'''<rect class="ol" x="20" y="20" width="560" height="190" rx="26" fill="#fff"/>
<rect x="20" y="20" width="560" height="60" rx="26" fill="{SK}" stroke="#141414" stroke-width="8"/>
<text x="300" y="63" text-anchor="middle" {F} font-size="34" fill="#141414">CODE PROMO</text>
<rect x="50" y="104" width="360" height="80" rx="14" fill="#f3ece0" stroke="#141414" stroke-width="5"/><rect x="72" y="122" width="6" height="44" fill="#141414"/>
<rect x="426" y="104" width="128" height="80" rx="14" fill="#2fa35a" stroke="#141414" stroke-width="5"/><text x="490" y="155" text-anchor="middle" {F} font-size="26" fill="#fff">Appliquer</text>'''
DONE = f'''<rect class="ol" x="70" y="10" width="300" height="500" rx="44" fill="#141414"/><rect x="90" y="54" width="260" height="420" rx="22" fill="#fff"/>
<text x="220" y="100" text-anchor="middle" {F} font-size="26" fill="#141414">Ma commande</text>
<rect x="110" y="126" width="220" height="40" rx="10" fill="#e6e1d8"/><rect x="110" y="178" width="220" height="40" rx="10" fill="#e6e1d8"/>
<rect x="104" y="240" width="232" height="72" rx="14" fill="#2fa35a" stroke="#141414" stroke-width="6"/><text x="220" y="285" text-anchor="middle" {F} font-size="23" fill="#fff">✔ Code promo -14 %</text>
<rect x="120" y="396" width="200" height="58" rx="29" fill="#141414"/><text x="220" y="434" text-anchor="middle" {F} font-size="26" fill="#fff">Valider</text>'''

CSS = f'''
.dood span{{color:{CO};opacity:.35}}
.ban.red b{{background:{CO}}}
.ban.grn b{{background:{SK};color:#141414}}
#sub i{{background:{CO}}}
#sub u{{display:inline-block;padding:2px 22px 6px;margin:0 4px;border-radius:12px;background:{SK};color:#141414;border:5px solid #141414;text-decoration:none;font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:3px}}
#cd{{background:{CO};border:5px solid #141414;font-size:52px}}
#cd.stop{{background:#2fa35a}}
.code{{position:absolute;left:90px;width:900px;text-align:center;z-index:4}}
.code .bx{{display:inline-block;background:#fff;border:7px solid #141414;border-radius:28px;box-shadow:10px 12px 0 #141414;padding:14px 40px 18px;white-space:nowrap}}
.code .lab{{font:900 34px 'Arial Black',Inter,sans-serif;letter-spacing:3px}}
.code .c{{font:900 84px 'Arial Black',Inter,sans-serif;letter-spacing:6px;color:#141414;line-height:1.1}}
.code .c em{{font-style:normal;color:{CO}}}
.note{{position:absolute;left:120px;width:840px;text-align:center;font:700 italic 34px Inter,sans-serif;color:#4a4238}}
.cond{{position:absolute;left:90px;width:900px;text-align:center;font:700 28px Inter,sans-serif;color:#4a4238}}
'''


def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop', size=None):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    s = f' style="font-size:{size}px"' if size else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c"{s}>{inner}</div></div></div>'


BODY = chrome() + '''
  <div class="scene" data-s="0">''' + tag('DÉFI CHRONO') + ban('⏱ Défi :', 290, 'red', rot=-3, size=92) + ban('le code en 10 secondes', 430, 'yel', size=58, rot=1) + \
    stk(150, 560, 300, 300, WATCH, vb='0 0 400 400') + stk(560, 540, 300, 330, PHONE, vb='0 0 440 520') + \
    code(910, size=80) + '''</div>
  <div class="scene" data-s="1" data-in="right">''' + tag('ÉTAPE ①') + ban('① Avant de valider', 300, 'red', g='1.0', size=64, rot=-2) + \
    stk(340, 430, 400, 480, PHONE, g='1.0', vb='0 0 440 520') + stk(600, 760, 200, 260, HAND, g='1.1', fx='up', vb='0 0 300 400') + \
    red_circle(420, 820, 260, 110, '1.1') + '''</div>
  <div class="scene" data-s="2" data-in="pop">''' + tag('ÉTAPE ②') + ban('② La case code promo', 300, 'yel', g='2.0', size=58, rot=2) + \
    stk(240, 470, 600, 230, FIELD, g='2.0', vb='0 0 600 230') + red_circle(270, 560, 420, 140, '2.1') + \
    '<div class="note" style="top:780px" data-g="2.1" data-fx="fade">Pas dans la barre de recherche</div></div>' + '''
  <div class="scene" data-s="3" data-in="right">''' + tag('ÉTAPE ③') + ban('③ Deux lettres O', 300, 'red', g='3.0', size=64, rot=-2) + \
    code(440, g='3.1', fx='stamp', inner='HAC<em>OO</em>846', size=100) + ban('O rond, pas un zéro', 740, 'yel', g='3.2', size=50, rot=1) + \
    ban('puis 8 · 4 · 6', 870, 'grn', g='3.3', size=58, rot=-1) + '''</div>
  <div class="scene" data-s="4" data-in="pop">''' + tag('ÉTAPE ④') + ban('④ Appliquer', 300, 'grn', g='4.0', size=68, rot=2) + \
    stk(330, 420, 420, 504, DONE, g='4.0', vb='0 0 440 520') + \
    '<div data-g="4.1" data-fx="stamp" data-slow="4.1">' + red_circle(390, 630, 360, 130, '4.1') + '</div>' + \
    '<div class="note" style="top:960px" data-g="4.2" data-fx="fade">-14 % sur la commande, selon les conditions de l\'appli</div></div>' + '''
  <div class="scene" data-s="5" data-in="pop">''' + tag('RÉSULTAT') + ban('✔ Réussi : 7 secondes', 290, 'grn', size=58, rot=-2) + \
    stk(440, 410, 200, 260, BOOKMARK, g='5.3', vb='0 0 260 320') + ban('Enregistre', 700, size=52, g='5.3', rot=-2) + ban('et bats mon temps ↗', 810, 'red', g='5.4', rot=2, size=52) + \
    code(930, g='5.1', fx='up', size=78) + '''
   <div class="ban" style="top:1440px" data-g="5.4" data-fx="up"><span class="pill" style="background:#fff;font-size:34px">-14 % · liens des articles tendance en bio</span></div>
   <div class="cond" style="top:1525px">Offre soumise aux conditions de l'appli</div></div>
'''
