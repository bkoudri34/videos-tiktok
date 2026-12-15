import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
from qg_figs import *
# Vidéo QG du 15/12/2026 : Hello bank, S9 « Cadeau de Noël » (4e), style T (quai de gare, papier vert sauge), Hugo (A) / Jade (B).
# Voix : Etienne (cartesia) = A, Manon (smallest) = B. Aucun montant écrit (les sous-titres de la réplique 2 n'affichent pas le chiffre dit).
NAME = 'qg_hellobank2'
TITLE = 'QG Hello bank S9 T quai'
JS = 'const CAM=0.6, PUSH=0.011;' + FIGJS
GAP = 0.22
TAIL = 0.7
MINLEN = 1.4
LINES = [
 ("Parrainage Hello bank. Imagine : pas le budget pour le cadeau de ma sœur.",
  [("<em>Parrainage Hello bank</em>.", None), ("Imagine :", None), ("pas le <em>budget</em>", None), ("pour le cadeau", None), ("de ma sœur.", None)]),
 ("T'as vu l'offre Hello bank ?",
  [("T'as vu l'offre", None), ("<em>Hello bank</em> ?", None)]),
 ("Prime de bienvenue de quatre-vingts euros, si tu remplis les conditions.",
  [("<em>Prime de bienvenue</em>", None), ("si tu remplis", "de quatre-vingts euros, si tu remplis"), ("les <i>conditions</i>.", None)]),
 ("Compte gardé trois mois. Offre jusqu'au onze janvier, quinze heures.",
  [("Compte gardé", None), ("<em>trois mois</em>.", None), ("Offre jusqu'au", None), ("<em>11 janvier</em>, 15 h.", None)]),
 ("Une fois client, tu parraines tes amis : une prime par ami qui remplit les conditions.",
  [("Une fois <em>client</em>,", None), ("tu <em>parraines</em> tes amis :", None), ("une prime par ami", None), ("qui remplit", None), ("les <i>conditions</i>.", None)]),
 ("Tu veux ouvrir chez Hello bank ? Je peux te parrainer : écris-moi.",
  [("Tu veux ouvrir", None), ("chez <em>Hello bank</em> ?", None), ("Je peux", None), ("te <em>parrainer</em> :", None), ("<i>écris-moi</i>.", None)]),
]

CSS = FIGCSS + '''
#bgtex{background:linear-gradient(rgba(70,140,110,.16) 2px,transparent 2px) 0 0/54px 54px,linear-gradient(90deg,rgba(70,140,110,.16) 2px,transparent 2px) 0 0/54px 54px,#eaf5ee !important}
#sub{left:80px;width:840px;font-size:66px}
.kw{position:absolute;left:300px;top:128px;width:480px;text-align:center;font:800 30px Inter;color:#333;z-index:9}
.ment{position:absolute;left:110px;top:176px;width:780px;padding:10px 16px 12px;border:5px solid #111;border-radius:18px;background:#fff;text-align:center;z-index:9;box-shadow:6px 7px 0 #111}
.ment b{display:block;font:900 28px Inter;color:#111;white-space:nowrap}
.ment span{display:block;font:800 28px Inter;color:#e63946;white-space:nowrap}
.ttl{top:330px;left:80px;width:840px}
.qm{position:absolute;font:700 140px/1 'Comic Relief',cursive;color:#e63946}
.stp{position:absolute;left:110px;width:780px;height:150px;display:flex;align-items:center;gap:26px;padding:0 28px;font:900 44px/1.1 Inter;white-space:nowrap}
.stp i{flex:none;width:84px;height:84px;border-radius:50%;border:6px solid #111;background:#ffe14d;font:900 48px/72px Inter;text-align:center;font-style:normal}
.stp small{display:block;font:700 30px Inter;color:#444}
.rail{position:absolute;left:0;width:1080px;height:14px;background:#111}
.sign{position:absolute;padding:10px 30px;border:6px solid #111;border-radius:14px;background:#2a6fdb;color:#fff;font:900 46px Inter;white-space:nowrap}
.bench{position:absolute;left:340px;top:1180px;width:400px;height:26px;background:#8a5a2b;border:5px solid #111}
.card{position:absolute;left:150px;top:520px;width:700px;height:300px;padding:30px;text-align:center}
.card .t{font:900 72px/1.1 Inter}
.card .s{margin-top:20px;font:800 38px Inter;color:#e63946}
.stampr{position:absolute;padding:12px 26px;border:8px solid #e63946;border-radius:22px;color:#e63946;font:900 44px/1.15 Inter;text-align:center;background:rgba(250,249,246,.92);white-space:nowrap}
.endw{top:520px;left:110px;width:780px}
.endw .k{font-size:44px}
.cond{left:110px;width:780px;font-size:26px}
'''

def deco():
    return '<div class="rail" style="top:1330px"></div><div class="rail" style="top:1362px;height:8px"></div>'

BODY = '''
  <div class="kw">parrainage Hello bank</div>
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0">''' + title('Imagine : un <mark>quai de gare</mark>', 330, size=70) + deco() + '''
   <div class="sign" style="left:340px;top:480px;transform:rotate(-2deg)">QUAI 3</div>
   <div class="note" style="left:200px;top:590px;font-size:44px;transform:rotate(-2deg)">histoire inventée, personnages dessinés</div>''' + \
    guy(110, 760, 'cap', 'sad', 'shrug', 0.95) + \
    bubble(430, 700, 500, "Pas le <em>budget</em> pour le cadeau de ma sœur…", '0.0', tail='left', size=44) + \
    '''<div class="qm" style="left:790px;top:1010px" data-g="0.2" data-fx="pop">?</div></div>
  <div class="scene" data-s="1" data-in="right">''' + title('Quai 3, un peu plus tard', 330, size=64) + deco() + \
    guy(70, 820, 'cap', 'sad', 'hip', 0.62) + guy(640, 760, 'bun', 'open', 'point', 0.8, g='1.0', fx='up', mirror=True) + \
    bubble(120, 560, 560, "T'as vu l'offre <em>Hello bank</em> ?", '1.0', tail='right', size=48) + '''</div>
  <div class="scene" data-s="2" data-in="pop">''' + title('Bienvenue', 330, size=96) + deco() + '''
   <div class="paper card" data-g="2.0" data-fx="up"><div class="t"><b>Bienvenue ✓</b></div><div class="s">sous conditions</div></div>''' + \
    guy(90, 900, 'cap', 'smile', 'up', 0.62) + guy(690, 900, 'bun', 'smile', 'up', 0.62) + '''
   <div class="stampr" style="left:280px;top:1010px;transform:rotate(-4deg)" data-g="2.2" data-fx="stamp">si tu remplis<br>les conditions</div></div>
  <div class="scene" data-s="3" data-in="right">''' + title('Deux repères', 330, size=84) + deco() + '''
   <div class="paper stp" style="top:560px" data-g="3.0" data-fx="left"><i>1</i><div>COMPTE GARDÉ<small>au moins <span class="hl">3 mois</span></small></div></div>
   <div class="paper stp" style="top:800px" data-g="3.2" data-fx="left"><i>2</i><div>OFFRE JUSQU'AU<small><span class="hl">11/01/2027</span> · 15 h</small></div></div>''' + \
    guy(80, 1040, 'bun', 'smile', 'point', 0.62) + '''</div>
  <div class="scene" data-s="4" data-in="pop">''' + title('Une fois client', 330, size=84) + deco() + \
    guy(390, 640, 'cap', 'open', 'up', 0.6, g='4.1', fx='up') + guy(90, 860, 'spiky', 'smile', 'up', 0.5, g='4.2', fx='up') + guy(700, 860, 'curly', 'smile', 'up', 0.5, g='4.3', fx='up') + \
    arrow(330, 1130, 160, 100, 'M20 10 Q10 60 90 90', '4.3') + arrow(580, 1130, 160, 100, 'M130 10 Q150 60 70 90', '4.3') + '''
   <div class="note" style="left:250px;top:1250px;font-size:56px;transform:rotate(-2deg)" data-g="4.2" data-fx="pop">tu parraines tes amis</div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="endw" data-g="5.0" data-fx="up"><div class="k">SI TU VEUX OUVRIR CHEZ HELLO BANK</div><div class="c" style="font-size:80px">JE PEUX TE PARRAINER</div><div class="d">écris-moi</div></div>''' + \
    guy(110, 880, 'bun', 'smile', 'up', 0.55) + '''
   <div class="cond" style="top:1080px;left:380px;width:560px;font-size:27px;line-height:1.25;text-align:left;z-index:5">Prime de bienvenue soumise à conditions · offre jusqu'au 11/01/2027.<br>Lien de parrainage : je touche une prime.</div></div>
'''
