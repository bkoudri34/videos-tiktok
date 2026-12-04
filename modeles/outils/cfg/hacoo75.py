import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
from hacoo_items import icon
# Vidéo Hacoo du 04/12/2026 (tâche de 12:47, vidéo 1 du brief veille) - style D2 « Duo dessiné », accent vert sapin.
# Format F10 « Il attend janvier pour payer moins cher » : le pigeon attend les soldes, le malin lui montre la case code promo
# (le code s'applique dès maintenant ; aucune comparaison avec les soldes, aucune date ni délai promis).
# RÈGLE DU 26/11 : le nom de l'appli n'est JAMAIS écrit (écran, sous-titres) : seulement dit à l'oral.
# Prix d'exemple : casque 39 € + chaussons 17 € = 56,00 € ; -14 % = 7,84 € (56 x 0,14) ; total 48,16 € (56 x 0,86).
# Articles génériques, sans marque ni logo. Sans sujet R.
# Voix : le malin (M) = cosmo (xai), le pigeon (P) = Mathieu (inworld) ; speed 1.1, une synthèse par réplique, silences de bord coupés,
# silences internes plafonnés à 0,14 s, atempo 1.1, -19 LUFS, 0,2 s au début et 0,45 s entre répliques. Aucune réplique refaite.
NAME = 'hacoo75'
TITLE = 'Duo dessine attend janvier vert sapin'
TAIL = 2.9
LINES = [
 ("Mon panier sur l'appli Hacou est prêt… mais j'attends les soldes de janvier.", [("Mon panier", "Mon panier sur l'appli Hacou"), ("est prêt…", None), ("mais j'attends", None), ("les <em>soldes&nbsp;de&nbsp;janvier.</em>", None)]),
 ("Un mois à attendre ? Et si ta taille n'est plus là ?", [("Un mois", None), ("à <em>attendre&nbsp;?</em>", None), ("Et si ta taille", None), ("n'est plus là&nbsp;?", None)]),
 ("Cinquante-six euros, c'est trop pour un casque et des chaussons.", [("<em>56&nbsp;€,</em>", "Cinquante-six euros,"), ("c'est trop", None), ("pour un casque", None), ("et des chaussons.", None)]),
 ("T'as pas besoin d'attendre. Regarde la case code promo.", [("T'as pas besoin", None), ("d'attendre.", None), ("Regarde la case", None), ("<em>code&nbsp;promo.</em>", None)]),
 ("Code promo Hacou : H, Z, K, link. Moins quatorze pour cent, tout de suite.", [("<em>Code promo</em>", "Code promo Hacou :"), ("<i>hzklink</i>.", "H, Z, K, link."), ("<em>-14&nbsp;%</em>", "Moins quatorze pour cent,"), ("tout de suite.", None)]),
 ("Quarante-huit euros seize ?!", [("<em>48,16&nbsp;€&nbsp;?!</em>", "Quarante-huit euros seize ?!")]),
 ("Sept euros quatre-vingt-quatre de moins. Sans attendre janvier.", [("<em>7,84&nbsp;€</em>", "Sept euros quatre-vingt-quatre"), ("de moins.", None), ("Sans attendre", None), ("janvier.", None)]),
 ("Bon… je commande maintenant.", [("Bon…", None), ("je commande", None), ("<em>maintenant.</em>", None)]),
 ("Enregistre la vidéo, et le code est en bio.", [("Enregistre", None), ("la vidéo,", None), ("et le code", None), ("est en bio.", None)]),
]
SPLITS = [(0.2, 3.094), (3.544, 5.413), (5.863, 8.222), (8.672, 10.735), (11.185, 15.251), (15.701, 16.7), (17.15, 19.848), (20.298, 21.518), (21.968, 23.969)]
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'cool', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'think', 'P': 'idle', 'shot': 'M'},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P', 'lbl': False},
 {'who': 'M', 'M': 'head', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'cool', 'P': 'shock', 'shot': 'P', 'lbl': False},
 {'who': 'M', 'M': 'cool', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'hip', 'shot': 'P'},
 {'who': 'M', 'M': 'point', 'P': 'idle', 'shot': 'wide', 'lbl': False},
]
VS = '#1f5d3a'  # vert sapin
JS = duo2d_js(DUO_LINES, p_bun=False, cap=VS)

CSS = '''
#sub{left:90px;width:840px;font-size:66px}
.hook{left:90px;width:840px;font-size:62px}
#sub em{background:''' + VS + ''';color:#fff}
.hook em{color:''' + VS + '''}
.hook mark{background:#d6eedd}
.tag.vs{background:''' + VS + ''';color:#fff}
.tag.mt{background:#d6eedd;color:#0f3320}
.pill0{position:absolute;left:300px;top:470px;padding:10px 26px;border:5px solid #111;border-radius:30px;background:#ffe14d;font:900 34px Inter;color:#111;white-space:nowrap;box-shadow:6px 7px 0 #111}
.pill0 i{font-style:normal;font-family:'DejaVu Sans Mono',monospace;text-transform:none}
.tk{position:absolute;width:560px;padding:14px 34px 12px;background:#fff;border:6px solid #111;border-radius:22px;box-shadow:9px 11px 0 #111;font:700 34px 'Inter',sans-serif;color:#111;white-space:nowrap;transform:rotate(-2deg)}
.tk .h{font:900 26px Inter;letter-spacing:3px;text-align:center;color:#555;border-bottom:4px dashed #bbb;padding-bottom:10px;margin-bottom:10px}
.tk .r{display:flex;justify-content:space-between;line-height:1.4}
.tk .r.tt{border-top:4px dashed #bbb;margin-top:8px;padding-top:6px;font:900 40px Inter}
.tk .x{text-align:center;font:700 18px Inter;letter-spacing:2px;color:#888;text-transform:uppercase;margin-top:6px}
.wait{position:absolute;padding:8px 22px;background:#111;color:#fff;font:900 36px Inter;letter-spacing:2px;border-radius:12px;transform:rotate(-5deg);white-space:nowrap}
.cal2{position:absolute;width:220px;border:6px solid #111;border-radius:20px;background:#fff;box-shadow:8px 9px 0 #111;text-align:center;overflow:hidden}
.cal2 .t{background:''' + VS + ''';color:#fff;font:900 30px Inter;letter-spacing:2px;padding:8px 0}
.cal2 .n{font:900 70px Inter;color:#111;padding:6px 0}
.endc .nt{margin-top:12px;font:700 32px 'Comic Relief','Comic Sans MS',cursive;color:''' + VS + '''}
.strk{position:relative;display:inline-block}
.strk:after{content:'';position:absolute;left:-6px;right:-6px;top:52%;height:8px;background:#e63946;transform:rotate(-6deg)}
'''


def cart(x, y, g=None):
    a = f' data-g="{g}" data-fx="pop"' if g else ''
    return (f'<div class="tk" style="left:{x}px;top:{y}px"{a}><div class="h">MON PANIER</div>'
            '<div class="r"><span>casque</span><span>39,00 €</span></div>'
            '<div class="r"><span>chaussons</span><span>17,00 €</span></div>'
            '<div class="r tt"><span>total</span><span>56,00 €</span></div><div class="x">prix d\'exemple</div></div>')


def prod(ic, name, price, g, x, y, w=240):
    return (f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;padding:10px 0 12px" data-g="{g}" data-fx="pop">'
            f'<span class="ico">{icon(ic, 110)}</span><div class="t">{name}</div><div class="p" style="font-size:56px">{price}</div><div class="x">prix d\'exemple</div></div>')


BODY = duo2d_body('le malin', 'le pigeon') + '''
  <div class="scene" data-s="0"><div class="hook">Il <em>attend janvier</em><br>pour payer <mark>moins cher</mark></div>
   <div class="pill0">CODE PROMO : <i>hzklink</i></div>
   <div class="wait" style="left:330px;top:580px">J'ATTENDS JANVIER</div></div>
''' + anc('M', '<div class="cal2" style="left:-110px;top:-260px" data-g="1.1" data-fx="pop"><div class="t">JANVIER</div><div class="n">⏳</div></div>', '1') + '''
  <div class="scene" data-s="2" data-in="pop">''' + prod('Casque', 'casque', '39 €', '2.1', 200, 230) + prod('Chaussons', 'chaussons', '17 €', '2.2', 560, 230) + '''
   <div class="tag mt" style="left:380px;top:560px" data-g="2.0" data-fx="stamp">= 56,00 €</div></div>
''' + anc('M', '<div class="tag vs" style="left:-170px;top:-150px" data-g="3.3" data-fx="stamp">CODE PROMO ?</div>', '3') + '''
  <div class="scene" data-s="4" data-in="pop">
   <div class="phone" style="left:270px;top:230px" data-g="4.0" data-fx="up"><div class="t">CODE PROMO</div>
    <div class="f"><span data-g="4.1" data-fx="type">hzklink</span></div><div class="ok" data-g="4.2" data-fx="fade">Appliquer ✓ -14 %</div></div>
  </div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="card" style="left:240px;top:250px;width:600px;padding:18px 0" data-g="5.0" data-fx="stamp" data-slow="5.0"><div class="t"><span class="strk">56,00 €</span></div><div class="p" style="font-size:120px;color:''' + VS + '''">48,16 €</div><div class="x"><span style="text-transform:none">hzklink</span> · -14 % · prix d'exemple</div></div>
  </div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="tag vs" style="left:220px;top:240px" data-g="6.0" data-fx="stamp">-7,84 € · prix d'exemple</div>
   <div class="wait" style="left:300px;top:360px;background:#e63946" data-g="6.2" data-fx="pop">SANS ATTENDRE</div></div>
''' + anc('P', '<div class="tag mt" style="left:-150px;top:-150px" data-g="7.1" data-fx="stamp">JE COMMANDE ✓</div>', '7') + '''
  <div class="scene" data-s="8" data-in="pop" style="z-index:7">
   <div class="endc" style="top:215px;left:95px;width:820px" data-g="8.0" data-fx="up"><div class="k">CODE PROMO</div><div class="c">hzklink</div><div class="d">-14 % sur l'appli</div>
    <div class="b" data-g="8.1" data-fx="pop">liens des articles tendance en bio</div><div class="nt" data-g="8.2" data-fx="pop">enregistre la vidéo</div><div class="x">Prix d'exemple · -14 % avec le code promo hzklink · Offre soumise aux conditions en vigueur</div></div>
  </div>
'''
