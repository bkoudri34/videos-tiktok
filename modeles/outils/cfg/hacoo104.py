import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
# Hacoo, 23/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style D2 « Duo dessiné »,
# accent abricot / encre vert sapin, la pigeonne (p_bun=True). Sujet R retours (fiche « Vidéo 2 » du brief du 23/12) :
# « Ta taille habituelle ? Regarde ça avant de valider » : guide des tailles (tableau sans chiffres), avis avec photos,
# la taille au-dessus donc pas de retour à faire, puis le code avant de payer, ligne -14 %. Sans témoignage ni « compte bloqué »,
# le retour n'est jamais présenté comme interdit ou risqué. Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO »
# à l'image), aucun panier, aucun prix, aucun total. Règle du 26/11 : « Hacoo » seulement à l'oral.
# Voix : la pigeonne (P) = Soleil (azure), le malin (M) = cosmo (xai) ; speed 1.08, une synthèse par réplique, aucune
# réplique refaite ; silences de bord coupés, atempo 1.2 (Soleil, répliques 1 et 7) / 1.15 (Soleil) / 1.08 (cosmo), -19 LUFS,
# 0,2 s au début et 0,28 s entre les répliques (SPLITS). Réplique « Bof, si ça va pas, je fais un retour » retirée (durée).
NAME = 'hacoo104'
TITLE = 'Duo dessine ta taille habituelle abricot vert sapin'
TAIL = 2.4
CODE = '<u>HACOO846</u>'
LINES = [
 ("Code promo Hacou, huit cent quarante-six, sur l'appli Hacou : je prends ma taille habituelle !", [("<i>code&nbsp;promo</i>", "Code promo Hacou,"), (CODE, "huit cent quarante-six,"), ("sur l'appli :", "sur l'appli Hacou :"), ("je prends", None), ("<em>ma taille habituelle&nbsp;!</em>", None)]),
 ("Ta taille habituelle ? Ça change d'un vêtement à l'autre.", [("<em>Ta taille habituelle&nbsp;?</em>", None), ("Ça change", None), ("d'un vêtement", None), ("à l'autre.", None)]),
 ("Ouvre le guide des tailles. Mesure-toi, et compare.", [("Ouvre le", None), ("<em>guide des tailles.</em>", None), ("Mesure-toi,", None), ("et compare.", None)]),
 ("Regarde plutôt les avis avec photos : tu vois comment ça tombe en vrai.", [("Regarde plutôt", None), ("les <em>avis avec photos&nbsp;:</em>", None), ("tu vois comment", None), ("ça tombe en vrai.", None)]),
 ("Ah… je prends la taille au-dessus. Pas de retour à faire.", [("Ah… je prends", None), ("la taille au-dessus.", None), ("<em>Pas de retour</em>", None), ("à faire.", None)]),
 ("Et avant de payer : code promo Hacou, huit cent quarante-six. Deux lettres O.", [("Et <em>avant de payer&nbsp;:</em>", None), ("<i>code&nbsp;promo</i>", "code promo Hacou,"), (CODE, "huit cent quarante-six."), ("<em>Deux lettres O.</em>", None)]),
 ("Appliquer… moins quatorze pour cent, selon les conditions de l'appli !", [("Appliquer…", None), ("<em>-14&nbsp;%</em>,", "moins quatorze pour cent,"), ("selon les conditions", None), ("de l'appli&nbsp;!", None)]),
 ("Guide des tailles d'abord, code ensuite. Enregistre-la.", [("<em>Guide des tailles</em>", None), ("d'abord,", None), ("code ensuite.", None), ("<em>Enregistre-la.</em>", None)]),
]
SPLITS = [(0.2, 6.176), (6.456, 8.52), (8.8, 11.357), (11.637, 14.747), (15.027, 16.654), (16.934, 21.355), (21.635, 25.437), (25.717, 28.484)]
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'cool', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'shock', 'P': 'idle', 'shot': 'M'},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'M'},
 {'who': 'P', 'M': 'idle', 'P': 'think', 'shot': 'P'},
 {'who': 'M', 'M': 'cool', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'cool', 'shot': 'P'},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'wide', 'lbl': False},
]
BC = '#1f5c45'  # encre vert sapin (texte blanc lisible)
AB = '#ffd3a8'  # abricot clair
AO = '#f28c3a'  # abricot soutenu
JS = duo2d_js(DUO_LINES, p_bun=True, cap=AO)

CSS = '''
#bgtex{background:linear-gradient(rgba(242,140,58,.10) 2px,transparent 2px) 0 0/100% 64px,#fbf7f1}
#sub{left:90px;width:900px;font-size:68px}
#sub em{background:''' + BC + ''';color:#fff}
#sub i{background:''' + AB + '''}
#sub u{display:inline-block;text-decoration:none;background:#fff;color:#111;-webkit-text-stroke:0;padding:0 16px 4px;border-radius:14px;border:6px solid #111;box-shadow:5px 6px 0 #111;font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:4px;text-transform:none}
.hook{left:40px;width:1000px;font-size:56px;top:190px}
.hook em{color:''' + BC + '''}
.lbl{color:''' + BC + '''}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:''' + AB + ''';color:#111;border:6px solid #111;border-radius:26px;box-shadow:8px 9px 0 #111;padding:10px 36px 12px;white-space:nowrap}
.code .lab{font:900 30px 'Arial Black',Inter,sans-serif;letter-spacing:3px}
.code .c{font:900 84px 'Arial Black',Inter,sans-serif;letter-spacing:8px;line-height:1.1}
.sz{position:absolute;display:flex;gap:18px;align-items:center;white-space:nowrap}
.sz b{display:inline-block;width:96px;height:96px;line-height:86px;text-align:center;border:6px solid #111;border-radius:20px;background:#fff;font:900 54px 'Arial Black',Inter,sans-serif;color:#111;box-shadow:5px 6px 0 #111}
.sz b.on{background:''' + AO + ''';color:#fff}
.sz b.ok{background:''' + BC + ''';color:#fff}
.sz b.no{background:#eee;color:#999;text-decoration:line-through;text-decoration-color:#e63946;text-decoration-thickness:7px}
.sz .t{font:700 40px 'Comic Relief','Comic Sans MS',cursive;color:''' + BC + ''';margin-right:6px}
.gd{position:absolute;width:640px;padding:26px 32px 26px;border-radius:34px;background:#fff;border:7px solid #111;box-shadow:10px 12px 0 #111;white-space:nowrap}
.gd .t{font:900 40px 'Arial Black',Inter,sans-serif;letter-spacing:1px;color:''' + BC + ''';margin-bottom:16px}
.gd .grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.gd .grid span{height:50px;border:4px solid #111;border-radius:8px;background:#fbf7f1}
.gd .grid span.h{background:''' + AB + '''}
.gd .rul{margin-top:18px;height:46px;border:5px solid #111;border-radius:10px;background:repeating-linear-gradient(90deg,#111 0 4px,transparent 4px 40px) 0 0/100% 50% no-repeat,#ffe9a8}
.gd .r{margin-top:14px;font:800 42px Inter,sans-serif;color:#111}
.av{position:absolute;padding:22px 26px;border-radius:30px;background:#fff;border:7px solid #111;box-shadow:9px 11px 0 #111;white-space:nowrap;text-align:center}
.av .t{font:900 34px 'Arial Black',Inter,sans-serif;color:''' + BC + ''';margin-bottom:14px;letter-spacing:1px}
.av .row{display:flex;gap:14px}
.av .ph{position:relative;width:120px;height:150px;border:5px solid #111;border-radius:12px;background:''' + AB + ''';overflow:hidden}
.av .ph:before{content:'';position:absolute;left:40px;top:22px;width:40px;height:40px;border-radius:50%;background:#fff;border:4px solid #111}
.av .ph:after{content:'';position:absolute;left:22px;top:70px;width:76px;height:100px;border-radius:30px 30px 0 0;background:#fff;border:4px solid #111}
.av .st{margin-top:10px;font:900 34px Inter;color:''' + AO + ''';letter-spacing:4px}
.mini{position:absolute;padding:8px 22px;border:5px solid #111;border-radius:16px;background:#fff;color:#111;font:900 38px Inter,sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.step{position:absolute;padding:10px 26px;border:5px solid #111;border-radius:18px;background:#fff;font:900 52px Inter,'Arial Black',sans-serif;color:#111;white-space:nowrap;box-shadow:6px 7px 0 #111}
.step b{display:inline-block;width:62px;height:62px;line-height:62px;border-radius:50%;background:''' + BC + ''';color:#fff;text-align:center;margin-right:14px;font-size:40px}
.endc{top:200px;left:95px;width:820px}
.endc .k{color:''' + BC + '''}
.endc .c{font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:6px;font-size:112px;background:''' + AB + '''}
.endc .nt{margin-top:12px;font:700 32px 'Comic Relief','Comic Sans MS',cursive;color:''' + BC + '''}
'''


def code(top, g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">CODE PROMO :</div><div class="c">HACOO846</div></div></div>'


GRID = ''.join('<span class="h"></span>' if k < 4 else '<span></span>' for k in range(12))

BODY = duo2d_body('le malin', 'la pigeonne') + '''
  <div class="scene" data-s="0"><div class="hook">Ta taille habituelle&nbsp;?<br><em>Regarde ça avant de valider</em></div>''' + code(370) + '''
   <div class="sz" style="left:250px;top:590px" data-g="0.3" data-fx="stamp"><span class="t">je prends :</span><b>S</b><b class="on">M</b><b>L</b></div></div>
''' + anc('M', '<div class="bub" style="left:-90px;top:-240px" data-g="1.0" data-fx="stamp">?!</div>', '1') + '''
  <div class="scene" data-s="2" data-in="pop">
   <div class="gd" style="left:220px;top:180px" data-g="2.0" data-fx="up"><div class="t">GUIDE DES TAILLES</div>
    <div class="grid">''' + GRID + '''</div><div class="rul"></div>
    <div class="r" data-g="2.2" data-fx="stamp">✓ mesure-toi</div><div class="r" data-g="2.3" data-fx="stamp">✓ compare</div></div></div>
''' + anc('M', '<div class="av" style="left:-330px;top:-470px" data-g="3.1" data-fx="up"><div class="t">AVIS AVEC PHOTOS</div><div class="row"><div class="ph"></div><div class="ph"></div><div class="ph"></div></div><div class="st">★★★★★</div></div>', '3') + '''
''' + anc('P', '<div class="sz" style="left:-150px;top:-300px" data-g="4.1" data-fx="stamp"><b class="no">M</b><b class="ok">L ✓</b></div><div class="tag green" style="left:-200px;top:-165px;transform:rotate(-3deg);background:' + BC + '" data-g="4.2" data-fx="stamp">pas de retour à faire</div>', '4') + '''
  <div class="scene" data-s="5" data-in="pop">
   <div class="step" style="left:210px;top:180px;transform:rotate(-2deg)" data-g="5.0" data-fx="stamp"><b>1</b>avant de payer</div>
''' + code(290, '5.1', 'stamp') + '''
   <div class="mini" style="left:560px;top:520px;transform:rotate(2deg);background:''' + BC + ''';color:#fff" data-g="5.3" data-fx="pop">deux lettres O</div>
   <div class="step" style="left:110px;top:540px;transform:rotate(2deg)" data-g="5.3" data-fx="stamp"><b>2</b>Appliquer</div></div>
''' + anc('P', '<div class="tag green" style="left:-230px;top:-160px" data-g="6.1" data-fx="stamp" data-slow="6.1">✔ Code promo : -14 %</div>', '6') + '''
  <div class="scene" data-s="7" data-in="pop" style="z-index:7">
   <div class="endc" data-g="7.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="7.1" data-fx="pop">liens des articles tendance en bio</div><div class="nt" data-g="7.2" data-fx="pop">guide des tailles d'abord, code ensuite</div>
    <div class="x">Guide des tailles · avis avec photos · code avant de payer<br>Offre soumise aux conditions de l'appli</div></div>
  </div>
'''
