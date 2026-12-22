import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_collage import *
# Vidéo QG du 18/12/2026 : BoursoBank, scénario S5 « La checklist », style C (collage papier, variante moutarde), copie de qg_boursorama7.py.
# Règles anti-bannissement 12/12 : aucun montant écrit ni dit ; bandeau permanent ; prime parrain non publiée (offre en cours) -> phrase de fin sans chiffre.
# Voix : Cosmo (xai, speed 1.0), synthèse d'un bloc.
NAME = 'qg_boursorama12'
TITLE = 'QG BoursoBank S3 conversation collage'
ROOT = root('#f2a58e')
LINES = [
 ("Parrainage Bourso Bank : tu paies encore ta tenue de compte ?",
  [("<em>Parrainage</em>", None), ("<em>BoursoBank</em> :", None), ("tu paies encore", None), ("ta tenue", None), ("de compte ?", None)]),
 ("Imagine : Léo demande ça à Sam.",
  [("<em>Imagine</em> :", None), ("Léo demande ça", None), ("à Sam.", None)]),
 ("Sam : chez Bourso Bank, la tenue de compte est gratuite.",
  [("<em>Sam</em> :", None), ("chez BoursoBank,", None), ("la tenue de compte", None), ("est <em>gratuite</em>.", None)]),
 ("Léo : je vais comparer les tarifs, merci !",
  [("<em>Léo</em> :", None), ("je vais comparer", None), ("les <em>tarifs</em>,", None), ("merci !", None)]),
 ("Pour ouvrir chez Bourso Bank, je peux te parrainer : écris-moi.",
  [("Pour ouvrir", None), ("chez <em>BoursoBank</em>,", None), ("je peux te parrainer,", None), ("<em>écris-moi</em>.", None)]),
 ("Une fois client, toi aussi tu pourras parrainer tes amis. Bourso Bank prévoit une prime par ami qui remplit les conditions.",
  [("Une fois client,", None), ("tu pourras parrainer", None), ("tes amis.", None), ("Une prime par ami", None), ("qui remplit", None), ("les conditions.", None)]),
]
SPLITS = [(0.0, 2.79), (3.39, 5.48), (5.92, 8.93), (9.44, 11.68), (12.31, 15.43), (15.9, 21.88)]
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
.bub{font-size:44px !important;white-space:normal !important;max-width:760px;line-height:1.2;position:relative !important;width:max-content}
.mention{font-size:27px !important;width:800px !important}
'''


BANNER = '<div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>'

COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage BoursoBank : conditions consultées le 22/12/2026 sur boursobank.com. '
        '<b>Lien de parrainage : je touche une prime.</b>')

BODY = BANNER + '''
  <div class="scene" data-s="0">
   <div class="kw">Parrainage <b>BoursoBank</b></div>
''' + lab(110, 450, -3, "TU PAIES ENCORE", 'dark', size=84) + lab(160, 580, 4, 'TA TENUE DE COMPTE ?', 'red', size=88) + \
    perso(395, 880, 1.35, '#8d5bd6', 'open', 'hip', look=0, jump=True) + '''
  </div>
  <div class="scene" data-s="1" data-in="right">
''' + lab(110, 330, -3, "IMAGINE", 'blue', g='1.0', fx='pop', size=120) + \
    perso(110, 760, 1.0, '#2f6fe2', 'smile', 'point', look=1, g='1.1', fx='pop') + perso(640, 760, 1.0, '#e2452f', 'smile', 'wave', look=-1, g='1.2', fx='pop', wave=True) + '''
   <div class="abs" style="left:90px;top:520px" data-g="1.1" data-fx="left"><div class="pp bub you">Tu paies encore ta tenue de compte ?</div></div>
  </div>
  <div class="scene" data-s="2" data-in="left">
   <div class="abs" style="left:90px;top:340px" data-g="2.0" data-fx="left"><div class="pp bub you">Tu paies encore ta tenue de compte ?</div></div>
   <div class="abs" style="left:250px;top:560px" data-g="2.1" data-fx="right"><div class="pp bub me">Chez BoursoBank, elle est gratuite</div></div>
   <div class="abs" style="left:300px;top:800px" data-g="2.3" data-fx="up"><div class="pp note" style="transform:rotate(-2deg)"><span class="ck">✓</span>tenue de compte</div></div>
''' + perso(120, 1000, 0.9, '#e2452f', 'smile', 'up', look=1, jump=True) + '''
  </div>
  <div class="scene" data-s="3" data-in="up">
   <div class="abs" style="left:250px;top:340px" data-g="3.0" data-fx="right"><div class="pp bub me">Je vais comparer les tarifs, merci !</div></div>
''' + lab(120, 640, -3, "COMPARE", 'dark', g='3.2', fx='pop', size=100) + lab(260, 790, 3, 'LES TARIFS', 'red', g='3.2', fx='stamp', size=100) + \
    perso(680, 1000, 0.95, '#2f6fe2', 'open', 'up', look=-1, jump=True) + '''
  </div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="abs" style="left:90px;top:340px" data-g="4.0" data-fx="left"><div class="pp bub you">Tu peux me parrainer ?</div></div>
   <div class="abs" style="left:290px;top:490px" data-g="4.2" data-fx="right"><div class="pp bub me">Oui, écris-moi 🤝</div></div>
''' + perso(700, 880, 0.9, '#2e9e5b', 'smile', 'wave', look=-1, wave=True) + '''
  </div>
  <div class="scene" data-s="5" data-in="pop">
''' + lab(90, 330, -2, 'UNE FOIS CLIENT', 'dark', g='5.0', fx='pop', size=96) + perso(380, 520, 1.0, '#8d5bd6', 'smile', 'up', look=0, g='5.1', fx='pop', jump=True) + '''
   <div class="abs" style="left:110px;top:800px" data-g="5.3" data-fx="up"><div class="pp note" style="transform:rotate(-1deg)">à chaque ami, ses conditions</div></div>
   <div class="mention" style="top:1060px;left:140px;z-index:3">''' + COND + '''</div>
  </div>
'''
