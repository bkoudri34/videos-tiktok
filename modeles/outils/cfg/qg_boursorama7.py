import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_collage import *
# Vidéo QG du 08/12/2026 : BoursoBank, format F18 « Parraine à ton tour » (8e F18 en QG), style C « Collage en papier découpé »,
# variante bleu ciel (personnages sans couronne ; rangée de 5 amis en papier).
# Règles anti-bannissement : AUCUN montant écrit ; bandeau permanent ; un seul niveau ; « plafond fixé par la banque » en mots.
# Source (boursobank.com/bon-plan/parrainage-boursobank, consultée le 08/12/2026) : parrain récompensé « dans la limite de 20 primes
# parrainage sur 12 mois glissants » (dit à l'oral) ; montant de la prime parrain = « offre en cours », non publié -> aucun total.
# Voix : Louis (smallest lightning_v3.1_pro, speed 1.0, atempo 0.9), une synthèse par réplique.
NAME = 'qg_boursorama7'
TITLE = 'QG BoursoBank F18 collage ciel'
ROOT = root('#7cc4e8')
LINES = [
 ("Parrainage BoursoBank : et si c'était toi, le parrain ?",
  [("<em>Parrainage</em>", None), ("<em>BoursoBank</em> :", None), ("et si c'était toi,", None), ("le <em>parrain</em> ?", None)]),
 ("Je t'invite, tu ouvres ton compte, tu remplis les conditions.",
  [("Je t'<em>invite</em>,", None), ("tu ouvres ton compte,", None), ("tu remplis", None), ("les <em>conditions</em>.", None)]),
 ("Une fois client, tu as ton propre lien.",
  [("Une fois <em>client</em>,", None), ("tu as ton propre <em>lien</em>.", None)]),
 ("Chaque ami qui remplit les conditions déclenche une prime, dans la limite fixée par la banque : vingt sur douze mois. Ce n'est pas garanti.",
  [("Chaque <em>ami</em>", None), ("qui remplit les conditions", None), ("déclenche une <em>prime</em>,", None), ("dans la limite", None), ("fixée par la banque", None), ("sur 12 mois.", None), ("Ce n'est <em>pas garanti</em>.", None)]),
 ("Et moi, je ne touche rien sur les amis de mes filleuls.",
  [("Et moi,", None), ("je ne touche <em>rien</em>", None), ("sur les amis", None), ("de mes filleuls.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi", None), ("en <em>privé</em>.", None)]),
 ("Tu inviterais qui en premier ? Dis-le en commentaire.",
  [("Tu inviterais qui", None), ("en <em>premier</em> ?", None), ("Dis-le en <em>commentaire</em>.", None)]),
]
SPLITS = [(0.3, 3.25), (3.75, 7.122), (7.622, 9.573), (10.073, 16.822), (17.322, 20.225), (20.725, 23.048), (23.548, 26.147)]
GAP = 0.2
TAIL = 1.4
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


COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage BoursoBank : conditions consultées le 08/12/2026 sur boursobank.com ; '
        'prime parrain selon l\'offre en cours, plafond fixé par la banque. Un seul niveau. <b>Lien de parrainage : je touche une prime.</b>')

BODY = BANNER + '''
  <div class="scene" data-s="0">
   <div class="kw">Parrainage <b>BoursoBank</b></div>
''' + lab(110, 450, -3, "ET SI C'ÉTAIT", 'dark', size=84) + lab(300, 580, 4, 'TOI ?', 'red', size=130) + \
    perso(395, 800, 1.35, '#e2452f', 'open', 'up', look=0, jump=True) + lab(750, 780, 8, 'PARRAIN', 'blue', g='0.3', fx='pop', size=70) + '''
  </div>
  <div class="scene" data-s="1" data-in="right">
''' + lab(110, 320, -3, "JE T'INVITE", 'dark', g='1.0', fx='pop', size=96) + lab(300, 440, 3, 'TU OUVRES TON COMPTE', 'blue', g='1.1', fx='pop', size=60) + \
    perso(110, 650, 1.0, '#2f6fe2', 'smile', 'wave', look=1, wave=True) + '''
   <div class="abs" style="left:380px;top:700px" data-g="1.2" data-fx="up"><div class="pp note" style="transform:rotate(-2deg)"><span class="ck">✓</span>pièces justificatives</div></div>
   <div class="abs" style="left:380px;top:830px" data-g="1.3" data-fx="up"><div class="pp note" style="transform:rotate(1.5deg)"><span class="ck">✓</span>conditions remplies</div></div>
''' + lab(380, 1000, -2, 'ET TU REMPLIS', 'red', g='1.3', fx='pop', size=56) + '''
  </div>
  <div class="scene" data-s="2" data-in="left">
''' + lab(120, 330, 2, 'UNE FOIS CLIENT', 'dark', g='2.0', fx='stamp', size=90) + '''
   <div class="env pp" style="left:300px;top:560px;transform:rotate(-4deg)" data-g="2.1" data-fx="pop"><div class="w">TON LIEN</div></div>
''' + lab(130, 860, -3, 'TON PROPRE LIEN 🔗', 'blue', g='2.2', fx='stamp', size=70) + perso(700, 900, 0.95, '#2e9e5b', 'smile', 'up', look=-1, jump=True) + '''
  </div>
  <div class="scene" data-s="3" data-in="up">
''' + lab(90, 320, -2, 'TES AMIS', 'dark', g='3.0', fx='pop', size=96) + \
    ''.join(perso(60 + k * 180, 520, 0.55, ['#e2452f', '#2f6fe2', '#2e9e5b', '#8d5bd6', '#f08a24'][k], 'smile', 'up', look=0, g='3.1', fx='pop') for k in range(5)) + '''
   <div class="abs" style="left:90px;top:800px" data-g="3.2" data-fx="up"><div class="pp note" style="transform:rotate(-1deg)"><span class="ck">✓</span>chacun remplit les conditions</div></div>
''' + lab(120, 930, 3, 'PLAFOND FIXÉ', 'red', g='3.4', fx='stamp', size=78) + lab(250, 1060, -2, 'PAR LA BANQUE', 'dark', g='3.5', fx='stamp', size=70) + '''
   <div class="abs" style="left:150px;top:1200px" data-g="3.6" data-fx="fade"><div class="pp pill" style="font-size:30px">prime si conditions remplies · pas garanti</div></div>
  </div>
  <div class="scene" data-s="4" data-in="pop">
''' + lab(90, 330, -3, 'LES AMIS DE', 'dark', g='4.0', fx='pop', size=84) + lab(190, 450, 3, 'MES FILLEULS ?', 'blue', g='4.0', fx='pop', size=84) + \
    lab(200, 700, -6, 'RIEN POUR MOI', 'red', g='4.2', fx='stamp', size=84) + perso(130, 900, 1.1, '#2f6fe2', 'flat', 'shrug', look=0) + '''
   <div class="abs" style="left:440px;top:960px" data-g="4.3" data-fx="up"><div class="pp note" style="transform:rotate(2deg)">un seul niveau :<br><b>toi → tes amis</b></div></div>
  </div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="abs" style="left:90px;top:340px" data-g="5.0" data-fx="left"><div class="pp bub you">Tu peux me parrainer ?</div></div>
   <div class="abs" style="left:290px;top:490px" data-g="5.2" data-fx="right"><div class="pp bub me">Oui, écris-moi en privé 🤝</div></div>
''' + perso(700, 780, 0.9, '#2f6fe2', 'smile', 'wave', look=-1, wave=True) + '''
  </div>
  <div class="scene" data-s="6" data-in="pop">
''' + lab(90, 320, -2, 'TU INVITERAIS', 'dark', g='6.0', fx='pop', size=92) + lab(240, 450, 3, 'QUI EN PREMIER ?', 'red', g='6.0', fx='pop', size=84) + '''
   <div class="abs" style="left:200px;top:640px" data-g="6.2" data-fx="up"><div class="pp note" style="transform:rotate(-1deg)">💬 Dis-le en commentaire</div></div>
''' + perso(700, 900, 0.9, '#2e9e5b', 'open', 'up', look=-1, jump=True) + '''
   <div class="mention" style="top:1110px;width:600px;z-index:3">''' + COND + '''</div>
  </div>
'''
