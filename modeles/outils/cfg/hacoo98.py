import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import alerte
from alerte import *
# Hacoo, 19/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style A « Alerte stickers »,
# accent prune (alertes) et menthe (bons réflexes). Fiche de réserve « Vidéo 3 » du brief du 18/12, sujet R retours :
# « Un retour ? Vérifie d'abord ces 3 cases » : ① les conditions de retour dans l'appli (sans chiffre), ② l'article dans son état
# d'origine avec son étiquette, ③ la bonne raison sans inventer, bon réflexe : lire avant d'acheter (avis avec photos, guide des tailles),
# puis le code pour la prochaine commande -> ligne -14 % (le seul ralenti). Sans témoignage, sans « compte bloqué », sans cadenas.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : Eve (xai, « eve »), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences internes plafonnés à 0,16 s, atempo 1.12, -19 LUFS, 0,2 s au début et 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo98'
TITLE = 'Alerte retours prune menthe'
MINLEN = 1.6
GAP = 0.22
TAIL = 2.0
alerte.DOODLES = [('✓', 60, 330), ('?', 900, 300), ('★', 820, 640), ('↺', 70, 900), ('✓', 930, 1000), ('?', 120, 1560), ('★', 860, 1620), ('↺', 640, 1760), ('✓', 300, 470)]

PR = '#8e3b6e'   # prune
MT = '#5fd3a5'   # menthe
CODE = '<u>HACOO846</u>'
LINES = [
 ("Sur l'appli Hacou, code promo Hacou, huit cent quarante-six. Mais avant un retour, vérifie d'abord ces trois cases.",
  [(kara("Sur l'appli,"), "Sur l'appli Hacou,"), (kara("<em>code promo</em>"), "code promo Hacou,"), (CODE, "huit cent quarante-six."),
   (kara("Mais avant <i>un retour,</i>"), None), (kara("vérifie d'abord"), None), (kara("ces <em>3 cases.</em>"), "ces trois cases.")]),
 ("Un : lis les conditions de retour, directement dans l'appli.",
  [(kara("<em>Un :</em> lis les conditions"), None), (kara("de retour,"), None), (kara("directement <em>dans l'appli.</em>"), None)]),
 ("Deux : garde l'article dans son état d'origine, avec son étiquette.",
  [(kara("<em>Deux :</em> garde l'article"), None), (kara("dans son <em>état d'origine,</em>"), None), (kara("avec son étiquette."), None)]),
 ("Trois : choisis la bonne raison, sans inventer.",
  [(kara("<em>Trois :</em> choisis"), None), (kara("la <em>bonne raison,</em>"), None), (kara("<i>sans inventer.</i>"), None)]),
 ("Le bon réflexe, c'est de lire tout ça avant d'acheter : les avis avec photos, et le guide des tailles.",
  [(kara("Le <em>bon réflexe,</em>"), None), (kara("c'est de lire tout ça"), None), (kara("<em>avant d'acheter :</em>"), None),
   (kara("les avis avec photos,"), None), (kara("et le <em>guide des tailles.</em>"), None)]),
 ("Et pour ta prochaine commande : code promo Hacou, huit cent quarante-six. Moins quatorze pour cent, selon les conditions de l'appli.",
  [(kara("Et pour ta <em>prochaine commande :</em>"), None), (kara("<em>code promo</em>"), "code promo Hacou,"), (CODE, "huit cent quarante-six."),
   (kara("<em>-14&nbsp;%,</em>"), "Moins quatorze pour cent,"), (kara("selon les conditions"), None), (kara("de l'appli."), None)]),
 ("Liens des articles tendance en bio. Enregistre la vidéo avant ton prochain retour.",
  [(kara("Liens des articles"), None), (kara("tendance <em>en bio.</em>"), None), (kara("<em>Enregistre</em> la vidéo"), None), (kara("avant ton prochain retour."), None)]),
]
SPLITS = [(0.2, 5.49), (5.79, 8.559), (8.858, 11.936), (12.236, 14.271), (14.571, 19.145), (19.445, 25.331), (25.631, 29.526)]

F = "font-family=\"Inter,Arial Black,sans-serif\" font-weight=\"900\""
# liste des conditions (lignes vides cochées, aucun chiffre)
CHECK = f'''<rect class="ol" x="40" y="20" width="320" height="380" rx="26" fill="#fff"/>
<rect x="40" y="20" width="320" height="70" rx="26" fill="{MT}" stroke="#141414" stroke-width="8"/>
<text x="200" y="68" text-anchor="middle" {F} font-size="30" fill="#141414">Conditions</text>
''' + ''.join(f'''<rect x="72" y="{120+k*90}" width="46" height="46" rx="10" fill="#fff" stroke="#141414" stroke-width="6"/>
<path d="M80 {143+k*90} L94 {157+k*90} L114 {127+k*90}" fill="none" stroke="{PR}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="140" y="{132+k*90}" width="{180-k*30}" height="22" rx="11" fill="#e6e1d8"/>''' for k in range(3))
# étiquette cartonnée (sans prix)
LABEL = f'''<path class="ol" d="M80 60 L260 60 L330 130 L330 330 L80 330 Z" fill="#fff6d6"/>
<circle cx="290" cy="120" r="18" fill="#f3ece0" stroke="#141414" stroke-width="7"/>
<path d="M308 112 Q360 70 380 20" fill="none" stroke="#141414" stroke-width="7" stroke-linecap="round"/>
<rect x="115" y="190" width="170" height="20" rx="10" fill="#e6e1d8"/><rect x="115" y="232" width="130" height="20" rx="10" fill="#e6e1d8"/>
<path d="M120 285 L150 312 L205 262" fill="none" stroke="#2fa35a" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'''
# choix de la raison (boutons radio, lignes vides)
REASON = f'''<rect class="ol" x="20" y="20" width="560" height="330" rx="26" fill="#fff"/>
<text x="300" y="80" text-anchor="middle" {F} font-size="34" fill="#141414">Raison du retour</text>
''' + ''.join(f'''<circle cx="80" cy="{140+k*70}" r="22" fill="#fff" stroke="#141414" stroke-width="6"/>
{'<circle cx="80" cy="%d" r="11" fill="%s"/>' % (140+k*70, PR) if k == 1 else ''}
<rect x="120" y="{128+k*70}" width="{360-k*40}" height="24" rx="12" fill="{'#d8c2d0' if k == 1 else '#e6e1d8'}"/>''' for k in range(3))
# avis avec photo + guide des tailles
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
DONE = f'''<rect class="ol" x="70" y="10" width="300" height="500" rx="44" fill="#141414"/><rect x="90" y="54" width="260" height="420" rx="22" fill="#fff"/>
<text x="220" y="100" text-anchor="middle" {F} font-size="26" fill="#141414">Ma commande</text>
<rect x="110" y="126" width="220" height="40" rx="10" fill="#e6e1d8"/><rect x="110" y="178" width="220" height="40" rx="10" fill="#e6e1d8"/>
<rect x="104" y="240" width="232" height="72" rx="14" fill="#2fa35a" stroke="#141414" stroke-width="6"/><text x="220" y="285" text-anchor="middle" {F} font-size="23" fill="#fff">✔ Code promo -14 %</text>
<rect x="120" y="396" width="200" height="58" rx="29" fill="#141414"/><text x="220" y="434" text-anchor="middle" {F} font-size="26" fill="#fff">Valider</text>'''

CSS = f'''
.dood span{{color:{PR};opacity:.3}}
.ban.red b{{background:{PR}}}
.ban.grn b{{background:{MT};color:#141414}}
#sub i{{background:{PR}}}
#sub u{{display:inline-block;padding:2px 22px 6px;margin:0 4px;border-radius:12px;background:{MT};color:#141414;border:5px solid #141414;text-decoration:none;font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:3px}}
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
  <div class="scene" data-s="0">''' + tag('RETOURS') + ban('⚠ Un retour ?', 290, 'red', rot=-3, size=92) + ban("Vérifie d'abord ces 3 cases", 430, 'yel', size=54, rot=1) + \
    stk(150, 560, 300, 300, BOX, vb='0 0 400 400') + stk(560, 540, 300, 320, CHECK, vb='0 0 400 420') + \
    code(910, size=80) + '''</div>
  <div class="scene" data-s="1" data-in="right">''' + tag('CASE ①') + ban('① Les conditions de retour', 300, 'yel', g='1.0', size=54, rot=-2) + \
    stk(330, 430, 420, 440, CHECK, g='1.0', vb='0 0 400 420') + ban("dans l'appli", 900, 'grn', g='1.2', size=56, rot=2) + '''</div>
  <div class="scene" data-s="2" data-in="pop">''' + tag('CASE ②') + ban("② État d'origine", 300, 'red', g='2.0', size=64, rot=2) + \
    stk(130, 470, 360, 360, tee(MT), g='2.0', vb='0 0 400 400') + stk(520, 470, 380, 360, LABEL, g='2.2', fx='up', vb='0 0 400 360') + \
    ban('avec son étiquette', 880, 'grn', g='2.2', size=54, rot=-1) + '''</div>
  <div class="scene" data-s="3" data-in="right">''' + tag('CASE ③') + ban('③ La bonne raison', 300, 'yel', g='3.0', size=62, rot=-2) + \
    stk(240, 450, 600, 370, REASON, g='3.0', vb='0 0 600 370') + red_circle(250, 590, 580, 100, '3.1') + \
    ban('sans inventer', 880, 'red', g='3.2', size=58, rot=1) + '''</div>
  <div class="scene" data-s="4" data-in="pop">''' + tag('BON RÉFLEXE') + ban('✔ Bon réflexe :', 290, 'grn', g='4.0', size=64, rot=-2) + \
    ban("lire avant d'acheter", 420, 'yel', g='4.1', size=56, rot=1) + \
    stk(110, 560, 400, 340, REVIEW, g='4.3', vb='0 0 400 340') + stk(540, 560, 400, 340, SIZES, g='4.4', vb='0 0 400 340') + '''</div>
  <div class="scene" data-s="5" data-in="pop">''' + tag('CODE PROMO') + ban('Ta prochaine commande', 290, 'yel', g='5.0', size=56, rot=-2) + \
    code(410, g='5.1', fx='stamp', inner='HAC<em>OO</em>846', size=96) + \
    stk(380, 640, 320, 400, DONE, g='5.3', vb='0 0 440 520') + \
    '<div data-g="5.3" data-fx="stamp" data-slow="5.3">' + red_circle(440, 800, 220, 90, '5.3') + '</div>' + \
    '<div class="note" style="top:1060px" data-g="5.4" data-fx="fade">-14 % sur la commande, selon les conditions de l\'appli</div></div>' + '''
  <div class="scene" data-s="6" data-in="pop">''' + tag('À GARDER') + \
    stk(440, 300, 200, 260, BOOKMARK, g='6.2', vb='0 0 260 320') + ban('Enregistre cette vidéo', 600, size=52, g='6.2', rot=-2) + ban('avant ton prochain retour ↗', 710, 'red', g='6.3', rot=2, size=48) + \
    code(840, size=78) + '''
   <div class="ban" style="top:1440px" data-g="6.0" data-fx="up"><span class="pill" style="background:#fff;font-size:34px">-14 % · liens des articles tendance en bio</span></div>
   <div class="cond" style="top:1525px">Offre soumise aux conditions de l'appli</div></div>
'''
