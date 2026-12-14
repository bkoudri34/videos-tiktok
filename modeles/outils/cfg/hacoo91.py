import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
# Hacoo, 14/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style D2 « Duo dessiné »,
# accent lavande / encre noire, la pigeonne (p_bun=True). Sujet R retours (fiche « Vidéo 2 » du brief du 14/12) :
# « Elle veut tout renvoyer… sans lire ça » : lire les conditions de retour dans l'appli (délai, état de l'article, étiquettes,
# sans aucun chiffre), sinon seconde main ou l'offrir, la prochaine fois avis avec photos et code avant de valider, ligne -14 %.
# Sans témoignage ni « compte bloqué ». Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image),
# aucun panier, aucun prix, aucun total. Règle du 26/11 : « Hacoo » seulement à l'oral.
# Voix : la pigeonne (P) = Hélène (inworld), le malin (M) = Leo (xai) ; speed 1.08, une synthèse par réplique, aucune
# réplique refaite ; silences internes plafonnés à 0,16 s, atempo 1.1 (Hélène) / 1.12 (Leo), -19 LUFS,
# 0,2 s au début et 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo91'
TITLE = 'Duo dessine elle veut tout renvoyer lavande'
TAIL = 2.8
CODE = '<u>HACOO846</u>'
LINES = [
 ("Sur l'appli Hacou, code promo Hacou, huit cent quarante-six… et là, je renvoie tout !", [("Sur l'appli,", "Sur l'appli Hacou,"), ("<i>code&nbsp;promo</i>", "code promo Hacou,"), (CODE, "huit cent quarante-six…"), ("et là, je <em>renvoie&nbsp;tout&nbsp;!</em>", None)]),
 ("Tout ? Attends. Tu as lu les conditions de retour ?", [("<em>Tout&nbsp;?</em> Attends.", None), ("Tu as lu", None), ("les <em>conditions de retour&nbsp;?</em>", None)]),
 ("Le délai, l'état de l'article : tout est dans l'appli. Lis avant de demander.", [("Le délai,", None), ("l'état de l'article :", None), ("tout est <em>dans l'appli.</em>", None), ("<em>Lis</em> avant de demander.", None)]),
 ("Et si ça ne rentre pas dedans ?", [("Et si ça ne rentre", None), ("<em>pas dedans&nbsp;?</em>", None)]),
 ("Tu le revends en seconde main, ou tu l'offres.", [("Tu le revends", None), ("en <em>seconde main,</em>", None), ("ou tu <em>l'offres.</em>", None)]),
 ("Et la prochaine fois : avis avec photos, et le code promo Hacou, huit cent quarante-six, avant de valider.", [("Et la prochaine fois :", None), ("<em>avis avec photos,</em>", None), ("et le <i>code&nbsp;promo</i>", "et le code promo Hacou,"), (CODE, "huit cent quarante-six,"), ("<em>avant de valider.</em>", None)]),
 ("J'ai moins quatorze pour cent, la ligne est là !", [("J'ai <em>-14&nbsp;%</em>,", "J'ai moins quatorze pour cent,"), ("la ligne est <em>là&nbsp;!</em>", None)]),
 ("Selon les conditions de l'appli. Envoie la vidéo à celle qui veut tout renvoyer.", [("Selon les conditions", None), ("de l'appli.", None), ("<em>Envoie la vidéo</em>", None), ("à celle qui veut", None), ("tout renvoyer.", None)]),
]
SPLITS = [(0.2, 3.669), (3.969, 5.79), (6.09, 9.66), (9.96, 11.126), (11.426, 13.11), (13.41, 18.514), (18.814, 20.517), (20.817, 24.112)]
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'shock', 'P': 'idle', 'shot': 'M'},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'think', 'shot': 'P'},
 {'who': 'M', 'M': 'head', 'P': 'idle', 'shot': 'M'},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'hip', 'shot': 'P'},
 {'who': 'M', 'M': 'cool', 'P': 'idle', 'shot': 'wide', 'lbl': False},
]
BC = '#6d4fd1'  # lavande soutenue (texte blanc lisible)
LV = '#e7defc'  # lavande claire
JS = duo2d_js(DUO_LINES, p_bun=True, cap=BC)

CSS = '''
#sub{left:90px;width:900px;font-size:68px}
#sub em{background:''' + BC + ''';color:#fff}
#sub u{display:inline-block;text-decoration:none;background:#fff;color:#111;-webkit-text-stroke:0;padding:0 16px 4px;border-radius:14px;border:6px solid #111;box-shadow:5px 6px 0 #111;font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:4px;text-transform:none}
.hook{left:60px;width:960px;font-size:66px;top:190px}
.hook em{color:''' + BC + '''}
.lbl{color:''' + BC + '''}
.tag.bc{background:''' + BC + ''';color:#fff}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:''' + LV + ''';color:#111;border:6px solid #111;border-radius:26px;box-shadow:8px 9px 0 #111;padding:10px 36px 12px;white-space:nowrap}
.code .lab{font:900 30px 'Arial Black',Inter,sans-serif;letter-spacing:3px}
.code .c{font:900 84px 'Arial Black',Inter,sans-serif;letter-spacing:8px;line-height:1.1}
.cond{position:absolute;width:600px;padding:28px 34px 24px;border-radius:34px;background:#fff;border:7px solid #111;box-shadow:10px 12px 0 #111;white-space:nowrap}
.cond .t{font:900 40px 'Arial Black',Inter,sans-serif;letter-spacing:1px;color:''' + BC + ''';margin-bottom:10px}
.cond .r{display:flex;align-items:center;font:800 46px Inter,sans-serif;color:#111;margin-top:12px}
.cond .r i{display:inline-block;width:46px;height:46px;border:5px solid #111;border-radius:8px;margin-right:20px;font-style:normal;text-align:center;line-height:40px;font-size:38px;color:''' + BC + '''}
.mini{position:absolute;padding:8px 22px;border:5px solid #111;border-radius:16px;background:#fff;color:#111;font:900 38px Inter,sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.step{position:absolute;padding:10px 26px;border:5px solid #111;border-radius:18px;background:#fff;font:900 52px Inter,'Arial Black',sans-serif;color:#111;white-space:nowrap;box-shadow:6px 7px 0 #111}
.step b{display:inline-block;width:62px;height:62px;line-height:62px;border-radius:50%;background:''' + BC + ''';color:#fff;text-align:center;margin-right:14px;font-size:40px}
.box{position:absolute;width:150px;height:120px;border:6px solid #111;border-radius:10px;background:#d9b98a;box-shadow:6px 7px 0 #111}
.box:before{content:'';position:absolute;left:58px;top:-6px;width:22px;height:120px;background:#f3e3c3;border-left:4px solid #111;border-right:4px solid #111}
.endc{top:200px;left:95px;width:820px}
.endc .k{color:''' + BC + '''}
.endc .c{font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:6px;font-size:112px;background:''' + LV + '''}
.endc .nt{margin-top:12px;font:700 32px 'Comic Relief','Comic Sans MS',cursive;color:''' + BC + '''}
'''


def code(top, g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">CODE PROMO :</div><div class="c">HACOO846</div></div></div>'


BODY = duo2d_body('le malin', 'la pigeonne') + '''
  <div class="scene" data-s="0"><div class="hook">Elle veut tout renvoyer…<br><em>sans lire ça</em></div>''' + code(470) + '''<div class="tag red" style="left:90px;top:680px;transform:rotate(-4deg);font-size:44px" data-g="0.3" data-fx="stamp">je renvoie tout !</div></div>
''' + anc('P', '<div class="bub" style="left:-90px;top:-230px" data-g="1.0" data-fx="stamp">?!</div>', '1') + '''
  <div class="scene" data-s="2" data-in="pop">
   <div class="cond" style="left:240px;top:190px" data-g="2.0" data-fx="up"><div class="t">CONDITIONS DE RETOUR</div>
    <div class="r" data-g="2.0" data-fx="stamp"><i>✓</i>le délai</div>
    <div class="r" data-g="2.1" data-fx="stamp"><i>✓</i>l'état de l'article</div>
    <div class="r" data-g="2.2" data-fx="stamp"><i>✓</i>les étiquettes</div></div>
   <div class="mini" style="left:300px;top:640px;transform:rotate(-3deg);background:''' + BC + ''';color:#fff" data-g="2.3" data-fx="pop">lis avant de demander</div></div>
''' + anc('P', '<div class="bub" style="left:-90px;top:-230px" data-g="3.0" data-fx="stamp">?</div>', '3') + '''
  <div class="scene" data-s="4" data-in="pop">
   <div class="tag green" style="left:180px;top:250px;transform:rotate(-3deg)" data-g="4.1" data-fx="stamp">✔ Seconde main</div>
   <div class="tag green" style="left:330px;top:400px;transform:rotate(2deg)" data-g="4.2" data-fx="stamp">✔ Ou tu l'offres</div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="step" style="left:200px;top:190px;transform:rotate(-2deg)" data-g="5.1" data-fx="stamp"><b>1</b>avis avec photos</div>
''' + code(340, '5.3', 'stamp') + '''
   <div class="step" style="left:230px;top:600px;transform:rotate(2deg)" data-g="5.4" data-fx="stamp"><b>2</b>avant de valider</div></div>
''' + anc('P', '<div class="tag green" style="left:-230px;top:-160px" data-g="6.0" data-fx="stamp" data-slow="6.0">✔ Code promo : -14 %</div>', '6') + '''
  <div class="scene" data-s="7" data-in="pop" style="z-index:7">
   <div class="endc" data-g="7.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="7.1" data-fx="pop">liens des articles tendance en bio</div><div class="nt" data-g="7.2" data-fx="pop">envoie-la à celle qui veut tout renvoyer</div>
    <div class="x">Lis les conditions de retour · avis avec photos · code avant de valider<br>Offre soumise aux conditions de l'appli</div></div>
  </div>
'''
