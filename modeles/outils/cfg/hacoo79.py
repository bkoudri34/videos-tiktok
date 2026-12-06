import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo import *
# Hacoo, 06/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style D « Duo 3D »,
# sol vert nuit, accent orange corail. Sujet : « STOP, tu valides sans le code ? » : le pigeon allait payer sans code promo ->
# le code se met AVANT de valider -> où (la case code promo sur l'écran de commande) -> quoi (HACOO846 : deux lettres O, pas des zéros)
# -> vérifier que la ligne -14 % apparaît ; pas de ligne = on ne valide pas -> fin « enregistre / liens en bio ».
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : le malin (M) = Leo (xai), le pigeon (P) = Mathieu (inworld), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences internes plafonnés à 0,16 s, atempo 1.1, -19 LUFS, recollées avec 0,2 s au début et 0,35 s entre elles (SPLITS).
NAME = 'hacoo79'
TITLE = 'Duo 3D tu valides sans le code corail'
HEAD = THREE
CODE = '<u>HACOO846</u>'
LINES = [
 ("Stop ! Tu payes sur l'appli Hacou sans le code promo Hacou huit cent quarante-six ?", [("<em>Stop&nbsp;!</em>", None), ("Tu payes", "Tu payes sur l'appli Hacou"), ("sans le <i>code promo</i>", "sans le code promo Hacou"), (CODE + "&nbsp;?", "huit cent quarante-six ?")]),
 ("Bah… je pensais le mettre après.", [("Bah…", None), ("je pensais le mettre", None), ("<em>après.</em>", None)]),
 ("Après le paiement, c'est trop tard. Le code se met avant de valider.", [("Après le paiement,", None), ("c'est <em>trop&nbsp;tard.</em>", None), ("Le code se met", None), ("<i>avant</i> de valider.", None)]),
 ("Sur l'écran de ta commande, cherche la case code promo.", [("Sur l'écran", None), ("de ta commande,", None), ("cherche la case", None), ("<em>code&nbsp;promo.</em>", None)]),
 ("Et je tape quoi, exactement ?", [("Et je tape quoi,", None), ("<em>exactement&nbsp;?</em>", None)]),
 ("Code promo Hacou huit cent quarante-six. Avec deux lettres O, pas des zéros.", [("<i>Code promo</i>", "Code promo Hacou"), (CODE, "huit cent quarante-six."), ("Avec <em>deux&nbsp;lettres&nbsp;O,</em>", None), ("pas des zéros.", None)]),
 ("Attends… une ligne moins quatorze pour cent vient d'apparaître !", [("Attends…", None), ("une ligne", None), ("<em>-14&nbsp;%</em>", "moins quatorze pour cent"), ("vient d'apparaître&nbsp;!", None)]),
 ("Voilà. Pas de ligne, tu ne valides pas. Selon les conditions de l'appli.", [("Voilà.", None), ("Pas de ligne,", None), ("tu <em>ne valides pas.</em>", None), ("Selon les conditions", None), ("de l'appli.", None)]),
 ("Enregistre la vidéo. Les liens des articles tendance sont en bio.", [("<em>Enregistre</em> la vidéo.", None), ("Les liens des articles", None), ("tendance sont <i>en bio.</i>", None)]),
]
SPLITS = [(0.2, 4.166), (4.516, 6.261), (6.611, 9.735), (10.085, 12.751), (13.101, 14.44), (14.79, 18.706), (19.056, 21.387), (21.737, 24.873), (25.223, 28.235)]
MINLEN = 0.9
GAP = 0.12
TAIL = 2.6
DUO_LINES = [
 {'who': 'M', 'M': 'point', 'P': 'shock', 'shot': 'wide'},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P'},
 {'who': 'M', 'M': 'head', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'think', 'shot': 'P'},
 {'who': 'M', 'M': 'cool', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'hip', 'P': 'shock', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'M'},
 {'who': 'M', 'M': 'point', 'P': 'head', 'shot': 'wide', 'lbl': False},
]
JS = duo_js(DUO_LINES, bg=0x0b1f1a)

OR = '#ff7a45'
CSS = '''
#sub{font-size:78px;left:60px;width:960px}
#sub i{text-transform:none;color:#ff9a6b}
#sub em,.hook em{background:#ff7a45;color:#111}
#sub u{display:inline-block;text-decoration:none;background:#fff;color:#111;-webkit-text-stroke:0;padding:0 18px 4px;border-radius:14px;border:6px solid #111;box-shadow:0 8px 0 rgba(0,0,0,.45);font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:4px}
.hook{top:110px;font-size:72px;left:70px;width:940px}
#bgtex,#stage,html,body{background:#0b1f1a}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:#fff;color:#111;border:7px solid #111;border-radius:28px;box-shadow:0 14px 0 rgba(0,0,0,.4);padding:14px 40px 18px;white-space:nowrap}
.code .lab{font:900 34px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#111}
.code .c{font:900 92px Inter,'Arial Black',sans-serif;letter-spacing:8px;line-height:1.1;color:#111}
.code .c .ring{display:inline-block;border:7px solid #ff7a45;border-radius:50%;padding:0 4px;margin:0 -2px}
.mini{position:absolute;padding:8px 22px;border-radius:16px;background:#fff;color:#111;font:900 42px 'Inter',sans-serif;box-shadow:0 8px 0 rgba(0,0,0,.35);white-space:nowrap}
.ok2{position:absolute;padding:10px 28px;border-radius:40px;background:#22c55e;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.ko2{position:absolute;padding:10px 28px;border-radius:40px;background:#e5322d;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.scr{position:absolute;width:560px;border-radius:44px;background:#111827;border:8px solid #2b3446;box-shadow:0 20px 70px rgba(0,0,0,.6);padding:30px 28px;text-align:left;white-space:nowrap}
.scr .h{font:900 30px Inter,sans-serif;color:#fff;letter-spacing:1px;margin-bottom:16px}
.scr .r{height:62px;border-radius:14px;background:#263043;margin-bottom:12px}
.scr .lab{font:800 24px Inter,sans-serif;letter-spacing:3px;color:#9ca3af;margin:6px 0 8px}
.scr .f{height:96px;border-radius:18px;background:#fff;border:6px solid #ff7a45;display:flex;align-items:center;padding:0 22px;font:900 58px Inter,'Arial Black',sans-serif;color:#111;letter-spacing:4px}
.scr .ln{margin-top:14px;padding:10px 16px;border-radius:14px;background:#dcfce7;color:#166534;font:900 34px Inter,sans-serif}
.scr .pay{margin-top:14px;height:74px;border-radius:40px;background:#3a4256;color:#cbd5e1;font:900 34px Inter,sans-serif;display:flex;align-items:center;justify-content:center}
.endc .c{font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:6px;font-size:118px;color:#111}
.endc .k{color:#ff7a45}
'''


def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c">{inner}</div></div></div>'


BODY = duo_body('LE MALIN', 'LE PIGEON') + '''
  <div class="scene" data-s="0"><div class="hook"><em>STOP ✋</em><br>Tu valides<br>sans le code&nbsp;?</div>''' + code(410) + '''</div>
''' + anc('P', '<div class="bub" style="left:-95px;top:-230px" data-g="1.0" data-fx="stamp">?</div>', '1') + '''
  <div class="scene" data-s="2" data-in="pop">
   <div class="ko2" style="left:150px;top:300px;transform:rotate(-4deg)" data-g="2.0" data-fx="stamp">✖ après le paiement</div>
   <div class="ok2" style="left:330px;top:450px;transform:rotate(3deg)" data-g="2.2" data-fx="stamp">✔ avant de valider</div></div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="scr" style="left:260px;top:90px" data-g="3.0" data-fx="up"><div class="h">Ma commande</div><div class="r"></div><div class="r" style="width:70%"></div>
    <div class="lab">CODE PROMO</div><div class="f" data-g="3.2" data-fx="pop">|</div><div class="pay">Valider</div></div>
   <div class="tag" style="left:150px;top:455px;background:#ff7a45;transform:rotate(-5deg)" data-g="3.2" data-fx="stamp">ici ➜</div></div>
''' + anc('P', '<div class="bub" style="left:-95px;top:-230px" data-g="4.0" data-fx="stamp">?!</div>', '4') + '''
  <div class="scene" data-s="5" data-in="pop">''' + code(230, inner='HAC<span class="ring">O</span><span class="ring">O</span>846', g='5.0', fx='stamp') + '''
   <div class="mini" style="left:230px;top:500px;transform:rotate(-3deg)" data-g="5.2" data-fx="pop">2 lettres O · pas des zéros</div></div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="scr" style="left:260px;top:70px" data-g="6.0" data-fx="up"><div class="h">Ma commande</div><div class="r"></div>
    <div class="lab">CODE PROMO</div><div class="f">HACOO846</div><div class="ln" data-g="6.1" data-fx="stamp" data-slow="6.1">✔ Code promo : -14 %</div><div class="pay" style="background:#22c55e;color:#fff">Valider</div></div></div>
''' + anc('M', '<div class="ko2" style="left:-260px;top:-250px;transform:rotate(-4deg)" data-g="7.0" data-fx="stamp">pas de ligne = ✖</div><div class="mini" style="left:-250px;top:-140px;transform:rotate(3deg)" data-g="7.2" data-fx="pop">selon les conditions de l\'appli</div>', '7') + '''
  <div class="scene" data-s="8" data-in="pop" style="z-index:7">
   <div class="endc" data-g="8.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="8.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Tape le code avant de valider · vérifie la ligne -14 %<br>Offre soumise aux conditions de l'appli</div></div>
  </div>
'''
