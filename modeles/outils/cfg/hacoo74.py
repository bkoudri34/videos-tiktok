import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
from hacoo_items import icon
# Hacoo, 03/12/2026, 4e vidéo (compte affiliation, tâche « 2 vidéos Hacoo en plus ») - style T tuto illustré, accent vert pétrole.
# Format « tenue complète, étape par étape » : « Tenue d'hiver de la tête aux pieds : le vrai prix ? » (bonhomme au trait dès la 1re image)
# -> ① doudoune 52 € (la pièce qui compte) -> ② bottines 36 € (avis avec photos pour la pointure) -> ③ chaussettes chaudes 6 € (le détail
# qu'on oublie) -> commande 94,00 €, case code promo entourée -> hzklink -> -13,16 € -> 80,84 € (ralenti) -> fin « enregistre ».
# Calcul : 94,00 × 0,14 = 13,16 ; 94,00 × 0,86 = 80,84 ; 94,00 - 13,16 = 80,84. Prix d'exemple, articles génériques sans marque.
# RÈGLE DU 26/11 : le nom de l'appli n'est JAMAIS écrit (ni à l'image ni dans les sous-titres), seulement dit à l'oral.
# Voix : Speko Hélène (inworld, inworld-tts-2), speed 1.08, une synthèse par réplique, silences internes plafonnés à 0,16 s,
# atempo 1.12, -19 LUFS, recollées avec 0,2 s au début et 0,45 s entre elles (SPLITS). Aucune réplique refaite.
NAME = 'hacoo74'
TITLE = 'Tenue hiver tuto vert petrole'
LINES = [
 ("Une tenue d'hiver complète sur l'appli Hacou, de la tête aux pieds : je te montre le vrai prix.", [("Une tenue d'hiver complète", None), ("sur l'appli,", None), ("de la tête aux pieds :", None), ("je te montre", None), ("le <em>vrai&nbsp;prix.</em>", None)]),
 ("Un : la doudoune, cinquante-deux euros. C'est la pièce qui compte le plus.", [("1 : la doudoune,", None), ("<em>52&nbsp;€.</em>", None), ("C'est la pièce", None), ("qui compte <em>le&nbsp;plus.</em>", None)]),
 ("Deux : les bottines, trente-six euros. Regarde les avis avec photos pour la pointure.", [("2 : les bottines,", None), ("<em>36&nbsp;€.</em>", None), ("Regarde les avis", None), ("<em>avec photos</em>", None), ("pour la pointure.", None)]),
 ("Trois : les chaussettes chaudes, six euros. Le détail qu'on oublie.", [("3 : les chaussettes chaudes,", None), ("<em>6&nbsp;€.</em>", None), ("Le détail", None), ("<i>qu'on oublie.</i>", None)]),
 ("Total : quatre-vingt-quatorze euros. Maintenant, regarde la case code promo.", [("Total :", None), ("<em>94&nbsp;€.</em>", None), ("Maintenant, regarde", None), ("la case <em>code&nbsp;promo.</em>", None)]),
 ("Code promo Hacou : H, Z, K, link. Ça fait treize euros et seize centimes de moins.", [("<em>Code promo :</em>", None), ("<i>hzklink.</i>", None), ("Ça fait", None), ("<em>13,16&nbsp;€</em>", None), ("de moins.", None)]),
 ("Tu paies quatre-vingts euros et quatre-vingt-quatre centimes.", [("Tu paies", None), ("<em>80,84&nbsp;€.</em>", None)]),
 ("Enregistre la vidéo pour tes achats d'hiver.", [("<em>Enregistre</em> la vidéo", None), ("pour tes achats d'hiver.", None)]),
]
SPLITS = [(0.2, 4.276), (4.726, 8.128), (8.578, 12.392), (12.842, 15.703), (16.153, 19.814), (20.264, 25.253), (25.703, 28.065), (28.515, 30.311)]
MINLEN = 1.8
GAP = 0.14
TAIL = 2.0

CSS = '''
#bgtex{background:linear-gradient(rgba(15,107,107,.10) 2px,transparent 2px) 0 0/100% 64px,#f8f8f4 !important}
.ttl em{color:#0f6b6b}
.ttl mark{background:#ffe14d}
.note.b{color:#0f6b6b}
.bub{position:absolute;background:#fff;border:6px solid #111;border-radius:40px;padding:18px 34px;font:900 52px Inter;white-space:nowrap;box-shadow:8px 8px 0 #0f6b6b}
.big{position:absolute;left:290px;width:500px;height:500px;border:7px solid #111;border-radius:50px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:14px 16px 0 #0f6b6b}
.pt{position:absolute;padding:10px 34px;border:7px solid #111;border-radius:24px;background:#ffe14d;font:900 110px Inter;white-space:nowrap;box-shadow:8px 10px 0 #111;transform:rotate(-5deg)}
.mini{position:absolute;padding:8px 22px;border:5px solid #111;border-radius:18px;background:#fff;font:800 38px Inter;white-space:nowrap}
.pap{position:absolute;left:150px;width:780px;padding:28px 40px;background:#fff;border:6px solid #111;border-radius:28px;box-shadow:10px 12px 0 #0f6b6b}
.pap .t{font:900 38px Inter;margin-bottom:6px}
.pap .r{display:flex;align-items:center;gap:18px;font:800 34px Inter;white-space:nowrap;margin-top:4px}
.pap .r b{margin-left:auto;font:900 36px Inter}
.pap .tot{display:flex;justify-content:space-between;font:900 40px Inter;margin-top:12px;border-top:4px dashed #bbb;padding-top:12px;white-space:nowrap}
.pap .k{margin-top:16px;font:900 30px Inter;letter-spacing:2px;color:#0f6b6b}
.pap .fr{display:flex;gap:16px;margin-top:8px}.pap .fr .field{flex:1;height:90px}
.pap .ap{height:90px;padding:0 24px;border-radius:18px;background:#0f6b6b;color:#fff;font:900 32px Inter;display:flex;align-items:center;border:5px solid #111}
.pap .ds{display:flex;justify-content:space-between;font:900 38px Inter;color:#e63946;margin-top:14px;white-space:nowrap}
.newt{position:absolute;left:0;width:1080px;text-align:center}
.newt span{display:inline-block;padding:6px 36px;border:7px solid #111;border-radius:24px;background:#ffe14d;font:900 120px Inter;box-shadow:8px 10px 0 #111;white-space:nowrap}
.ex{position:absolute;left:0;width:1080px;text-align:center;font:700 32px 'Comic Relief',cursive;color:#555}
.endw .k2{font:900 46px/1.15 Inter;margin-bottom:12px;color:#0f6b6b}
'''


def step(n, ttl, ic, price, note, note2, s, din):
    return (f'  <div class="scene" data-s="{s}" data-in="{din}"><div class="num" style="left:70px;top:205px">{n}</div>'
            + title(ttl, 225, size=74).replace('style="', 'style="left:200px;width:820px;text-align:left;', 1)
            + f'\n   <div class="big" style="top:420px;transform:rotate({-2 if n % 2 else 2}deg)" data-g="{s}.0" data-fx="up">{icon(ic, 400)}</div>'
            + f'\n   <div class="pt" style="left:600px;top:800px" data-g="{s}.1" data-fx="stamp">{price}</div>'
            + f'\n   <div class="note b" style="left:110px;top:1000px;transform:rotate(-3deg)" data-g="{s}.2" data-fx="pop">{note}</div>'
            + (f'<div class="note" style="left:150px;top:1070px;transform:rotate(-2deg)" data-g="{s}.3" data-fx="pop">{note2}</div>' if note2 else '')
            + '</div>\n')


BODY = '''
  <div class="scene" data-s="0">''' + title("Tenue d'hiver<br><mark>de la tête aux pieds</mark><br>le vrai prix ?", 220, size=70) + '''
   ''' + svg(380, 620, 300, 588, GUY, 'ink', '0 0 240 470') + '''
   <div class="mini" style="left:110px;top:760px;transform:rotate(-4deg)" data-g="0.1" data-fx="pop">doudoune</div>
   <div class="mini" style="left:660px;top:900px;transform:rotate(3deg)" data-g="0.2" data-fx="pop">bottines</div>
   <div class="mini" style="left:120px;top:1060px;transform:rotate(-3deg)" data-g="0.3" data-fx="pop">chaussettes</div>
   <div class="bub" style="left:600px;top:600px;transform:rotate(4deg)" data-g="0.4" data-fx="pop">combien ?</div></div>
''' + step(1, 'La <em>doudoune</em>', 'Doudoune', '52 €', 'la pièce qui compte le plus', '', 1, 'right') \
    + step(2, 'Les <em>bottines</em>', 'Bottines', '36 €', 'avis avec photos', '→ la bonne pointure', 2, 'left') \
    + step(3, 'Les <em>chaussettes</em>', 'Chaussettes', '6 €', 'le détail qu\'on oublie', '', 3, 'up') + '''
  <div class="scene" data-s="4-6" data-in="pop">''' + title('<em>Code promo</em>', 210, size=74) + '''
   <div class="pap" style="top:320px"><div class="t">Commande</div>
    <div class="r">''' + icon('Doudoune', 60) + '<span>Doudoune</span><b>52,00 €</b></div><div class="r">' + icon('Bottines', 60) + '<span>Bottines</span><b>36,00 €</b></div><div class="r">' + icon('Chaussettes', 60) + '''<span>Chaussettes</span><b>6,00 €</b></div>
    <div class="tot"><span>Sous-total</span><span>94,00 €</span></div>
    <div class="k">CODE PROMO</div><div class="fr"><div class="field"><span data-g="5.1" data-fx="type">hzklink</span></div><div class="ap">Appliquer</div></div>
    <div class="ds" data-g="5.3" data-fx="stamp"><span>Code promo -14 %</span><span>-13,16 €</span></div></div>
   ''' + circle(160, 705, 540, 140, '4.3') + '''
   <div class="newt" style="top:1020px" data-g="6.1" data-fx="stamp" data-slow="6.1"><span>80,84 €</span></div>
   <div class="ex" style="top:1205px" data-g="6.1" data-fx="fade">au lieu de 94,00 € · prix d'exemple</div></div>
  <div class="scene" data-s="7" data-in="pop">
   <div class="endw" data-g="7.0" data-fx="up"><div class="k2">ENREGISTRE POUR<br>TES ACHATS D'HIVER</div><div class="k">CODE PROMO :</div><div class="c">hzklink</div><div class="d">-14 % avec le code hzklink</div>
    <div class="b">liens des articles tendance en bio</div><div class="x">Prix d'exemple · Offre soumise aux conditions en vigueur</div></div>
   ''' + svg(470, 1010, 140, 170, '<path d="M10 0 H130 V170 L70 120 L10 170 Z" style="fill:#0f6b6b;stroke:#111;stroke-width:6"/>', '', '0 0 140 170').replace('class="abs "', 'class="abs" data-g="7.1" data-fx="stamp"') + '''
  </div>
'''
