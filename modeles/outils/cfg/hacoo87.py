import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo import *
# Hacoo, 11/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style D « Duo 3D »,
# sol brun chocolat, accent orange clémentine. Sujet R retours (fiche « Vidéo 2 » du brief du 11/12, SANS la scène
# « des utilisateurs racontent / compte bloqué » jugée ROUGE par le contrôle conformité du 03/12 et du 07/12) :
# « Il demande un remboursement… à chaque fois » -> renvoyer = des jours d'attente, les retours suivent les conditions de l'appli
# -> celui-là : seconde main ou l'offrir -> la prochaine fois : guide des tailles, avis avec photos, code avant de valider
# -> la ligne -14 % -> « envoie la vidéo à celui qui renvoie tout ».
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : le malin (M) = cosmo (xai), le pigeon (P) = Mathieu (inworld), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences internes plafonnés à 0,14 s, atempo 1.15 (cosmo) / 1.12 (Mathieu), -19 LUFS, 0,2 s au début et 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo87'
TITLE = 'Duo 3D il renvoie tout clementine'
HEAD = THREE
CODE = '<u>HACOO846</u>'
LINES = [
 ("Sur l'appli Hacou, code promo Hacou, huit cent quarante-six… mais pas ma taille. Remboursement, comme d'hab !", [("Sur l'appli,", "Sur l'appli Hacou,"), ("<i>code promo</i>", "code promo Hacou,"), (CODE, "huit cent quarante-six…"), ("mais <em>pas ma taille.</em>", None), ("<em>Remboursement,</em>", None), ("comme d'hab&nbsp;!", None)]),
 ("Comme d'hab ? Attends.", [("Comme d'hab&nbsp;?", None), ("<em>Attends.</em>", None)]),
 ("Renvoyer à chaque fois ? Des jours d'attente. Et les retours, c'est selon les conditions de l'appli.", [("Renvoyer", None), ("<em>à chaque fois&nbsp;?</em>", None), ("Des jours d'attente.", None), ("Et les retours,", None), ("c'est selon les conditions", None), ("de l'appli.", None)]),
 ("Ah… Et je fais quoi, moi ?", [("Ah…", None), ("Et je fais quoi,", None), ("<em>moi&nbsp;?</em>", None)]),
 ("Celui-là, tu le revends en seconde main. Ou tu l'offres.", [("Celui-là,", None), ("tu le revends", None), ("en <em>seconde&nbsp;main.</em>", None), ("Ou tu <em>l'offres.</em>", None)]),
 ("La prochaine fois : guide des tailles, avis avec photos, et le code promo Hacou, huit cent quarante-six, avant de valider.", [("La prochaine fois&nbsp;:", None), ("guide des tailles,", None), ("avis avec photos,", None), ("et le <i>code promo</i>", "et le code promo Hacou,"), (CODE, "huit cent quarante-six,"), ("<em>avant de valider.</em>", None)]),
 ("Moins quatorze pour cent, la ligne est là !", [("<em>-14&nbsp;%</em>", "Moins quatorze pour cent,"), ("la ligne", None), ("est là&nbsp;!", None)]),
 ("Selon les conditions de l'appli. Envoie la vidéo à celui qui renvoie tout !", [("Selon les conditions", None), ("de l'appli.", None), ("<em>Envoie la vidéo</em>", None), ("à celui qui", None), ("<em>renvoie&nbsp;tout&nbsp;!</em>", None)]),
]
SPLITS = [(0.2, 5.162), (5.462, 6.364), (6.664, 10.489), (10.789, 12.05), (12.35, 14.741), (15.041, 20.969), (21.269, 22.929), (23.229, 26.236)]
MINLEN = 0.9
GAP = 0.12
TAIL = 2.6
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'wide'},
 {'who': 'M', 'M': 'shock', 'P': 'idle', 'shot': 'M'},
 {'who': 'M', 'M': 'head', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'think', 'shot': 'P'},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'M'},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'hip', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'cool', 'P': 'head', 'shot': 'wide', 'lbl': False},
]
JS = duo_js(DUO_LINES, bg=0x2a1a12)

OR = '#ff8a1f'
CSS = '''
#sub{font-size:78px;left:60px;width:960px}
#sub i{text-transform:none;color:#ffb066}
#sub em,.hook em{background:#ff8a1f;color:#111}
#sub u{display:inline-block;text-decoration:none;background:#fff;color:#111;-webkit-text-stroke:0;padding:0 18px 4px;border-radius:14px;border:6px solid #111;box-shadow:0 8px 0 rgba(0,0,0,.45);font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:4px}
.hook{top:100px;font-size:72px;left:70px;width:940px;line-height:1.22}
#bgtex,#stage,html,body{background:#2a1a12}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:#fff;color:#111;border:7px solid #111;border-radius:28px;box-shadow:0 14px 0 rgba(0,0,0,.4);padding:14px 40px 18px;white-space:nowrap}
.code .lab{font:900 34px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#111}
.code .c{font:900 92px Inter,'Arial Black',sans-serif;letter-spacing:8px;line-height:1.1;color:#111}
.code .c .ring{display:inline-block;border:7px solid #ff8a1f;border-radius:50%;padding:0 4px;margin:0 -2px}
.mini{position:absolute;padding:8px 22px;border-radius:16px;background:#fff;color:#111;font:900 42px 'Inter',sans-serif;box-shadow:0 8px 0 rgba(0,0,0,.35);white-space:nowrap}
.ok2{position:absolute;padding:10px 28px;border-radius:40px;background:#22c55e;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.ko2{position:absolute;padding:10px 28px;border-radius:40px;background:#e5322d;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.scr{position:absolute;width:560px;border-radius:44px;background:#111827;border:8px solid #2b3446;box-shadow:0 20px 70px rgba(0,0,0,.6);padding:30px 28px;text-align:left;white-space:nowrap}
.scr .h{font:900 30px Inter,sans-serif;color:#fff;letter-spacing:1px;margin-bottom:16px}
.scr .r{height:62px;border-radius:14px;background:#263043;margin-bottom:12px}
.scr .lab{font:800 24px Inter,sans-serif;letter-spacing:3px;color:#9ca3af;margin:6px 0 8px}
.scr .f{height:96px;border-radius:18px;background:#fff;border:6px solid #ff8a1f;display:flex;align-items:center;padding:0 22px;font:900 58px Inter,'Arial Black',sans-serif;color:#111;letter-spacing:4px}
.scr .ln{margin-top:14px;padding:10px 16px;border-radius:14px;background:#dcfce7;color:#166534;font:900 34px Inter,sans-serif}
.scr .pay{margin-top:14px;height:74px;border-radius:40px;background:#3a4256;color:#cbd5e1;font:900 34px Inter,sans-serif;display:flex;align-items:center;justify-content:center}
.endc .c{font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:6px;font-size:118px;color:#111}
.endc .k{color:#ff8a1f}
'''


def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c">{inner}</div></div></div>'



def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c">{inner}</div></div></div>'



BODY = duo_body('LE MALIN', 'LE PIGEON') + """
  <div class="scene" data-s="0"><div class="hook">Il demande un<br><em>remboursement…</em><br>à chaque fois</div>""" + code(385) + """</div>
""" + anc('M', '<div class="bub" style="left:-95px;top:-230px" data-g="1.0" data-fx="stamp">?!</div>', '1') + """
  <div class="scene" data-s="2" data-in="pop">
   <div class="ko2" style="left:120px;top:250px;transform:rotate(-4deg)" data-g="2.0" data-fx="stamp">✖ renvoyer à chaque fois</div>
   <div class="mini" style="left:300px;top:390px;transform:rotate(3deg)" data-g="2.2" data-fx="pop">des jours d'attente</div>
   <div class="mini" style="left:150px;top:500px;transform:rotate(-2deg)" data-g="2.3" data-fx="pop">retours : selon les conditions de l'appli</div></div>
""" + anc('P', '<div class="bub" style="left:-95px;top:-230px" data-g="3.0" data-fx="stamp">?</div>', '3') + """
  <div class="scene" data-s="4" data-in="pop">
   <div class="ok2" style="left:200px;top:250px;transform:rotate(-3deg)" data-g="4.2" data-fx="stamp">✔ seconde main</div>
   <div class="ok2" style="left:380px;top:380px;transform:rotate(3deg)" data-g="4.3" data-fx="stamp">✔ ou l'offrir</div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="ok2" style="left:110px;top:200px;transform:rotate(-3deg)" data-g="5.1" data-fx="stamp">✔ guide des tailles</div>
   <div class="ok2" style="left:420px;top:320px;transform:rotate(2deg)" data-g="5.2" data-fx="stamp">✔ avis avec photos</div>""" + code(450, g='5.3', fx='stamp') + """</div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="scr" style="left:260px;top:70px" data-g="6.0" data-fx="up"><div class="h">Ma commande</div><div class="r"></div>
    <div class="lab">CODE PROMO</div><div class="f">HACOO846</div><div class="ln" data-g="6.0" data-fx="stamp" data-slow="6.0">✔ Code promo : -14 %</div><div class="pay" style="background:#22c55e;color:#fff">Valider</div></div></div>
  <div class="scene" data-s="7" data-in="pop" style="z-index:7">
   <div class="endc" data-g="7.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="7.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Envoie-la à celui qui renvoie tout ↗<br>Offre soumise aux conditions de l'appli</div></div>
  </div>
"""
