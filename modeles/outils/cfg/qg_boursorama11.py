import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_collage import *
# Vidéo QG du 18/12/2026 : BoursoBank, scénario S5 « La checklist », style C (collage papier, variante moutarde), copie de qg_boursorama7.py.
# Règles anti-bannissement 12/12 : aucun montant écrit ni dit ; bandeau permanent ; prime parrain non publiée (offre en cours) -> phrase de fin sans chiffre.
# Voix : Eve (xai, speed 1.05, atempo 1.1), synthèse d'un bloc.
NAME = 'qg_boursorama11'
TITLE = 'QG BoursoBank S5 checklist collage'
ROOT = root(BG_MUSTARD)
LINES = [
 ("Parrainage Bourso Bank : trois choses à vérifier avant d'ouvrir un compte.",
  [("<em>Parrainage</em>", None), ("<em>BoursoBank</em> :", None), ("3 choses à vérifier", None), ("avant d'ouvrir", None), ("un compte.", None)]),
 ("Un : les frais. Compare la grille tarifaire.",
  [("<em>Un</em> : les frais.", None), ("Compare la", None), ("grille <em>tarifaire</em>.", None)]),
 ("Deux : la protection de tes dépôts. Vérifie-la.",
  [("<em>Deux</em> :", None), ("la protection", None), ("de tes <em>dépôts</em>.", None), ("Vérifie-la.", None)]),
 ("Trois : l'appli. Vérifie qu'elle te plaît.",
  [("<em>Trois</em> : l'appli.", None), ("Vérifie", None), ("qu'elle te <em>plaît</em>.", None)]),
 ("Si tu veux ouvrir chez Bourso Bank, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>BoursoBank</em>,", None), ("je peux te parrainer,", None), ("<em>écris-moi</em>.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer tes amis : Bourso Bank prévoit une prime pour chaque ami qui remplit les conditions.",
  [("Une fois client,", None), ("tu pourras parrainer", None), ("tes amis.", None), ("Chaque ami", None), ("qui remplit", None), ("les conditions.", None)]),
]
SPLITS = [(0.091, 3.773), (4.0, 6.727), (6.909, 9.545), (9.818, 12.182), (12.364, 15.727), (16.0, 22.091)]
GAP = 0.12
TAIL = 1.1
MINLEN = 1.0
JS = STOP_JS

CSS = '''
.ment{position:absolute;left:150px;top:206px;width:760px;padding:10px 18px 12px;border-radius:14px;background:#1b1a17;text-align:center;z-index:8;line-height:1.28;
 filter:drop-shadow(6px 8px 0 rgba(40,25,0,.25))}
.ment b{display:block;font:800 27px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 23px 'Inter',sans-serif;color:#ffd84a;white-space:nowrap}
.kw{top:305px;font-size:76px}
.note{position:absolute;padding:16px 24px;font:800 34px/1.3 'Inter',sans-serif;color:#1b1a17;background:#fbf7ee;border-radius:8px;white-space:nowrap}
.note .ck{display:inline-block;width:44px;height:44px;margin-right:14px;border-radius:50%;background:#2e9e5b;color:#fff;text-align:center;font:900 30px/44px 'Inter',sans-serif;vertical-align:-4px}
.env{position:absolute;width:300px;height:200px;background:#fbf7ee;border-radius:8px}
.env:before{content:'';position:absolute;left:0;top:0;border-left:150px solid transparent;border-right:150px solid transparent;border-top:110px solid #e9dcc2}
.env .w{position:absolute;left:0;right:0;bottom:22px;text-align:center;font:400 38px 'Anton',sans-serif;color:#e2452f;letter-spacing:2px}
.strip{position:absolute;height:16px;background:#1b1a17;border-radius:4px;transform-origin:0 50%}
.pill{position:absolute;padding:14px 30px;border-radius:40px;background:#1b1a17;color:#ffd84a;font:800 38px 'Inter',sans-serif;white-space:nowrap}
.bub{font-size:52px}
'''


BANNER = '<div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>'


COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage BoursoBank : conditions consultées le 18/12/2026 sur boursobank.com. '
        '<b>Lien de parrainage : je touche une prime.</b>')

BODY = BANNER + '''
  <div class="scene" data-s="0">
   <div class="kw">Parrainage <b>BoursoBank</b></div>
''' + lab(110, 450, -3, "AVANT D'OUVRIR", 'dark', size=84) + lab(250, 580, 4, 'UN COMPTE ?', 'red', size=110) + \
    perso(395, 800, 1.35, '#e2452f', 'open', 'up', look=0, jump=True) + lab(700, 760, 8, '3 CHOSES', 'blue', g='0.3', fx='pop', size=70) + '''
  </div>
  <div class="scene" data-s="1" data-in="right">
''' + lab(110, 320, -3, "N° 1", 'red', g='1.0', fx='pop', size=120) + lab(300, 470, 3, 'LES FRAIS', 'dark', g='1.0', fx='pop', size=96) + \
    perso(110, 700, 1.0, '#2f6fe2', 'smile', 'point', look=1) + '''
   <div class="abs" style="left:380px;top:760px" data-g="1.1" data-fx="up"><div class="pp note" style="transform:rotate(-2deg)"><span class="ck">✓</span>grille tarifaire</div></div>
   <div class="abs" style="left:380px;top:900px" data-g="1.2" data-fx="up"><div class="pp note" style="transform:rotate(1.5deg)"><span class="ck">✓</span>frais de carte</div></div>
  </div>
  <div class="scene" data-s="2" data-in="left">
''' + lab(120, 320, 2, "N° 2", 'red', g='2.0', fx='stamp', size=120) + lab(130, 480, -3, 'PROTECTION', 'dark', g='2.1', fx='pop', size=90) + lab(260, 610, 3, 'DE TES DÉPÔTS', 'blue', g='2.2', fx='pop', size=90) + '''
   <div class="abs" style="left:200px;top:850px" data-g="2.3" data-fx="pop"><div class="pp note" style="transform:rotate(-2deg)"><span class="ck">✓</span>à vérifier</div></div>
''' + perso(700, 950, 0.95, '#2e9e5b', 'smile', 'up', look=-1, jump=True) + '''
  </div>
  <div class="scene" data-s="3" data-in="up">
''' + lab(90, 320, -2, "N° 3", 'red', g='3.0', fx='pop', size=120) + lab(240, 470, 3, "L'APPLI", 'dark', g='3.0', fx='pop', size=110) + \
    perso(120, 720, 1.1, '#8d5bd6', 'open', 'hip', look=0) + '''
   <div class="abs" style="left:420px;top:760px" data-g="3.2" data-fx="up"><div class="pp note" style="transform:rotate(2deg)">elle te plaît ?</div></div>
   <div class="abs" style="left:430px;top:900px" data-g="3.3" data-fx="up"><div class="pp note" style="transform:rotate(-1.5deg)"><span class="ck">✓</span>teste-la</div></div>
  </div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="abs" style="left:90px;top:340px" data-g="4.0" data-fx="left"><div class="pp bub you">Tu peux me parrainer ?</div></div>
   <div class="abs" style="left:290px;top:490px" data-g="4.2" data-fx="right"><div class="pp bub me">Oui, écris-moi 🤝</div></div>
''' + perso(700, 780, 0.9, '#2f6fe2', 'smile', 'wave', look=-1, wave=True) + '''
  </div>
  <div class="scene" data-s="5" data-in="pop">
''' + lab(90, 320, -2, 'TES AMIS', 'dark', g='5.0', fx='pop', size=96) + perso(380, 520, 1.0, '#2e9e5b', 'smile', 'up', look=0, g='5.1', fx='pop', jump=True) + '''
   <div class="abs" style="left:110px;top:800px" data-g="5.3" data-fx="up"><div class="pp note" style="transform:rotate(-1deg)"><span class="ck">✓</span>chacun remplit les conditions</div></div>
   <div class="mention" style="top:1110px;width:600px;z-index:3">''' + COND + '''</div>
  </div>
'''
