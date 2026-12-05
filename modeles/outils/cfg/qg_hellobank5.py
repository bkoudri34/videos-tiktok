import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_collage import *
# Vidéo QG du 05/12/2026, vidéo 2 : Hello bank. Format F14 « Pourquoi la banque te paie ». Style C « Collage POV en papier découpé »,
# variante terracotta (fond #e98f6b), personnages sans couronne (accessoires : lunettes de papier / bonnet).
# Règles anti-bannissement : AUCUN montant écrit ni à l'écran ni dans les sous-titres ; aucun chiffre de coût de pub ; bandeau de
# mentions permanent ; pas de faux virement ni d'argent à l'image ; « offre soumise à conditions ».
# Source : https://www.hellobank.fr/fr/votre-offre-parrainage/ (consultée le 05/12/2026) : « avant 08/12/2026 à 15h (date de fin de
# l'opération) », ouverture définitive au plus tard le 08/01/2027 ; aucun montant dit ni écrit dans cette vidéo.
# Voix : Manon (cartesia sonic-3.5, speed 1.15), une synthèse par réplique, pauses internes 0,18 s, atempo 1.0.
NAME = 'qg_hellobank5'
TITLE = 'QG Hello bank pourquoi la banque te paie'
ROOT = root('#e98f6b')
LINES = [
 ("Parrainage Hello bank : pourquoi la banque te paie pour ouvrir un compte ?",
  [("<em>Parrainage</em>", None), ("<em>Hello bank</em> :", None), ("pourquoi la banque", None), ("te paie", None), ("pour ouvrir un compte ?", None)]),
 ("Arnaque ? Non. Une banque paie très cher pour trouver des clients : pubs, affiches, influenceurs.",
  [("Arnaque ?", None), ("<em>Non</em>.", None), ("Une banque paie", None), ("<i>très cher</i>", None), ("pour trouver des clients :", None), ("pubs,", None), ("affiches,", None), ("influenceurs.", None)]),
 ("Avec le parrainage, elle donne cet argent à toi, le filleul, et à celui qui te parraine.",
  [("Avec le <em>parrainage</em>,", None), ("elle donne", None), ("cet <i>argent</i>", None), ("à toi, le filleul,", None), ("et à celui", None), ("qui te parraine.", None)]),
 ("Elle espère que tu restes client et que tu prennes d'autres services.",
  [("Elle espère", None), ("que tu restes <em>client</em>", None), ("et que tu prennes", None), ("d'autres <i>services</i>.", None)]),
 ("Chacun y trouve son compte, si tu remplis les conditions.",
  [("Chacun", None), ("y trouve <em>son compte</em>,", None), ("si tu remplis", None), ("les <em>conditions</em>.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi", None), ("en <em>privé</em>.", None)]),
]
SPLITS = [(0.0, 3.602), (4.102, 9.856), (10.356, 15.728), (16.228, 19.823), (20.323, 23.302), (23.802, 26.691)]
GAP = 0.2
TAIL = 1.0
MINLEN = 1.0
JS = STOP_JS


def crown(x, y, s=1.0, g=None):
    a = f' data-g="{g}" data-fx="pop"' if g else ''
    return (f'<svg class="pp" style="left:{x}px;top:{y}px" width="{int(120*s)}" height="{int(80*s)}" viewBox="0 0 120 80"{a}>'
            '<path d="M6 74 L12 18 L38 46 L60 6 L82 46 L108 18 L114 74 Z" fill="#ffd84a" stroke="#1b1a17" stroke-width="5" stroke-linejoin="round"/>'
            '<circle cx="60" cy="58" r="8" fill="#e2452f"/></svg>')


def strip(x, y, w, rot):
    return f'<div class="pp strip" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)"></div>'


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

def specs(x, y, s=1.0):
    return (f'<svg class="pp" style="left:{x}px;top:{y}px" width="{int(150*s)}" height="{int(60*s)}" viewBox="0 0 150 60">'
            '<circle cx="36" cy="30" r="24" fill="none" stroke="#1b1a17" stroke-width="6"/><circle cx="114" cy="30" r="24" fill="none" stroke="#1b1a17" stroke-width="6"/>'
            '<path d="M60 30 L90 30" stroke="#1b1a17" stroke-width="6"/></svg>')

BODY = BANNER + '''
  <div class="scene" data-s="0">
   <div class="kw">Parrainage <b>Hello bank</b></div>
''' + lab(110, 450, -3, 'POURQUOI LA BANQUE', 'dark', size=84) + lab(300, 580, 4, 'TE PAIE ?', 'red', size=120) + \
    perso(395, 800, 1.35, '#2f6fe2', 'open', 'up', look=0, jump=True) + lab(740, 760, 8, '?', 'blue', g='0.3', fx='pop', size=120) + lab(120, 1100, -6, '?', 'blue', g='0.3', fx='pop', size=110) + '''
  </div>
  <div class="scene" data-s="1" data-in="right">
''' + lab(110, 320, -3, 'ARNAQUE ?', 'dark', g='1.0', fx='pop', size=100) + lab(430, 450, 5, 'NON', 'green', g='1.1', fx='stamp', size=130) + \
    perso(110, 650, 1.0, '#e2452f', 'flat', 'shrug', look=1) + '''
   <div class="abs" style="left:420px;top:700px" data-g="1.2" data-fx="up"><div class="pp note" style="transform:rotate(-2deg)">la banque <b>paie</b><br>pour trouver des clients</div></div>
''' + lab(430, 830, 3, 'PUBS', 'blue', g='1.5', fx='pop', size=70) + lab(430, 950, -3, 'AFFICHES', 'red', g='1.6', fx='pop', size=70) + lab(430, 1070, 2, 'INFLUENCEURS', 'dark', g='1.7', fx='pop', size=64) + '''
  </div>
  <div class="scene" data-s="2" data-in="left">
''' + lab(90, 320, 2, 'LA BANQUE DONNE', 'dark', g='2.0', fx='pop', size=84) + lab(120, 460, -2, 'CETTE SOMME À…', 'red', g='2.2', fx='pop', size=70) + \
    perso(100, 640, 1.0, '#2e9e5b', 'smile', 'down', look=1, g='2.3') + perso(700, 640, 1.0, '#2f6fe2', 'smile', 'down', look=-1, g='2.4') + \
    lab(300, 740, -3, 'LA BANQUE', 'dark', g='2.1', fx='stamp', size=60) + \
    lab(90, 1000, -3, 'TOI · LE FILLEUL', 'green', g='2.3', fx='pop', size=50) + lab(560, 1000, 3, 'LE PARRAIN', 'blue', g='2.5', fx='pop', size=56) + '''
   <div class="abs" style="left:180px;top:1130px" data-g="2.5" data-fx="up"><div class="pp note" style="transform:rotate(1deg);font-size:30px">prime si conditions remplies</div></div>
  </div>
  <div class="scene" data-s="3" data-in="up">
''' + lab(130, 330, -3, 'ELLE ESPÈRE…', 'dark', g='3.0', fx='pop', size=96) + \
    perso(400, 760, 1.25, '#2f6fe2', 'smile', 'hip', look=0) + specs(468, 706, 1.0) + \
    lab(90, 500, 3, 'UN CLIENT FIDÈLE', 'blue', g='3.1', fx='stamp', size=70) + lab(120, 1100, -4, "D'AUTRES SERVICES", 'red', g='3.3', fx='stamp', size=64) + '''
  </div>
  <div class="scene" data-s="4" data-in="pop">
''' + lab(100, 340, -3, 'CHACUN Y TROUVE', 'dark', g='4.0', fx='stamp', size=96) + lab(300, 480, 3, 'SON COMPTE', 'green', g='4.1', fx='stamp', size=110) + '''
   <div class="abs" style="left:150px;top:690px" data-g="4.2" data-fx="up"><div class="pp note" style="transform:rotate(-1deg)"><span class="ck">✓</span>si tu remplis les conditions</div></div>
   <div class="abs" style="left:150px;top:820px" data-g="4.3" data-fx="pop"><div class="pp pill" style="font-size:32px">⏳ offre Hello bank jusqu'au 08/12, 15 h</div></div>
''' + perso(130, 960, 1.0, '#2e9e5b', 'smile', 'up', look=1, jump=True) + perso(740, 980, 0.95, '#2f6fe2', 'smile', 'up', look=-1, jump=True) + '''
  </div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="abs" style="left:90px;top:340px" data-g="5.0" data-fx="left"><div class="pp bub you">Tu peux me parrainer ?</div></div>
   <div class="abs" style="left:290px;top:490px" data-g="5.2" data-fx="right"><div class="pp bub me">Oui, écris-moi en privé 🤝</div></div>
''' + perso(700, 780, 0.9, '#2f6fe2', 'smile', 'wave', look=-1, wave=True) + '''
   <div class="mention" style="top:1110px;width:600px;z-index:3">Offre soumise aux conditions en vigueur. Parrainage Hello bank : prime selon l'offre en cours, versée sous conditions. Lien de parrainage : je touche une prime.</div>
  </div>
'''
