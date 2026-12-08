import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
# Hacoo, 08/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style D2 « Duo dessiné »,
# accent bleu canard, la pigeonne (p_bun=True). Sujet : « Elle a tapé le code… mais pas appliqué » : elle tape le code promo
# et rien ne se passe -> il faut appuyer sur Appliquer -> taper, appliquer, confirmer -> vérifier que la ligne -14 % apparaît
# avant de payer (pas de ligne = on ne valide pas) -> fin « enregistre / liens en bio ». Sans sujet R.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : la pigeonne (P) = Soleil (azure, fr-FR-Soleil:MAI-Voice-2.1), le malin (M) = cosmo (xai) ; speed 1.1 / 1.08,
# une synthèse par réplique, réplique 1 refaite une fois (code mal reconnu) ; silences internes plafonnés à 0,16 s,
# atempo 1.12 (Soleil) / 1.08 (cosmo), -19 LUFS, 0,2 s au début et 0,35 s entre les répliques (SPLITS).
NAME = 'hacoo82'
TITLE = 'Duo dessine tape mais pas applique bleu canard'
TAIL = 2.8
CODE = '<u>HACOO846</u>'
LINES = [
 ("Attends… sur l'appli Hacou, j'ai tapé le code promo Hacou, huit cent quarante-six… et rien ?", [("<em>Attends…</em>", None), ("sur l'appli,", "sur l'appli Hacou,"), ("j'ai tapé le <i>code&nbsp;promo</i>", "j'ai tapé le code promo Hacou,"), (CODE, "huit cent quarante-six…"), ("et <em>rien&nbsp;?</em>", None)]),
 ("Tapé, d'accord. Mais t'as appuyé sur appliquer ?", [("Tapé, d'accord.", None), ("Mais t'as appuyé", None), ("sur <em>appliquer&nbsp;?</em>", None)]),
 ("Appliquer ? Je croyais que c'était automatique.", [("Appliquer&nbsp;?", None), ("Je croyais que", None), ("c'était <em>automatique.</em>", None)]),
 ("Non. Tu tapes, tu appliques, et tu confirmes.", [("<em>Non.</em>", None), ("Tu tapes,", None), ("tu <i>appliques,</i>", None), ("et tu <em>confirmes.</em>", None)]),
 ("Et comment je sais que ça marche ?", [("Et comment je sais", None), ("que ça <em>marche&nbsp;?</em>", None)]),
 ("Avant de payer, une ligne moins quatorze pour cent doit apparaître. Pas de ligne ? Tu ne valides pas.", [("Avant de payer,", None), ("une ligne <em>-14&nbsp;%</em>", "une ligne moins quatorze pour cent"), ("doit apparaître.", None), ("Pas de ligne&nbsp;?", None), ("Tu <em>ne&nbsp;valides&nbsp;pas.</em>", None)]),
 ("Elle est là ! Moins quatorze pour cent sur ma commande !", [("Elle est <em>là&nbsp;!</em>", None), ("<em>-14&nbsp;%</em>", "Moins quatorze pour cent"), ("sur ma commande&nbsp;!", None)]),
 ("Code promo Hacou huit cent quarante-six, selon les conditions de l'appli. Enregistre la vidéo.", [("<i>Code promo</i>", "Code promo Hacou"), (CODE, "huit cent quarante-six,"), ("selon les conditions", None), ("de l'appli.", None), ("<em>Enregistre</em> la vidéo.", None)]),
]
SPLITS = [(0.2, 5.192), (5.542, 7.665), (8.015, 9.826), (10.176, 12.373), (12.723, 13.702), (14.052, 18.28), (18.63, 20.784), (21.134, 25.798)]
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'M'},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P', 'lbl': False},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'shock', 'shot': 'P'},
 {'who': 'M', 'M': 'head', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'hip', 'shot': 'P'},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'wide', 'lbl': False},
]
BC = '#0e7c86'  # bleu canard
JS = duo2d_js(DUO_LINES, p_bun=True, cap=BC)

CSS = '''
#sub{left:90px;width:900px;font-size:68px}
#sub em{background:''' + BC + ''';color:#fff}
#sub u{display:inline-block;text-decoration:none;background:#fff;color:#111;-webkit-text-stroke:0;padding:0 16px 4px;border-radius:14px;border:6px solid #111;box-shadow:5px 6px 0 #111;font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:4px;text-transform:none}
.hook{left:70px;width:940px;font-size:70px;top:200px}
.hook em{color:''' + BC + '''}
.hook mark{background:#cdeef0}
.lbl{color:''' + BC + '''}
.tag.bc{background:''' + BC + ''';color:#fff}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:#ffe14d;color:#111;border:6px solid #111;border-radius:26px;box-shadow:8px 9px 0 #111;padding:10px 36px 12px;white-space:nowrap}
.code .lab{font:900 30px Inter,'Arial Black',sans-serif;letter-spacing:3px}
.code .c{font:900 84px Inter,'Arial Black',sans-serif;letter-spacing:8px;line-height:1.1}
.phone .f{font:900 60px Inter,'Arial Black',sans-serif;letter-spacing:5px}
.phone .t{color:''' + BC + '''}
.phone .btn{margin-top:14px;height:74px;border-radius:40px;border:5px solid #111;display:flex;align-items:center;justify-content:center;font:900 36px Inter,sans-serif;background:#e9e6df;color:#777}
.phone .btn.on{background:''' + BC + ''';color:#fff}
.phone .ln{margin-top:14px;padding:10px 16px;border-radius:14px;background:#dcfce7;color:#166534;font:900 36px Inter,sans-serif;border:4px solid #166534}
.step{position:absolute;padding:10px 26px;border:5px solid #111;border-radius:18px;background:#fff;font:900 52px Inter,'Arial Black',sans-serif;color:#111;white-space:nowrap;box-shadow:6px 7px 0 #111}
.step b{display:inline-block;width:62px;height:62px;line-height:62px;border-radius:50%;background:''' + BC + ''';color:#fff;text-align:center;margin-right:14px;font-size:40px}
.mini{position:absolute;padding:8px 22px;border:5px solid #111;border-radius:16px;background:#fff;color:#111;font:900 38px Inter,sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.endc{top:200px;left:95px;width:820px}
.endc .k{color:''' + BC + '''}
.endc .c{font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:6px;font-size:112px}
.endc .nt{margin-top:12px;font:700 32px 'Comic Relief','Comic Sans MS',cursive;color:''' + BC + '''}
'''


def code(top, g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">CODE PROMO :</div><div class="c">HACOO846</div></div></div>'


BODY = duo2d_body('le malin', 'la pigeonne') + '''
  <div class="scene" data-s="0"><div class="hook">Elle a tapé le code…<br><em>mais pas appliqué</em></div>''' + code(400) + '''</div>
''' + anc('M', '<div class="tag bc" style="left:-170px;top:-150px" data-g="1.2" data-fx="stamp">APPLIQUER ?</div>', '1') + '''
  <div class="scene" data-s="2" data-in="pop">
   <div class="phone" style="left:280px;top:200px" data-g="2.0" data-fx="up"><div class="t">CODE PROMO</div>
    <div class="f">HACOO846</div><div class="btn">Appliquer</div></div>
   <div class="tag red" style="left:330px;top:515px;transform:rotate(-4deg)" data-g="2.2" data-fx="stamp">✖ rien ne change</div></div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="step" style="left:150px;top:220px;transform:rotate(-3deg)" data-g="3.1" data-fx="stamp"><b>1</b>tape</div>
   <div class="step" style="left:350px;top:360px;transform:rotate(2deg)" data-g="3.2" data-fx="stamp"><b>2</b>applique</div>
   <div class="step" style="left:250px;top:500px;transform:rotate(-2deg)" data-g="3.3" data-fx="stamp"><b>3</b>confirme ✓</div></div>
''' + anc('P', '<div class="bub" style="left:-90px;top:-230px" data-g="4.1" data-fx="stamp">?!</div>', '4') + '''
  <div class="scene" data-s="5" data-in="pop">
   <div class="phone" style="left:280px;top:150px" data-g="5.0" data-fx="up"><div class="t">CODE PROMO</div>
    <div class="f">HACOO846</div><div class="btn on">Appliqué ✓</div><div class="ln" data-g="5.1" data-fx="stamp" data-slow="5.1">✔ Code promo : -14 %</div></div>
   <div class="mini" style="left:250px;top:640px;transform:rotate(-3deg);background:#e63946;color:#fff" data-g="5.3" data-fx="pop">pas de ligne = tu ne valides pas</div></div>
''' + anc('P', '<div class="tag green" style="left:-150px;top:-150px" data-g="6.1" data-fx="stamp">-14 % ✓</div>', '6') + '''
  <div class="scene" data-s="7" data-in="pop" style="z-index:7">
   <div class="endc" data-g="7.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="7.1" data-fx="pop">liens des articles tendance en bio</div><div class="nt" data-g="7.2" data-fx="pop">enregistre la vidéo</div>
    <div class="x">Tape · applique · confirme · vérifie la ligne -14 %<br>Offre soumise aux conditions de l'appli</div></div>
  </div>
'''
