import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo import *
# Hacoo, 18/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style D « Duo 3D »,
# sol bleu ardoise, accent jaune moutarde. Fiche « Vidéo 2 » du brief du 18/12, sans sujet R :
# « Il croit au code miracle… regarde la ligne » -> une promesse n'est pas une preuve, la preuve c'est la ligne avant de payer
# -> case code promo, HACOO846 deux lettres O, appliquer -> la ligne -14 % -> « pas de ligne, pas de réduction ».
# Aucun autre pourcentage ni montant, aucun autre code, aucun compte visé, rien d'« arnaque » affirmé.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : le malin (M) = cosmo (xai), le pigeon (P) = Louis (smallest), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences internes plafonnés à 0,16 s, atempo 1.1 (cosmo) / 1.05-1.08 (Louis), -19 LUFS, 0,2 s au début et 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo97'
TITLE = 'Duo 3D code miracle moutarde'
HEAD = THREE
CODE = '<u>HACOO846</u>'
LINES = [
 ("Sur l'appli Hacou, code promo Hacou, huit cent quarante-six ? Non merci, moi, j'ai un code miracle !", [("Sur l'appli,", "Sur l'appli Hacou,"), ("<i>code promo</i>", "code promo Hacou,"), (CODE, "huit cent quarante-six ?"), ("Non merci,", None), ("moi, j'ai un", None), ("<em>code miracle&nbsp;!</em>", None)]),
 ("Un code miracle ? Attends. Tu as vu la ligne de réduction ?", [("Un code miracle&nbsp;?", None), ("<em>Attends.</em>", None), ("Tu as vu", None), ("<em>la ligne&nbsp;?</em>", "la ligne de réduction ?")]),
 ("Quelle ligne ? On m'a dit que c'était énorme !", [("Quelle ligne&nbsp;?", None), ("On m'a dit que", None), ("c'était <em>énorme&nbsp;!</em>", None)]),
 ("Une promesse, c'est pas une preuve. La preuve, c'est la ligne, avant de payer.", [("Une promesse,", None), ("<em>c'est pas une preuve.</em>", None), ("La preuve,", None), ("c'est la ligne,", None), ("<em>avant de payer.</em>", None)]),
 ("Et là… il n'y a rien du tout.", [("Et là…", None), ("il n'y a", None), ("<em>rien du tout.</em>", None)]),
 ("Alors mets le code promo Hacou, huit cent quarante-six. Deux lettres O, et appliquer.", [("Alors mets le", None), ("<i>code promo</i>", "code promo Hacou,"), (CODE, "huit cent quarante-six."), ("<em>Deux lettres O,</em>", None), ("et appliquer.", None)]),
 ("J'ai moins quatorze pour cent, la ligne est là !", [("J'ai <em>-14&nbsp;%</em>,", "J'ai moins quatorze pour cent,"), ("la ligne", None), ("est là&nbsp;!", None)]),
 ("Selon les conditions de l'appli. Ce qui compte, c'est ce qui s'affiche.", [("Selon les conditions", None), ("de l'appli.", None), ("Ce qui compte,", None), ("<em>c'est ce qui s'affiche.</em>", None)]),
 ("Pas de ligne, pas de réduction. Enregistre la vidéo !", [("<em>Pas de ligne,</em>", None), ("pas de réduction.", None), ("Enregistre la vidéo&nbsp;!", None)]),
]
SPLITS = [(0.2, 5.526), (5.826, 8.403), (8.703, 10.624), (10.924, 14.224), (14.524, 16.048), (16.348, 20.743), (21.043, 22.812), (23.112, 26.147), (26.447, 29.075)]
MINLEN = 0.9
GAP = 0.12
TAIL = 2.6
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'hip', 'shot': 'wide'},
 {'who': 'M', 'M': 'shock', 'P': 'idle', 'shot': 'M'},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P'},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'head', 'shot': 'P', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'cool', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'cool', 'P': 'idle', 'shot': 'M'},
 {'who': 'M', 'M': 'cool', 'P': 'hip', 'shot': 'wide', 'lbl': False},
]
JS = duo_js(DUO_LINES, bg=0x2b3440)

OR = '#e3a72f'
CSS = '''
#sub{font-size:78px;left:60px;width:960px}
#sub i{text-transform:none;color:#f5cf6b}
#sub em,.hook em{background:#e3a72f;color:#111}
#sub u{display:inline-block;text-decoration:none;background:#fff;color:#111;-webkit-text-stroke:0;padding:0 18px 4px;border-radius:14px;border:6px solid #111;box-shadow:0 8px 0 rgba(0,0,0,.45);font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:4px}
.hook{top:100px;font-size:72px;left:70px;width:940px;line-height:1.22}
#bgtex,#stage,html,body{background:#2b3440}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:#fff;color:#111;border:7px solid #111;border-radius:28px;box-shadow:0 14px 0 rgba(0,0,0,.4);padding:14px 40px 18px;white-space:nowrap}
.code .lab{font:900 34px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#111}
.code .c{font:900 92px Inter,'Arial Black',sans-serif;letter-spacing:8px;line-height:1.1;color:#111}
.code .c .ring{display:inline-block;border:7px solid #e3a72f;border-radius:50%;padding:0 4px;margin:0 -2px}
.mini{position:absolute;padding:8px 22px;border-radius:16px;background:#fff;color:#111;font:900 42px 'Inter',sans-serif;box-shadow:0 8px 0 rgba(0,0,0,.35);white-space:nowrap}
.ok2{position:absolute;padding:10px 28px;border-radius:40px;background:#22c55e;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.ko2{position:absolute;padding:10px 28px;border-radius:40px;background:#e5322d;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.scr{position:absolute;width:560px;border-radius:44px;background:#111827;border:8px solid #2b3446;box-shadow:0 20px 70px rgba(0,0,0,.6);padding:30px 28px;text-align:left;white-space:nowrap}
.scr .h{font:900 30px Inter,sans-serif;color:#fff;letter-spacing:1px;margin-bottom:16px}
.scr .r{height:62px;border-radius:14px;background:#263043;margin-bottom:12px}
.scr .lab{font:800 24px Inter,sans-serif;letter-spacing:3px;color:#9ca3af;margin:6px 0 8px}
.scr .f{height:96px;border-radius:18px;background:#fff;border:6px solid #e3a72f;display:flex;align-items:center;padding:0 22px;font:900 58px Inter,'Arial Black',sans-serif;color:#111;letter-spacing:4px}
.scr .ln{margin-top:14px;padding:10px 16px;border-radius:14px;background:#dcfce7;color:#166534;font:900 34px Inter,sans-serif}
.scr .pay{margin-top:14px;height:74px;border-radius:40px;background:#3a4256;color:#cbd5e1;font:900 34px Inter,sans-serif;display:flex;align-items:center;justify-content:center}
.endc .c{font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:6px;font-size:118px;color:#111}
.endc .k{color:#e3a72f}
.scr .emp{margin-top:14px;padding:16px;border-radius:14px;border:5px dashed #e3a72f;color:#e3a72f;font:900 34px Inter,sans-serif;text-align:center}
'''

def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c">{inner}</div></div></div>'


O = '<span class="ring">O</span>'
BODY = duo_body('LE MALIN', 'LE PIGEON') + """
  <div class="scene" data-s="0"><div class="hook">Il croit au<br><em>code miracle…</em><br>regarde la ligne</div>""" + code(385) + """</div>
  <div class="scene" data-s="0" data-in="pop"><div class="mini" style="left:70px;top:760px;transform:rotate(-5deg)" data-g="0.5" data-fx="stamp">✨ code miracle ✨</div></div>
""" + anc('P', '<div class="bub" style="left:-95px;top:-230px" data-g="1.0" data-fx="stamp">?!</div>', '1') + """
""" + anc('P', '<div class="mini" style="left:-150px;top:-150px;transform:rotate(3deg)" data-g="2.4" data-fx="pop">« énorme » ?</div>', '2') + """
  <div class="scene" data-s="3" data-in="pop">
   <div class="ko2" style="left:110px;top:200px;transform:rotate(-4deg)" data-g="3.0" data-fx="stamp">✖ une promesse</div>
   <div class="ok2" style="left:330px;top:320px;transform:rotate(3deg)" data-g="3.4" data-fx="stamp">✔ la preuve : la ligne</div>
   <div class="mini" style="left:300px;top:450px;transform:rotate(-2deg)" data-g="3.7" data-fx="pop">avant de payer</div></div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="scr" style="left:260px;top:90px" data-g="4.0" data-fx="up"><div class="h">Ma commande</div><div class="r"></div><div class="r" style="width:70%"></div>
    <div class="lab">CODE PROMO</div><div class="f" style="border-color:#4b5563"></div><div class="emp">ligne de réduction ?</div></div></div>
  <div class="scene" data-s="5" data-in="pop">""" + code(230, inner='HAC' + O + O + '846', g='5.1', fx='stamp') + """
   <div class="mini" style="left:330px;top:480px;transform:rotate(-2deg)" data-g="5.5" data-fx="pop">deux lettres O</div>
   <div class="ok2" style="left:380px;top:580px;transform:rotate(2deg)" data-g="5.8" data-fx="stamp">✔ appliquer</div></div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="scr" style="left:260px;top:70px" data-g="6.0" data-fx="up"><div class="h">Ma commande</div><div class="r"></div>
    <div class="lab">CODE PROMO</div><div class="f">HACOO846</div><div class="ln" data-g="6.0" data-fx="stamp" data-slow="6.0">✔ Code promo : -14 %</div><div class="pay" style="background:#22c55e;color:#fff">Valider</div></div></div>
  <div class="scene" data-s="7" data-in="pop">
   <div class="ok2" style="left:150px;top:230px;transform:rotate(-3deg)" data-g="7.0" data-fx="stamp">✔ ce qui s'affiche</div>
   <div class="mini" style="left:180px;top:360px;transform:rotate(2deg)" data-g="7.1" data-fx="pop">selon les conditions de l'appli</div></div>
  <div class="scene" data-s="8" data-in="pop" style="z-index:7">
   <div class="endc" data-g="8.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="8.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Pas de ligne ? Pas de réduction. Enregistre-la ↗<br>Offre soumise aux conditions de l'appli</div></div>
  </div>
"""
