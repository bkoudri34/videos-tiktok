import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import alerte
from alerte import *
# Hacoo, 09/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style A « Alerte stickers »,
# accent framboise (alertes) et vert sauge (bons réflexes). Sujet R (retours), angle neutre « Pas ta taille ? Voilà mon réflexe » :
# ① je ne le jette pas : seconde main ou je l'offre ; ② la prochaine fois, les avis avec photos ; ③ avant de valider, le code dans la case code promo
# -> vérifier la ligne -14 % -> fin « enregistre / envoie-la ».
# Journal conformité du 07/12 : AUCUN « des utilisateurs racontent », « compte bloqué » ni affirmation sur l'appli : conseils neutres seulement.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : Marc (azure, fr-FR-Marc:MAI-Voice-2.1), speed 1.08, une synthèse par réplique, aucune réplique refaite ; silences internes plafonnés
# à 0,16 s, atempo 1.15, -19 LUFS, 0,2 s au début et 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo84'
TITLE = 'Alerte pas ta taille framboise sauge'
MINLEN = 1.6
GAP = 0.22
TAIL = 2.3
alerte.DOODLES = [('♥', 60, 330), ('?', 900, 300), ('★', 820, 640), ('♻', 70, 900), ('✓', 930, 1000), ('?', 120, 1560), ('★', 860, 1620), ('♥', 640, 1760), ('✓', 300, 470)]

FR = '#d6336c'   # framboise
SG = '#78a982'   # vert sauge
CODE = '<u>HACOO846</u>'
LINES = [
 ("Sur l'appli Hacou, code promo Hacou, huit cent quarante-six. Et si c'est pas ta taille ?", [(kara("Sur l'appli,"), "Sur l'appli Hacou,"), (kara("<em>code promo</em>"), "code promo Hacou,"), (CODE, "huit cent quarante-six."), (kara("Et si c'est <i>pas ta taille ?</i>"), None)]),
 ("Premier réflexe : tu ne le jettes pas. Tu le revends en seconde main, ou tu l'offres à quelqu'un à qui il va.", [(kara("<em>Un :</em> tu ne le jettes pas."), "Premier réflexe : tu ne le jettes pas."), (kara("Tu le revends"), None), (kara("en <em>seconde main,</em>"), None), (kara("ou tu l'offres"), None), (kara("à qui il va."), "à quelqu'un à qui il va.")]),
 ("Deux : la prochaine fois, tu regardes d'abord les avis avec photos.", [(kara("<em>Deux :</em> la prochaine fois,"), None), (kara("regarde d'abord"), "tu regardes d'abord"), (kara("les <em>avis avec photos.</em>"), None)]),
 ("Trois : avant de valider, le code promo Hacou, huit cent quarante-six, dans la case code promo.", [(kara("<em>Trois :</em> avant de valider,"), None), (kara("le <em>code promo</em>"), "le code promo Hacou,"), (CODE, "huit cent quarante-six,"), (kara("dans la case <i>code promo.</i>"), None)]),
 ("Vérifie la ligne moins quatorze pour cent, selon les conditions de l'appli.", [(kara("Vérifie la ligne"), None), (kara("<em>-14&nbsp;%</em>"), "moins quatorze pour cent,"), (kara("selon les conditions"), None), (kara("de l'appli."), None)]),
 ("Enregistre cette vidéo, et envoie-la à ta pote qui se trompe toujours de taille.", [(kara("<em>Enregistre</em> cette vidéo,"), None), (kara("et envoie-la à ta pote"), None), (kara("qui se trompe <i>de taille.</i>"), "qui se trompe toujours de taille.")]),
]
SPLITS = [(0.2, 4.329), (4.629, 8.644), (8.944, 11.792), (12.092, 16.762), (17.062, 20.322), (20.622, 24.974)]

F = "font-family=\"Inter,Arial Black,sans-serif\" font-weight=\"900\""
HEART = f'''<path class="ol" d="M200 330 C80 250 40 190 70 130 C100 75 170 80 200 130 C230 80 300 75 330 130 C360 190 320 250 200 330 Z" fill="{FR}"/>'''
RECYCLE = f'''<circle class="ol" cx="200" cy="200" r="150" fill="{SG}"/><text x="200" y="262" text-anchor="middle" font-size="190" fill="#fff" {F}>♻</text>'''
# carte d'avis générique : étoiles + vignettes photo (aucune marque, aucun prix)
REVIEW = f'''<rect class="ol" x="20" y="20" width="560" height="330" rx="30" fill="#fff"/>
<text x="60" y="96" {F} font-size="56" fill="#f2b400">★★★★★</text>
<text x="60" y="150" {F} font-size="30" fill="#141414">Avis avec photos</text>
<rect x="60" y="180" width="140" height="140" rx="16" fill="#cfe3d3" stroke="#141414" stroke-width="5"/><path d="M84 300 L120 246 L150 280 L170 258 L190 300 Z" fill="{SG}"/>
<rect x="228" y="180" width="140" height="140" rx="16" fill="#f6d5e0" stroke="#141414" stroke-width="5"/><path d="M262 214 L294 202 Q310 218 326 202 L358 214 L346 236 L336 232 L336 300 L284 300 L284 232 L274 236 Z" fill="{FR}" stroke="#141414" stroke-width="4"/>
<rect x="396" y="180" width="140" height="140" rx="16" fill="#e6dccb" stroke="#141414" stroke-width="5"/><circle cx="466" cy="236" r="26" fill="#ffd84a" stroke="#141414" stroke-width="4"/><path d="M420 304 Q466 256 512 304 Z" fill="#8a7a66"/>'''
FIELD = f'''<rect class="ol" x="20" y="20" width="460" height="170" rx="26" fill="#fff"/>
<rect x="20" y="20" width="460" height="56" rx="26" fill="{SG}" stroke="#141414" stroke-width="8"/>
<text x="250" y="60" text-anchor="middle" {F} font-size="32" fill="#141414">CODE PROMO</text>
<rect x="50" y="98" width="330" height="70" rx="14" fill="#f3ece0" stroke="#141414" stroke-width="5"/>
<rect x="394" y="98" width="70" height="70" rx="14" fill="#2fa35a" stroke="#141414" stroke-width="5"/><text x="429" y="148" text-anchor="middle" {F} font-size="40" fill="#fff">✓</text>'''
ORDER = f'''<rect class="ol" x="70" y="10" width="300" height="500" rx="44" fill="#141414"/><rect x="90" y="54" width="260" height="420" rx="22" fill="#fff"/>
<text x="220" y="100" text-anchor="middle" {F} font-size="26" fill="#141414">Ma commande</text>
<rect x="110" y="126" width="220" height="62" rx="12" fill="#f3ece0" stroke="#141414" stroke-width="4"/><text x="124" y="166" {F} font-size="22" fill="#141414">Taille</text><text x="312" y="168" text-anchor="end" {F} font-size="26" fill="#2fa35a">✓</text>
<rect x="110" y="200" width="220" height="62" rx="12" fill="#f3ece0" stroke="#141414" stroke-width="4"/><text x="124" y="240" {F} font-size="22" fill="#141414">Livraison</text><text x="312" y="242" text-anchor="end" {F} font-size="26" fill="#2fa35a">✓</text>
<rect x="104" y="276" width="232" height="72" rx="14" fill="{SG}" stroke="#141414" stroke-width="6"/><text x="118" y="322" {F} font-size="22" fill="#141414">Code promo -14 %</text>
<rect x="130" y="400" width="180" height="54" rx="27" fill="#141414"/><text x="220" y="436" text-anchor="middle" {F} font-size="24" fill="#fff">Payer</text>'''

CSS = f'''
.dood span{{color:{FR};opacity:.4}}
.ban.red b{{background:{FR}}}
.ban.grn b{{background:{SG};color:#141414}}
#sub i{{background:{FR}}}
#sub u{{display:inline-block;padding:2px 22px 6px;margin:0 4px;border-radius:12px;background:{SG};color:#141414;border:5px solid #141414;text-decoration:none;font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:3px}}
.code{{position:absolute;left:90px;width:900px;text-align:center;z-index:4}}
.code .bx{{display:inline-block;background:#fff;border:7px solid #141414;border-radius:28px;box-shadow:10px 12px 0 #141414;padding:14px 40px 18px;white-space:nowrap}}
.code .lab{{font:900 34px 'Arial Black',Inter,sans-serif;letter-spacing:3px}}
.code .c{{font:900 84px 'Arial Black',Inter,sans-serif;letter-spacing:6px;color:#141414;line-height:1.1}}
.note{{position:absolute;left:120px;width:840px;text-align:center;font:700 italic 34px Inter,sans-serif;color:#4a4238}}
.cond{{position:absolute;left:90px;width:900px;text-align:center;font:700 28px Inter,sans-serif;color:#4a4238}}
'''


def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop', size=None):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    s = f' style="font-size:{size}px"' if size else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c"{s}>{inner}</div></div></div>'


BODY = chrome() + '''
  <div class="scene" data-s="0">''' + tag('MON RÉFLEXE') + ban('⚠ Pas ta taille ?', 290, 'red', rot=-3, size=92) + ban('Voilà mon réflexe', 430, size=60, rot=1) + \
    stk(190, 540, 330, 330, BOX, vb='0 0 400 400') + stk(560, 560, 300, 300, tee(FR), vb='0 0 400 400') + \
    code(890, size=80) + '''</div>
  <div class="scene" data-s="1" data-in="right">''' + tag('RÉFLEXE ①') + ban('✖ Je ne le jette pas', 300, 'red', g='1.0', size=58, rot=-2) + \
    stk(160, 430, 300, 300, RECYCLE, g='1.2', vb='0 0 400 400') + stk(600, 440, 300, 300, HEART, g='1.3', vb='0 0 400 400') + \
    ban('✔ Seconde main', 790, 'grn', g='1.2', size=56, rot=2) + ban('ou je l\'offre', 910, 'yel', g='1.3', size=52, rot=-1) + '''</div>
  <div class="scene" data-s="2" data-in="pop">''' + tag('RÉFLEXE ②') + ban('La prochaine fois :', 300, 'yel', g='2.0', size=56, rot=-2) + \
    ban('✔ Les avis avec photos', 430, 'grn', g='2.2', size=54, rot=2) + stk(240, 580, 600, 370, REVIEW, g='2.1', vb='0 0 600 370') + '''</div>
  <div class="scene" data-s="3" data-in="right">''' + tag('RÉFLEXE ③') + ban('Avant de valider', 300, 'red', g='3.0', size=62, rot=-2) + \
    stk(290, 440, 500, 210, FIELD, g='3.1', vb='0 0 500 210') + code(730, g='3.2', fx='stamp', size=84) + '''</div>
  <div class="scene" data-s="4" data-in="pop">''' + tag('AVANT DE PAYER') + ban('Vérifie cette ligne', 300, 'yel', size=60, rot=2) + \
    stk(330, 420, 420, 504, ORDER, g='4.0', vb='0 0 440 520') + red_circle(410, 690, 330, 120, '4.1') + \
    '<div class="note" style="top:1000px" data-g="4.2" data-fx="fade">-14 % sur la commande, selon les conditions de l\'appli</div></div>' + '''
  <div class="scene" data-s="5" data-in="pop">''' + tag('PARTAGE') + stk(430, 280, 220, 300, BOOKMARK, g='5.0', vb='0 0 260 320') + ban('Enregistre cette vidéo', 620, size=52, g='5.0', rot=-2) + ban('Envoie-la à ta pote ↗', 735, 'red', g='5.1', rot=2, size=52) + \
    code(860, g='5.1', fx='up', size=78) + '''
   <div class="ban" style="top:1440px" data-g="5.2" data-fx="up"><span class="pill" style="background:#fff;font-size:34px">-14 % · liens des articles tendance en bio</span></div>
   <div class="cond" style="top:1530px">Offre soumise aux conditions de l'appli</div></div>
'''
