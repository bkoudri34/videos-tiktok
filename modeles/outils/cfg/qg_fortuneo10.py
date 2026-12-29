import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_collage import *
# Vidéo QG du 29/12/2026 : Fortuneo, scénario S5 « La checklist », style C (collage papier, variante bleu ciel, décor bureau), copie de qg_fortuneo10.py.
# Règles anti-bannissement 12/12 : aucun montant écrit ni dit ; bandeau permanent ; prime parrain non publiée (offre en cours) -> phrase de fin sans chiffre.
# Voix : Clémence (gradium), synthèse d'un bloc. Prime parrain jusqu'à 150 € (fortuneo.fr/parrainage, 29/12/2026) dite à l'oral seulement.
NAME = 'qg_fortuneo10'
TITLE = 'QG Fortuneo S5 checklist collage'
ROOT = root(BG_SKY)
LINES = [
 ("Parrainage Fortuneo : trois choses à vérifier avant d'ouvrir un compte.",
  [("<em>Parrainage</em>", None), ("<em>Fortuneo</em> :", None), ("3 choses à vérifier", None), ("avant d'ouvrir", None), ("un compte.", None)]),
 ("Un : les frais de carte. La Fosfo est gratuite dès un paiement par mois.",
  [("<em>Un</em> : les frais", None), ("de carte.", None), ("La Fosfo est", None), ("<em>gratuite</em> dès", None), ("un paiement", None), ("par mois.", None)]),
 ("Deux : l'accès à la carte. Sans condition de ressources.",
  [("<em>Deux</em> :", None), ("l'accès à", None), ("la carte.", None), ("Sans condition", None), ("de <em>ressources</em>.", None)]),
 ("Trois : la garantie des dépôts.",
  [("<em>Trois</em> :", None), ("la garantie", None), ("des <em>dépôts</em>.", None)]),
 ("Si tu veux ouvrir chez Fortuneo, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>Fortuneo</em>,", None), ("je peux te parrainer,", None), ("<em>écris-moi</em>.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer tes amis : jusqu'à cent cinquante euros par ami qui remplit les conditions.",
  [("Une fois client,", None), ("tu pourras", None), ("<em>parrainer</em>", None), ("tes amis.", None), ("Chaque ami", None), ("qui remplit", None), ("les conditions.", None)]),
]
SPLITS = [(0.02, 3.47), (4.06, 7.97), (8.46, 11.42), (11.91, 13.37), (13.97, 16.17), (16.31, 23.03)]
GAP = 0.12
TAIL = 1.1
MINLEN = 1.0
JS = STOP_JS

CSS = '''
.ment{position:absolute;left:150px;top:206px;width:860px;left:110px;padding:14px 20px 16px;border-radius:14px;background:#1b1a17;text-align:center;z-index:8;line-height:1.28;
 filter:drop-shadow(6px 8px 0 rgba(0,30,50,.25))}
.ment b{display:block;font:800 33px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 29px 'Inter',sans-serif;color:#ffe27a;white-space:nowrap}
.kw{top:305px;font-size:76px}
.note{position:absolute;padding:16px 24px;font:800 34px/1.3 'Inter',sans-serif;color:#1b1a17;background:#fbf7ee;border-radius:8px;white-space:nowrap}
.note .ck{display:inline-block;width:44px;height:44px;margin-right:14px;border-radius:50%;background:#2e9e5b;color:#fff;text-align:center;font:900 30px/44px 'Inter',sans-serif;vertical-align:-4px}
.env{position:absolute;width:300px;height:200px;background:#fbf7ee;border-radius:8px}
.env:before{content:'';position:absolute;left:0;top:0;border-left:150px solid transparent;border-right:150px solid transparent;border-top:110px solid #e9dcc2}
.env .w{position:absolute;left:0;right:0;bottom:22px;text-align:center;font:400 38px 'Anton',sans-serif;color:#e2452f;letter-spacing:2px}
.strip{position:absolute;height:16px;background:#1b1a17;border-radius:4px;transform-origin:0 50%}
.pill{position:absolute;padding:14px 30px;border-radius:40px;background:#1b1a17;color:#ffe27a;font:800 38px 'Inter',sans-serif;white-space:nowrap}
.bub{font-size:52px}
'''


BANNER = '<div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>'


COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage Fortuneo : conditions consultées le 29/12/2026 sur fortuneo.fr. '
        '<b>Lien de parrainage : je touche une prime.</b>')

BODY = BANNER + '''
  <div class="scene" data-s="0">
   <div class="kw">Parrainage <b>Fortuneo</b></div>
''' + lab(110, 450, -3, "BUREAU · CHECKLIST", 'dark', size=84) + lab(250, 580, 4, 'UN COMPTE ?', 'red', size=110) + \
    perso(395, 800, 1.35, '#e2452f', 'open', 'up', look=0, jump=True) + lab(700, 760, 8, '3 CHOSES', 'blue', g='0.5', fx='pop', size=70) + '''
  </div>
  <div class="scene" data-s="1" data-in="right">
''' + lab(110, 320, -3, "N° 1", 'red', g='1.0', fx='pop', size=120) + lab(300, 470, 3, 'FRAIS DE CARTE', 'dark', g='1.0', fx='pop', size=96) + \
    perso(110, 700, 1.0, '#2f6fe2', 'smile', 'point', look=1) + '''
   <div class="abs" style="left:380px;top:760px" data-g="1.1" data-fx="up"><div class="pp note" style="transform:rotate(-2deg)"><span class="ck">✓</span>carte gratuite si 1 paiement/mois</div></div>
   <div class="abs" style="left:380px;top:900px" data-g="1.2" data-fx="up"><div class="pp note" style="transform:rotate(1.5deg)"><span class="ck">✓</span>condition à lire</div></div>
  </div>
  <div class="scene" data-s="2" data-in="left">
''' + lab(120, 320, 2, "N° 2", 'red', g='2.0', fx='stamp', size=120) + lab(130, 480, -3, "L'ACCÈS", 'dark', g='2.1', fx='pop', size=100) + lab(260, 610, 3, 'À LA CARTE', 'blue', g='2.2', fx='pop', size=90) + '''
   <div class="abs" style="left:200px;top:850px" data-g="2.3" data-fx="pop"><div class="pp note" style="transform:rotate(-2deg)"><span class="ck">✓</span>sans condition de ressources</div></div>
''' + perso(700, 950, 0.95, '#2e9e5b', 'smile', 'up', look=-1, jump=True) + '''
  </div>
  <div class="scene" data-s="3" data-in="up">
''' + lab(90, 320, -2, "N° 3", 'red', g='3.0', fx='pop', size=120) + lab(120, 470, 3, "GARANTIE", 'dark', g='3.0', fx='pop', size=100) + lab(300, 590, -2, "DES DÉPÔTS", 'blue', g='3.1', fx='pop', size=84) + \
    perso(120, 720, 1.1, '#8d5bd6', 'open', 'hip', look=0) + '''
   <div class="abs" style="left:420px;top:760px" data-g="3.2" data-fx="up"><div class="pp note" style="transform:rotate(2deg)">banque couverte ?</div></div>
   <div class="abs" style="left:430px;top:900px" data-g="3.3" data-fx="up"><div class="pp note" style="transform:rotate(-1.5deg)"><span class="ck">✓</span>fonds de garantie</div></div>
  </div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="abs" style="left:150px;top:340px" data-g="4.0" data-fx="left"><div class="pp bub you">Tu peux me parrainer ?</div></div>
   <div class="abs" style="left:260px;top:490px" data-g="4.2" data-fx="right"><div class="pp bub me">Oui, écris-moi 🤝</div></div>
''' + perso(700, 780, 0.9, '#2f6fe2', 'smile', 'wave', look=-1, wave=True) + '''
  </div>
  <div class="scene" data-s="5" data-in="pop">
''' + lab(90, 320, -2, 'PARRAINER', 'dark', g='5.0', fx='pop', size=96) + perso(380, 520, 1.0, '#2e9e5b', 'smile', 'up', look=0, g='5.1', fx='pop', jump=True) + '''
   <div class="abs" style="left:110px;top:800px" data-g="5.3" data-fx="up"><div class="pp note" style="transform:rotate(-1deg)"><span class="ck">✓</span>conditions à lire avant</div></div>
   <div class="mention" style="top:1060px;width:900px;font-size:30px;z-index:3">''' + COND + '''</div>
  </div>
'''
