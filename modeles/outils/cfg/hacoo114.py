import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
# Hacoo, 30/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style D2 « Duo dessiné »,
# accent violet / vert pomme sur papier, la pigeonne (p_bun=True). Fiche « Vidéo 2 » du brief du 30/12 :
# « Un an de commandes… sans voir cette case » : bilan 2026, codes utilisés 0, la case code promo juste au-dessus de Payer,
# HACOO846 deux lettres O, Appliquer, ligne -14 %, vérifier avant de payer. Sans sujet R.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total,
# aucune économie chiffrée sur l'année. Règle du 26/11 : « Hacoo » seulement à l'oral.
# Voix : la pigeonne (P) = Hélène (inworld), le malin (M) = Leo (xai) ; speed 1.08, une synthèse par réplique, aucune
# réplique refaite ; silences de bord coupés, silences internes plafonnés à 0,22 s, atempo 1.15 (réplique 1) / 1.08 (Hélène)
# / 1.05 (Leo), -19 LUFS, 0,2 s au début et 0,26 à 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo114'
TITLE = 'Duo dessine un an sans voir cette case violet vert pomme'
TAIL = 2.6
CODE = '<u>HACOO846</u>'
LINES = [
 ("Code promo Hacou, huit cent quarante-six, sur l'appli Hacou ? Mon bilan deux mille vingt-six : jamais utilisé. Il se met où ?", [("<i>code&nbsp;promo</i>", "Code promo Hacou,"), (CODE, "huit cent quarante-six,"), ("sur l'appli&nbsp;?", "sur l'appli Hacou ?"), ("Mon bilan 2026&nbsp;:", "Mon bilan deux mille vingt-six :"), ("<em>jamais utilisé.</em>", None), ("Il se met où&nbsp;?", None)]),
 ("Attends… tu n'as jamais vu la case ?", [("Attends…", None), ("tu n'as <em>jamais vu</em>", None), ("la case&nbsp;?", None)]),
 ("Quelle case ? Je choisis, et je paie.", [("<em>Quelle case&nbsp;?</em>", None), ("Je choisis,", None), ("et je paie.", None)]),
 ("Juste au-dessus de Payer. La case code promo.", [("Juste au-dessus", None), ("de <em>Payer.</em>", None), ("La case", None), ("<i>code&nbsp;promo.</i>", None)]),
 ("Elle était là depuis le début ?!", [("Elle était là", None), ("<em>depuis le début&nbsp;?!</em>", None)]),
 ("Code promo Hacou, huit cent quarante-six. Deux lettres O. Appliquer.", [("<i>code&nbsp;promo</i>", "Code promo Hacou,"), (CODE, "huit cent quarante-six."), ("<em>Deux lettres O,</em>", None), ("appliquer.", None)]),
 ("Oh, la ligne moins quatorze pour cent !", [("Oh, la ligne", None), ("<em>-14&nbsp;%&nbsp;!</em>", "moins quatorze pour cent !")]),
 ("Et tu vérifies qu'elle est là avant de payer.", [("Et tu vérifies", None), ("qu'elle est là", None), ("<em>avant de payer.</em>", None)]),
 ("Moins quatorze pour cent, selon les conditions de l'appli. Envoie-la à celui qui ne l'a jamais vue.", [("<em>-14&nbsp;%</em>,", "Moins quatorze pour cent,"), ("selon les conditions", None), ("de l'appli.", None), ("Envoie-la à celui", None), ("qui ne l'a <em>jamais vue.</em>", None)]),
]
SPLITS = [(0.2, 5.569), (5.869, 7.526), (7.806, 9.512), (9.812, 12.237), (12.497, 13.629), (13.929, 17.764), (18.044, 19.741), (20.001, 21.808), (22.108, 25.843)]
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'cool', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'shock', 'P': 'idle', 'shot': 'M'},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P'},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'head', 'shot': 'P'},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'cool', 'shot': 'P'},
 {'who': 'M', 'M': 'hip', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'talk', 'shot': 'wide', 'lbl': False},
]
BC = '#5b2a86'  # encre violette (texte blanc lisible)
AB = '#d7f59a'  # vert pomme clair
AO = '#7cc243'  # vert pomme soutenu
JS = duo2d_js(DUO_LINES, p_bun=True, cap=BC)

CSS = '''
#bgtex{background:linear-gradient(rgba(91,42,134,.08) 2px,transparent 2px) 0 0/100% 64px,#fbf8f3}
#sub{left:90px;width:900px;font-size:68px}
#sub em{background:''' + BC + ''';color:#fff}
#sub i{background:''' + AB + '''}
#sub u{display:inline-block;text-decoration:none;background:#fff;color:#111;-webkit-text-stroke:0;padding:0 16px 4px;border-radius:14px;border:6px solid #111;box-shadow:5px 6px 0 #111;font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:4px;text-transform:none}
.hook{left:40px;width:1000px;font-size:58px;top:190px}
.hook em{color:''' + BC + '''}
.lbl{color:''' + BC + '''}
.tag.green{background:''' + AO + ''';color:#111}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:''' + AB + ''';color:#111;border:6px solid #111;border-radius:26px;box-shadow:8px 9px 0 #111;padding:10px 36px 12px;white-space:nowrap}
.code .lab{font:900 30px 'Arial Black',Inter,sans-serif;letter-spacing:3px}
.code .c{font:900 84px 'Arial Black',Inter,sans-serif;letter-spacing:8px;line-height:1.1}
.code .c b{text-decoration:underline;text-decoration-color:''' + BC + ''';text-decoration-thickness:8px;text-underline-offset:10px}
.bil{position:absolute;padding:22px 34px 24px;border-radius:30px;background:#fff;border:7px solid #111;box-shadow:9px 11px 0 #111;white-space:nowrap;text-align:center}
.bil .t{font:900 44px 'Arial Black',Inter,sans-serif;color:''' + BC + ''';letter-spacing:2px}
.bil .r{margin-top:10px;font:800 44px Inter,sans-serif;color:#111}
.bil .r b{display:inline-block;min-width:70px;margin-left:10px;padding:0 14px;border:5px solid #111;border-radius:12px;background:#ffd9de;color:#e63946;font:900 52px 'Arial Black',Inter}
.cf{position:absolute;width:18px;height:30px;border:3px solid #111;border-radius:4px}
.mini{position:absolute;padding:8px 22px;border:5px solid #111;border-radius:16px;background:#fff;color:#111;font:900 38px Inter,sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.step{position:absolute;padding:10px 26px;border:5px solid #111;border-radius:18px;background:#fff;font:900 52px Inter,'Arial Black',sans-serif;color:#111;white-space:nowrap;box-shadow:6px 7px 0 #111}
.step b{display:inline-block;width:62px;height:62px;line-height:62px;border-radius:50%;background:''' + BC + ''';color:#fff;text-align:center;margin-right:14px;font-size:40px}
.tel{position:absolute;width:560px;padding:28px 30px 30px;border-radius:44px;background:#fff;border:7px solid #111;box-shadow:10px 12px 0 #111;white-space:nowrap}
.tel .hd{font:900 40px 'Arial Black',Inter,sans-serif;color:''' + BC + ''';margin-bottom:16px}
.tel .gl{height:26px;border-radius:13px;background:#e4e0d8;margin:12px 0}
.tel .gl.s{width:60%}
.tel .lb{margin-top:20px;font:900 30px Inter;letter-spacing:2px;color:#111}
.tel .fd{margin-top:8px;height:86px;border:5px solid #111;border-radius:16px;background:#fff;display:flex;align-items:center;padding:0 20px;font:700 34px Inter;color:#b9b4aa}
.tel .btn{margin-top:22px;height:92px;line-height:92px;border-radius:46px;background:#111;color:#fff;text-align:center;font:900 46px Inter}
.ring{position:absolute;border:8px solid #e63946;border-radius:50%}
.arw{position:absolute;font:700 46px 'Comic Relief','Comic Sans MS',cursive;color:#e63946;white-space:nowrap}
.endc{top:200px;left:95px;width:820px}
.endc .k{color:''' + BC + '''}
.endc .c{font-family:'Arial Black',Inter,sans-serif;font-weight:900;letter-spacing:6px;font-size:112px;background:''' + AB + '''}
.endc .nt{margin-top:12px;font:700 32px 'Comic Relief','Comic Sans MS',cursive;color:''' + BC + '''}
'''


def code(top, g=None, fx='pop', oo=False):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    c = 'HAC<b>OO</b>846' if oo else 'HACOO846'
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">CODE PROMO :</div><div class="c">{c}</div></div></div>'


CONF = ''.join(f'<span class="cf" style="left:{x}px;top:{y}px;background:{c};transform:rotate({r}deg)"></span>'
               for x, y, c, r in ((-40, -30, AO, -20), (430, -40, BC, 25), (-30, 120, '#ffd43b', 15), (450, 110, AO, -30), (200, -55, '#ff8fab', 40)))

BODY = duo2d_body('le malin', 'la pigeonne') + '''
  <div class="scene" data-s="0"><div class="hook">Un an de commandes…<br><em>sans voir cette case</em></div>''' + code(340) + '''
   <div class="bil" style="left:300px;top:565px" data-g="0.3" data-fx="stamp">''' + CONF + '''<div class="t">BILAN 2026</div><div class="r">codes utilisés :<b>0</b></div></div></div>
''' + anc('M', '<div class="bub" style="left:-90px;top:-240px" data-g="1.0" data-fx="stamp">?!</div>', '1') + '''
''' + anc('P', '<div class="tag" style="left:-230px;top:-170px;transform:rotate(-3deg)" data-g="2.1" data-fx="stamp">je choisis → je paie</div>', '2') + '''
  <div class="scene" data-s="3" data-in="pop">
   <div class="tel" style="left:250px;top:170px" data-g="3.0" data-fx="up"><div class="hd">Ma commande</div>
    <div class="gl"></div><div class="gl s"></div><div class="gl"></div>
    <div class="lb">CODE PROMO</div><div class="fd">saisis ton code</div><div class="btn">Payer</div></div>
   <div class="ring" style="left:215px;top:392px;width:650px;height:160px" data-g="3.2" data-fx="pop"></div>
   <div class="arw" style="left:250px;top:690px;transform:rotate(-2deg)" data-g="3.3" data-fx="pop">la case, juste au-dessus de Payer</div></div>
''' + anc('P', '<div class="tag" style="left:-250px;top:-170px;transform:rotate(3deg);background:#e63946;color:#fff" data-g="4.1" data-fx="stamp">elle était là&nbsp;?!</div>', '4') + '''
  <div class="scene" data-s="5" data-in="pop">
   <div class="step" style="left:190px;top:180px;transform:rotate(-2deg)" data-g="5.0" data-fx="stamp"><b>1</b>la case code promo</div>
''' + code(300, '5.1', 'stamp', oo=True) + '''
   <div class="mini" style="left:560px;top:540px;transform:rotate(2deg);background:''' + BC + ''';color:#fff" data-g="5.3" data-fx="pop">deux lettres O</div>
   <div class="step" style="left:110px;top:560px;transform:rotate(2deg)" data-g="5.4" data-fx="stamp"><b>2</b>Appliquer</div></div>
''' + anc('P', '<div class="tag green" style="left:-230px;top:-160px" data-g="6.1" data-fx="stamp" data-slow="6.1">✔ Code promo : -14 %</div>', '6') + '''
  <div class="scene" data-s="7" data-in="pop">
   <div class="step" style="left:150px;top:200px;transform:rotate(-2deg)" data-g="7.0" data-fx="stamp"><b>3</b>la ligne -14 % est là&nbsp;?</div>
   <div class="step" style="left:300px;top:340px;transform:rotate(2deg)" data-g="7.3" data-fx="stamp"><b>4</b>seulement là&nbsp;: Payer</div></div>
  <div class="scene" data-s="8" data-in="pop" style="z-index:7">
   <div class="endc" data-g="8.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="8.1" data-fx="pop">liens des articles tendance en bio</div><div class="nt" data-g="8.2" data-fx="pop">2027 : le code à chaque commande</div>
    <div class="x">La case juste au-dessus de Payer · vérifie la ligne -14 %<br>Offre soumise aux conditions de l'appli</div></div>
  </div>
'''
