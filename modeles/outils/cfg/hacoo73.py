import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo import *
from hacoo_items import icon, ICONS
# Hacoo, 03/12/2026, 3e vidéo (compte affiliation, tâche « 2 vidéos Hacoo en plus », fiche « Vidéo 2 » du brief) - style D « Duo 3D »,
# sol bleu nuit, accent jaune citron. Format F10 « Budget cadeau dépassé ? Il rentre dedans grâce à ça » : Secret Santa à 25 € max,
# panier écharpe 16 € + bonnet 12 € = 28,00 € -> « tu retires rien » -> code promo hzklink -> -3,92 € -> 24,08 € (ralenti), dans le budget
# -> il reste 0,92 € pour le paquet -> « enregistre la vidéo pour tes cadeaux de Noël ».
# Calcul : 28,00 × 0,14 = 3,92 ; 28,00 × 0,86 = 24,08 ; 28,00 - 3,92 = 24,08 ; 25,00 - 24,08 = 0,92. Prix d'exemple, articles génériques.
# Règle du 26/11 : le nom de l'appli n'est JAMAIS écrit à l'image (ni sous-titres) : seulement dit à l'oral.
# Voix : le malin (M) = cosmo (xai), le pigeon (P) = Louis (smallest lightning_v3.1_pro), speed 1.08, une synthèse par réplique,
# silences coupés (internes plafonnés à 0,22 s), atempo 1.06, -19 LUFS, recollées avec 0,2 s au début et 0,45 s entre elles (SPLITS).
NAME = 'hacoo73'
TITLE = 'Duo 3D budget Secret Santa'
HEAD = THREE
LINES = [
 ("Secret Santa à vingt-cinq euros max… et sur l'appli Hacou, mon panier en fait vingt-huit.", [("Secret Santa", None), ("à <em>25&nbsp;€</em> max…", None), ("et mon panier", None), ("en fait <em>28.</em>", None)]),
 ("Qu'est-ce que t'as pris ?", [("Qu'est-ce que", None), ("t'as <em>pris&nbsp;?</em>", None)]),
 ("Une écharpe et un bonnet. Je vais enlever le bonnet.", [("Une écharpe", None), ("et un bonnet.", None), ("Je vais enlever", None), ("le <em>bonnet.</em>", None)]),
 ("Tu retires rien. Tu remplis la case code promo.", [("Tu retires <em>rien.</em>", None), ("Tu remplis la case", None), ("<em>code promo.</em>", None)]),
 ("Code promo Hacou : H, Z, K, link. Moins quatorze pour cent.", [("<em>Code promo</em>", None), ("<i>hzklink</i>.", None), ("<em>-14&nbsp;%</em>", None)]),
 ("Vingt-quatre euros et huit centimes ?!", [("<i>24,08&nbsp;€&nbsp;?!</i>", None)]),
 ("Trois euros quatre-vingt-douze de moins. T'es dans le budget.", [("<em>3,92&nbsp;€</em>", None), ("de moins.", None), ("T'es dans", None), ("le <em>budget.</em>", None)]),
 ("Et il me reste de quoi faire le paquet.", [("Et il me reste", None), ("de quoi faire", None), ("le <em>paquet.</em>", None)]),
 ("Enregistre la vidéo pour tes cadeaux de Noël.", [("<em>Enregistre</em> la vidéo", None), ("pour tes cadeaux", None), ("de Noël.", None)]),
]
SPLITS = [(0.2, 5.06), (5.51, 6.271), (6.721, 8.878), (9.328, 11.719), (12.169, 16.463), (16.913, 18.249), (18.699, 21.181), (21.631, 23.005), (23.455, 25.449)]
MINLEN = 0.9
GAP = 0.12
TAIL = 2.6
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'wide'},
 {'who': 'M', 'M': 'think', 'P': 'idle', 'shot': 'M'},
 {'who': 'P', 'M': 'think', 'P': 'talk', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'head', 'P': 'idle', 'shot': 'M'},
 {'who': 'M', 'M': 'point', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'hip', 'P': 'shock', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'cool', 'P': 'idle', 'shot': 'M'},
 {'who': 'P', 'M': 'idle', 'P': 'hip', 'shot': 'P'},
 {'who': 'M', 'M': 'point', 'P': 'head', 'shot': 'wide', 'lbl': False},
]
JS = duo_js(DUO_LINES, bg=0x0a1230)

CSS = '''
#sub{font-size:76px;left:70px;width:860px}
#sub i{text-transform:none;color:#e8e337}
#sub em,.hook em{background:#e8e337;color:#111}
.hook{top:225px;font-size:64px;left:90px;width:840px}
#bgtex,#stage,html,body{background:#0a1230}
.tag{background:#e8e337}
.phone.big{width:620px;height:400px}
.endc{left:110px;width:810px}
.endc .c{color:#111;background:#e8e337;display:inline-block;padding:0 20px;border-radius:18px;margin:8px 0}
.mini{position:absolute;padding:8px 22px;border-radius:16px;background:#fff;color:#111;font:900 42px 'Inter',sans-serif;box-shadow:0 8px 0 rgba(0,0,0,.35);white-space:nowrap}
.ok2{position:absolute;padding:10px 28px;border-radius:40px;background:#22c55e;color:#fff;font:900 50px 'Inter',sans-serif;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.35)}
'''


def prod(ic, name, price, g, x, y, w=280):
    return (f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;padding:12px 0 14px" data-g="{g}" data-fx="pop">'
            f'{icon(ic, 130)}<div class="t">{name}</div><div class="p" style="font-size:60px">{price}</div><div class="x">prix d\'exemple</div></div>')


BODY = duo_body('LE MALIN', 'LE PIGEON') + '''
  <div class="scene" data-s="0"><div class="hook">Budget cadeau dépassé ?<br><em>Il rentre dedans</em><br>grâce à ça</div>
   <div class="mini" style="left:40px;top:620px;transform:rotate(-4deg)">BUDGET : 25 € MAX</div><div class="tag red" style="left:70px;top:720px;font-size:60px" data-g="0.3" data-fx="stamp">28,00 €</div></div>
''' + anc('M', '<div class="bub" style="left:-95px;top:-230px" data-g="1.0" data-fx="stamp">?</div>', '1') + '''
  <div class="scene" data-s="2" data-in="pop">''' + prod('Écharpe', 'écharpe', '16 €', '2.0', 150, 260) + prod('Bonnet', 'bonnet', '12 €', '2.1', 600, 240) + '''
   <div class="tag red" style="left:330px;top:600px" data-g="2.1" data-fx="stamp">= 28,00 €</div>
   <div class="mini" style="left:300px;top:700px;transform:rotate(-3deg)" data-g="2.2" data-fx="pop">budget : 25 € max</div></div>
''' + anc('M', '<div class="tag red" style="left:-220px;top:-190px;font-size:52px;transform:rotate(-4deg)" data-g="3.0" data-fx="stamp">✗ on retire rien</div>', '3') + '''
  <div class="scene" data-s="4" data-in="pop">
   <div class="phone big" style="left:220px;top:240px" data-g="4.0" data-fx="up"><div class="t">CODE PROMO</div>
    <div class="f"><span data-g="4.1" data-fx="type">hzklink</span></div><div class="ok" data-g="4.2" data-fx="fade">✓ -14 % · avant « Payer »</div></div>
  </div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="tag" style="left:390px;top:200px" data-g="5.0" data-fx="pop"><s>28,00 €</s>-14 %</div>
   <div class="card" style="left:250px;top:300px;width:580px;padding:18px 0" data-g="5.0" data-fx="stamp" data-slow="5.0"><div class="t">avec le code promo</div><div class="p" style="font-size:120px">24,08 €</div><div class="x"><span style="text-transform:none">hzklink</span> · prix d'exemple</div></div>
   <div class="ok2" style="left:330px;top:640px" data-g="5.0" data-fx="pop">✓ dans le budget</div>
  </div>
''' + anc('M', '<div class="tag red" style="left:-170px;top:-260px;font-size:64px" data-g="6.0" data-fx="stamp">-3,92 €</div><div class="mini" style="left:-200px;top:-150px;transform:rotate(-4deg)" data-g="6.2" data-fx="pop">24,08 € ≤ 25 € ✓</div>', '6') + \
    anc('P', '<div class="mini" style="left:-190px;top:-170px;transform:rotate(3deg)" data-g="7.1" data-fx="pop">reste 0,92 € → le paquet</div>', '7') + '''
  <div class="scene" data-s="8" data-in="pop" style="z-index:7">
   <div class="endc" data-g="8.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">hzklink</div><div class="d">-14 % avec le code hzklink</div>
    <div class="b" data-g="8.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Prix d'exemple · -14 % avec le code promo hzklink<br>Offre soumise aux conditions en vigueur</div></div>
  </div>
'''
