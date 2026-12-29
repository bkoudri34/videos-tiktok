import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo import *
# Hacoo, 29/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style D « Duo 3D »,
# sol gris anthracite, accent rose framboise. Fiche de réserve « Vidéo 3 » du brief du 28/12, sujet R retours :
# « Il commande 3 tailles “pour renvoyer les autres” » -> guide des tailles + avis avec photos -> une seule taille, zéro retour à faire
# -> code HACOO846 deux lettres O, appliquer -> ligne -14 % selon les conditions de l'appli. Sans témoignage, sans « compte bloqué »,
# jamais « retour interdit / risqué » (seulement du temps perdu), aucun délai, frais ni chiffre de taille.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : le malin (M) = cosmo (xai), le pigeon (P) = Mathieu (inworld), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences de bord coupés, atempo 1.065, -19 LUFS, 0,2 s au début et 0,22 à 0,3 s entre les répliques (SPLITS).
# Réplique « Les avis avec photos ? » de la fiche retirée (durée).
NAME = 'hacoo112'
TITLE = 'Duo 3D trois tailles anthracite framboise'
HEAD = THREE
CODE = '<u>HACOO846</u>'
LINES = [
 ("Code promo Hacou, huit cent quarante-six, sur l'appli Hacou : je prends le sweat en trois tailles, et j'en renvoie deux !", [("<i>Code promo</i>", "Code promo Hacou,"), (CODE, "huit cent quarante-six,"), ("sur l'appli&nbsp;:", "sur l'appli Hacou :"), ("je prends le sweat", None), ("en <em>trois tailles,</em>", None), ("et j'en renvoie", None), ("<em>deux&nbsp;!</em>", None)]),
 ("Trois tailles, deux retours à faire. Tu aimes faire la queue ?", [("Trois tailles,", None), ("<em>deux retours</em>", None), ("à faire.", None), ("Tu aimes", None), ("faire la <em>queue&nbsp;?</em>", None)]),
 ("Bah… je sais jamais ma taille.", [("Bah…", None), ("je sais jamais", None), ("ma <em>taille.</em>", None)]),
 ("Le guide des tailles, sous l'article. Et les avis avec photos.", [("Le <em>guide des tailles,</em>", None), ("sous l'article.", None), ("Et les avis", None), ("<em>avec photos.</em>", None)]),
 ("Tu vois comment ça tombe sur les autres. Une seule taille.", [("Tu vois comment", None), ("ça tombe", None), ("sur les autres.", None), ("<em>Une seule taille.</em>", None)]),
 ("Et avant de payer : code promo Hacou, huit cent quarante-six. Deux lettres O, appliquer.", [("Et <em>avant de payer&nbsp;:</em>", None), ("<i>code promo</i>", "code promo Hacou,"), (CODE, "huit cent quarante-six."), ("<em>Deux lettres O,</em>", None), ("appliquer.", None)]),
 ("La ligne moins quatorze pour cent ! Une taille, zéro retour.", [("La ligne", None), ("<em>-14&nbsp;%&nbsp;!</em>", "moins quatorze pour cent !"), ("Une taille,", None), ("<em>zéro retour.</em>", None)]),
 ("Moins quatorze pour cent, selon les conditions de l'appli. Envoie-la à ton pote des trois tailles.", [("-14&nbsp;%,", "Moins quatorze pour cent,"), ("selon les conditions", None), ("de l'appli.", None), ("<em>Envoie-la</em>", None), ("à ton pote", None), ("des trois tailles.", None)]),
]
SPLITS = [(0.2, 5.249), (5.549, 8.289), (8.539, 10.444), (10.694, 13.422), (13.642, 16.022), (16.242, 21.252), (21.552, 24.271), (24.521, 28.678)]
MINLEN = 0.9
GAP = 0.14
TAIL = 2.4
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'cool', 'shot': 'wide'},
 {'who': 'M', 'M': 'shrug', 'P': 'idle', 'shot': 'M'},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P'},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'head', 'P': 'think', 'shot': 'M'},
 {'who': 'M', 'M': 'cool', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'cool', 'shot': 'P', 'lbl': False},
 {'who': 'M', 'M': 'cool', 'P': 'hip', 'shot': 'wide', 'lbl': False},
]
JS = duo_js(DUO_LINES, bg=0x26292f)

OR = '#e8336b'
CSS = '''
#sub{font-size:78px;left:60px;width:960px}
#sub i{text-transform:none;color:#ff9fbd}
#sub em,.hook em{background:#e8336b;color:#111}
#sub u{display:inline-block;text-decoration:none;background:#fff;color:#111;-webkit-text-stroke:0;padding:0 18px 4px;border-radius:14px;border:6px solid #111;box-shadow:0 8px 0 rgba(0,0,0,.45);font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:4px}
.hook{top:90px;font-size:62px;left:70px;width:940px;line-height:1.22}
#bgtex,#stage,html,body{background:#26292f}
.code{position:absolute;left:90px;width:900px;text-align:center;z-index:4}
.code .bx{display:inline-block;background:#fff;color:#111;border:7px solid #111;border-radius:28px;box-shadow:0 14px 0 rgba(0,0,0,.4);padding:14px 40px 18px;white-space:nowrap}
.code .lab{font:900 34px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#111}
.code .c{font:900 92px Inter,'Arial Black',sans-serif;letter-spacing:8px;line-height:1.1;color:#111}
.code .c .ring{display:inline-block;border:7px solid #e8336b;border-radius:50%;padding:0 4px;margin:0 -2px}
.mini{position:absolute;padding:8px 22px;border-radius:16px;background:#fff;color:#111;font:900 42px 'Inter',sans-serif;box-shadow:0 8px 0 rgba(0,0,0,.35);white-space:nowrap}
.ok2{position:absolute;padding:10px 28px;border-radius:40px;background:#22c55e;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.ko2{position:absolute;padding:10px 28px;border-radius:40px;background:#e5322d;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
.scr{position:absolute;width:560px;border-radius:44px;background:#111827;border:8px solid #2b3446;box-shadow:0 20px 70px rgba(0,0,0,.6);padding:30px 28px;text-align:left;white-space:nowrap}
.scr .h{font:900 30px Inter,sans-serif;color:#fff;letter-spacing:1px;margin-bottom:16px}
.scr .r{height:62px;border-radius:14px;background:#263043;margin-bottom:12px}
.scr .lab{font:800 24px Inter,sans-serif;letter-spacing:3px;color:#9ca3af;margin:6px 0 8px}
.scr .f{height:96px;border-radius:18px;background:#fff;border:6px solid #e8336b;display:flex;align-items:center;padding:0 22px;font:900 58px Inter,'Arial Black',sans-serif;color:#111;letter-spacing:4px}
.scr .ln{margin-top:14px;padding:10px 16px;border-radius:14px;background:#fde2ea;color:#9d1743;font:900 34px Inter,sans-serif}
.scr .pay{margin-top:14px;height:74px;border-radius:40px;background:#3a4256;color:#cbd5e1;font:900 34px Inter,sans-serif;display:flex;align-items:center;justify-content:center}
.endc .c{font-family:Inter,'Arial Black',sans-serif;font-weight:900;letter-spacing:6px;font-size:118px;color:#111}
.endc .k{color:#e8336b}
.scr .emp{margin-top:14px;padding:16px;border-radius:14px;border:5px dashed #e8336b;color:#e8336b;font:900 34px Inter,sans-serif;text-align:center}
.steps{position:absolute;left:150px;top:120px;width:780px;background:#fff;border:7px solid #111;border-radius:30px;box-shadow:0 14px 0 rgba(0,0,0,.4);padding:22px 34px}
.steps .t{font:900 34px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#111;margin-bottom:10px}
.steps .s{font:900 50px Inter,sans-serif;color:#111;padding:8px 18px;border-radius:16px;margin:8px 0;background:#eef2f1}
.steps .s b{display:inline-block;width:62px;height:62px;line-height:62px;text-align:center;border-radius:50%;background:#e8336b;color:#111;margin-right:18px}
.steps .s.last{background:#e8336b}
.steps .s.last b{background:#111;color:#e8336b}
.paid{position:absolute;padding:14px 40px;border-radius:50px;background:#64748b;color:#fff;font:900 54px Inter,sans-serif;white-space:nowrap;box-shadow:inset 0 8px 0 rgba(0,0,0,.35)}

.sw{position:absolute;text-align:center;font:900 44px Inter,'Arial Black',sans-serif;color:#fff}
.sw svg{display:block;margin:0 auto 4px}
.card{position:absolute;background:#fff;border:7px solid #111;border-radius:30px;box-shadow:0 14px 0 rgba(0,0,0,.4);padding:20px 28px;color:#111}
.card .t{font:900 34px Inter,'Arial Black',sans-serif;letter-spacing:3px;margin-bottom:12px}
.grid{display:grid;grid-template-columns:repeat(4,110px);gap:8px}
.grid div{height:46px;border-radius:10px;background:#eceef2}
.grid div.h{background:#111;color:#fff;font:900 30px Inter,sans-serif;line-height:46px;text-align:center}
.grid div.k{background:#e8336b}
'''

def code(top, lab='CODE PROMO :', inner='HACOO846', g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="code" style="top:{top}px"{a}><div class="bx"><div class="lab">{lab}</div><div class="c">{inner}</div></div></div>'


O = '<span class="ring">O</span>'

O = '<span class="ring">O</span>'
BODY = duo_body('LE MALIN', 'LE PIGEON') + """
  <div class="scene" data-s="0"><div class="hook">3 tailles pour en renvoyer 2&nbsp;?<br><em>Mauvaise idée</em></div>""" + code(350) + """</div>
  <div class="scene" data-s="0" data-in="pop"><div class="sw" style="left:220px;top:1330px" data-g="0.2" data-fx="pop"><svg width="170" height="156" viewBox="0 0 120 110"><path d="M38 8 L20 14 L4 46 L22 54 L28 40 L28 104 L92 104 L92 40 L98 54 L116 46 L100 14 L82 8 Q60 26 38 8 Z" fill="#e8336b" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M46 10 Q60 22 74 10" fill="none" stroke="#111" stroke-width="5"/></svg>S</div><div class="sw" style="left:440px;top:1330px" data-g="0.3" data-fx="pop"><svg width="170" height="156" viewBox="0 0 120 110"><path d="M38 8 L20 14 L4 46 L22 54 L28 40 L28 104 L92 104 L92 40 L98 54 L116 46 L100 14 L82 8 Q60 26 38 8 Z" fill="#e8336b" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M46 10 Q60 22 74 10" fill="none" stroke="#111" stroke-width="5"/></svg>M</div><div class="sw" style="left:660px;top:1330px" data-g="0.4" data-fx="pop"><svg width="170" height="156" viewBox="0 0 120 110"><path d="M38 8 L20 14 L4 46 L22 54 L28 40 L28 104 L92 104 L92 40 L98 54 L116 46 L100 14 L82 8 Q60 26 38 8 Z" fill="#e8336b" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M46 10 Q60 22 74 10" fill="none" stroke="#111" stroke-width="5"/></svg>L</div></div>
  <div class="scene" data-s="1" data-in="pop">
   <div class="ko2" style="left:120px;top:210px;transform:rotate(-4deg)" data-g="1.1" data-fx="stamp">✖ 2 retours à faire</div>
   <div class="sw" style="left:180px;top:360px" data-g="1.2" data-fx="pop"><svg width="150" height="130" viewBox="0 0 150 130"><path d="M20 40 L75 18 L130 40 L130 104 L75 124 L20 104 Z" fill="#d9a066" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M20 40 L75 62 L130 40 M75 62 L75 124" fill="none" stroke="#111" stroke-width="6"/></svg>↩</div><div class="sw" style="left:380px;top:360px" data-g="1.3" data-fx="pop"><svg width="150" height="130" viewBox="0 0 150 130"><path d="M20 40 L75 18 L130 40 L130 104 L75 124 L20 104 Z" fill="#d9a066" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M20 40 L75 62 L130 40 M75 62 L75 124" fill="none" stroke="#111" stroke-width="6"/></svg>↩</div>
   <div class="mini" style="left:140px;top:580px;transform:rotate(3deg)" data-g="1.4" data-fx="pop">du temps perdu</div></div>
""" + anc('P', '<div class="bub" style="left:-60px;top:-230px" data-g="2.0" data-fx="stamp">?</div>', '2') + """
  <div class="scene" data-s="3" data-in="pop">
   <div class="card" style="left:170px;top:150px;transform:rotate(-2deg)" data-g="3.0" data-fx="up"><div class="t">GUIDE DES TAILLES</div><div class="grid"><div class="h">S</div><div class="h">M</div><div class="h">L</div><div class="h">XL</div><div></div><div class="k"></div><div></div><div></div><div></div><div class="k"></div><div></div><div></div></div></div>
   <div class="ok2" style="left:330px;top:520px;transform:rotate(3deg)" data-g="3.2" data-fx="stamp">✔ avis avec photos</div></div>
  <div class="scene" data-s="4" data-in="pop"><div class="sw" style="left:470px;top:200px" data-g="4.1" data-fx="pop"><svg width="150" height="138" viewBox="0 0 120 110"><path d="M38 8 L20 14 L4 46 L22 54 L28 40 L28 104 L92 104 L92 40 L98 54 L116 46 L100 14 L82 8 Q60 26 38 8 Z" fill="#e8336b" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M46 10 Q60 22 74 10" fill="none" stroke="#111" stroke-width="5"/></svg>M</div>
   <div class="ok2" style="left:300px;top:430px;transform:rotate(-3deg)" data-g="4.3" data-fx="stamp">✔ une seule taille</div></div>
  <div class="scene" data-s="5" data-in="pop">""" + code(230, inner='HAC' + O + O + '846', g='5.1', fx='stamp') + """
   <div class="mini" style="left:330px;top:480px;transform:rotate(-2deg)" data-g="5.3" data-fx="pop">deux lettres O</div>
   <div class="ok2" style="left:380px;top:580px;transform:rotate(2deg)" data-g="5.4" data-fx="stamp">✔ appliquer</div></div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="scr" style="left:260px;top:70px" data-g="6.0" data-fx="up"><div class="h">Ma commande</div><div class="r"></div>
    <div class="lab">CODE PROMO</div><div class="f">HACOO846</div><div class="ln" data-g="6.0" data-fx="stamp" data-slow="6.0">✔ Code promo : -14 %</div><div class="pay" style="background:#e8336b;color:#fff">une taille · zéro retour</div></div></div>
  <div class="scene" data-s="7" data-in="pop" style="z-index:7">
   <div class="endc" data-g="7.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="7.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Une seule taille, zéro retour. Envoie-la ↗<br>Offre soumise aux conditions de l'appli</div></div>
  </div>
"""
