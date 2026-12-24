import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo import *
# Hacoo, 24/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style D « Duo 3D »,
# sol aubergine, accent vert menthe. Fiche de réserve « Vidéo 3 » du brief du 23/12, sans sujet R :
# « Il cherche le code… après avoir payé » -> le code, c'est AVANT Payer -> l'ordre : la case, appliquer, la ligne, payer
# -> HACOO846 deux lettres O -> la ligne -14 % selon les conditions de l'appli. Rien sur le service client ni sur un remboursement.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : le malin (M) = Leo (xai), le pigeon (P) = Mathieu (inworld), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences de bord coupés, -19 LUFS, 0,2 s au début et 0,22 à 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo105'
TITLE = 'Duo 3D code apres payer aubergine'
HEAD = THREE
CODE = '<u>HACOO846</u>'
LINES = [
 ("C'est payé, sur l'appli Hacou ! Maintenant, je mets le code promo Hacou, huit cent quarante-six.", [("C'est <em>payé,</em>", None), ("sur l'appli&nbsp;!", "sur l'appli Hacou !"), ("Maintenant,", None), ("je mets le", None), ("<i>code promo</i>", "code promo Hacou,"), (CODE, "huit cent quarante-six.")]),
 ("Attends. Tu as déjà payé ?", [("<em>Attends.</em>", None), ("Tu as déjà", None), ("<em>payé&nbsp;?</em>", None)]),
 ("Le code, c'est avant de toucher payer. Pas après.", [("Le code,", None), ("c'est <em>avant</em>", None), ("de toucher payer.", None), ("<em>Pas après.</em>", None)]),
 ("Et je peux pas le rajouter ?", [("Et je peux pas", None), ("le <em>rajouter&nbsp;?</em>", None)]),
 ("Retiens l'ordre : la case, appliquer, la ligne, et seulement là, tu paies.", [("Retiens <em>l'ordre&nbsp;:</em>", None), ("la case,", None), ("appliquer,", None), ("la ligne,", None), ("et seulement là,", None), ("<em>tu paies.</em>", None)]),
 ("D'accord… code promo Hacou, huit cent quarante-six, deux lettres O. Appliquer.", [("D'accord…", None), ("<i>code promo</i>", "code promo Hacou,"), (CODE, "huit cent quarante-six,"), ("<em>deux lettres O.</em>", None), ("Appliquer.", None)]),
 ("Moins quatorze pour cent !", [("<em>-14&nbsp;%&nbsp;!</em>", "Moins quatorze pour cent !")]),
 ("Selon les conditions de l'appli. La prochaine fois, avant de payer.", [("Selon les conditions", None), ("de l'appli.", None), ("La prochaine fois,", None), ("<em>avant de payer.</em>", None)]),
 ("Enregistre-la, pour ta prochaine commande.", [("<em>Enregistre-la,</em>", None), ("pour ta prochaine", None), ("commande.", None)]),
]
SPLITS = [(0.2, 4.953), (5.253, 6.976), (7.226, 10.011), (10.311, 11.291), (11.571, 16.575), (16.875, 21.416), (21.636, 22.676), (22.976, 26.833), (27.113, 29.231)]
MINLEN = 0.9
GAP = 0.12
TAIL = 2.6
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'cool', 'shot': 'wide'},
 {'who': 'M', 'M': 'shock', 'P': 'idle', 'shot': 'M'},
 {'who': 'M', 'M': 'head', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P'},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'think', 'shot': 'P', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'cool', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'cool', 'P': 'idle', 'shot': 'M'},
 {'who': 'M', 'M': 'cool', 'P': 'hip', 'shot': 'wide', 'lbl': False},
]
JS = duo_js(DUO_LINES, bg=0x3a2340)

OR = '#3ddc97'
CSS = '''
#sub{font-size:78px;left:60px;width:960px}
#sub i{text-transform:none;color:#8ff0c4}
#sub em,.hook em{background:#3ddc97;color:#111}
#sub u{display:inline-block;text-decoration:none;background:#fff;color:#111;-webkit-text-stroke:0;padding:0 18px 4px;border-radius:14px;border:6px solid #111;box-shadow:0 8px 0 rgba(0,0,0,.45);font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:4px}
.hook{top:100px;font-size:72px;left:70px;width:940px;line-height:1.22}
#bgtex,#stage,html,body{background:#3a2340}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:#fff;color:#111;border:7px solid #111;border-radius:28px;box-shadow:0 14px 0 rgba(0,0,0,.4);padding:14px 40px 18px;white-space:nowrap}
.code .lab{font:900 34px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#111}
.code .c{font:900 92px Inter,'Arial Black',sans-serif;letter-spacing:8px;line-height:1.1;color:#111}
.code .c .ring{display:inline-block;border:7px solid #3ddc97;border-radius:50%;padding:0 4px;margin:0 -2px}
.mini{position:absolute;padding:8px 22px;border-radius:16px;background:#fff;color:#111;font:900 42px 'Inter',sans-serif;box-shadow:0 8px 0 rgba(0,0,0,.35);white-space:nowrap}
.ok2{position:absolute;padding:10px 28px;border-radius:40px;background:#22c55e;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.ko2{position:absolute;padding:10px 28px;border-radius:40px;background:#e5322d;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.scr{position:absolute;width:560px;border-radius:44px;background:#111827;border:8px solid #2b3446;box-shadow:0 20px 70px rgba(0,0,0,.6);padding:30px 28px;text-align:left;white-space:nowrap}
.scr .h{font:900 30px Inter,sans-serif;color:#fff;letter-spacing:1px;margin-bottom:16px}
.scr .r{height:62px;border-radius:14px;background:#263043;margin-bottom:12px}
.scr .lab{font:800 24px Inter,sans-serif;letter-spacing:3px;color:#9ca3af;margin:6px 0 8px}
.scr .f{height:96px;border-radius:18px;background:#fff;border:6px solid #3ddc97;display:flex;align-items:center;padding:0 22px;font:900 58px Inter,'Arial Black',sans-serif;color:#111;letter-spacing:4px}
.scr .ln{margin-top:14px;padding:10px 16px;border-radius:14px;background:#dcfce7;color:#166534;font:900 34px Inter,sans-serif}
.scr .pay{margin-top:14px;height:74px;border-radius:40px;background:#3a4256;color:#cbd5e1;font:900 34px Inter,sans-serif;display:flex;align-items:center;justify-content:center}
.endc .c{font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:6px;font-size:118px;color:#111}
.endc .k{color:#3ddc97}
.scr .emp{margin-top:14px;padding:16px;border-radius:14px;border:5px dashed #3ddc97;color:#3ddc97;font:900 34px Inter,sans-serif;text-align:center}
.steps{position:absolute;left:150px;top:120px;width:780px;background:#fff;border:7px solid #111;border-radius:30px;box-shadow:0 14px 0 rgba(0,0,0,.4);padding:22px 34px}
.steps .t{font:900 34px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#111;margin-bottom:10px}
.steps .s{font:900 50px Inter,sans-serif;color:#111;padding:8px 18px;border-radius:16px;margin:8px 0;background:#eef2f1}
.steps .s b{display:inline-block;width:62px;height:62px;line-height:62px;text-align:center;border-radius:50%;background:#3ddc97;color:#111;margin-right:18px}
.steps .s.last{background:#3ddc97}
.steps .s.last b{background:#111;color:#3ddc97}
.paid{position:absolute;padding:14px 40px;border-radius:50px;background:#64748b;color:#fff;font:900 54px Inter,sans-serif;white-space:nowrap;box-shadow:inset 0 8px 0 rgba(0,0,0,.35)}
'''

def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c">{inner}</div></div></div>'


O = '<span class="ring">O</span>'
BODY = duo_body('LE MALIN', 'LE PIGEON') + """
  <div class="scene" data-s="0"><div class="hook">Il cherche le code…<br><em>après avoir payé</em></div>""" + code(320) + """</div>
  <div class="scene" data-s="0" data-in="pop"><div class="paid" style="left:90px;top:640px;transform:rotate(-5deg)" data-g="0.1" data-fx="stamp">✔ Payer (déjà appuyé)</div></div>
""" + anc('M', '<div class="bub" style="left:-60px;top:-230px" data-g="1.0" data-fx="stamp">?!</div>', '1') + """
  <div class="scene" data-s="2" data-in="pop">
   <div class="ko2" style="left:110px;top:200px;transform:rotate(-4deg)" data-g="2.3" data-fx="stamp">✖ le code après Payer</div>
   <div class="ok2" style="left:300px;top:330px;transform:rotate(3deg)" data-g="2.1" data-fx="stamp">✔ le code avant Payer</div></div>
""" + anc('P', '<div class="mini" style="left:-150px;top:-150px;transform:rotate(3deg)" data-g="3.1" data-fx="pop">le rajouter… ?</div>', '3') + """
  <div class="scene" data-s="4" data-in="pop">
   <div class="steps" data-g="4.0" data-fx="up"><div class="t">L'ORDRE DES ÉTAPES</div>
    <div class="s" data-g="4.1" data-fx="pop"><b>1</b>la case code promo</div>
    <div class="s" data-g="4.2" data-fx="pop"><b>2</b>Appliquer</div>
    <div class="s" data-g="4.3" data-fx="pop"><b>3</b>la ligne -14 %</div>
    <div class="s last" data-g="4.5" data-fx="stamp"><b>4</b>et là : Payer</div></div></div>
  <div class="scene" data-s="5" data-in="pop">""" + code(230, inner='HAC' + O + O + '846', g='5.1', fx='stamp') + """
   <div class="mini" style="left:330px;top:480px;transform:rotate(-2deg)" data-g="5.3" data-fx="pop">deux lettres O</div>
   <div class="ok2" style="left:380px;top:580px;transform:rotate(2deg)" data-g="5.4" data-fx="stamp">✔ appliquer</div></div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="scr" style="left:260px;top:70px" data-g="6.0" data-fx="up"><div class="h">Ma commande</div><div class="r"></div>
    <div class="lab">CODE PROMO</div><div class="f">HACOO846</div><div class="ln" data-g="6.0" data-fx="stamp" data-slow="6.0">✔ Code promo : -14 %</div><div class="pay" style="background:#3ddc97;color:#111">et seulement là : Payer</div></div></div>
  <div class="scene" data-s="7" data-in="pop">
   <div class="ok2" style="left:150px;top:230px;transform:rotate(-3deg)" data-g="7.3" data-fx="stamp">✔ avant de payer</div>
   <div class="mini" style="left:180px;top:360px;transform:rotate(2deg)" data-g="7.0" data-fx="pop">selon les conditions de l'appli</div></div>
  <div class="scene" data-s="8" data-in="pop" style="z-index:7">
   <div class="endc" data-g="8.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="8.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Le code, c'est avant Payer. Enregistre-la ↗<br>Offre soumise aux conditions de l'appli</div></div>
  </div>
"""
