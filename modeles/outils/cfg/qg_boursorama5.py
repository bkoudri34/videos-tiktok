import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_explainer import *
# Vidéo QG du 04/12/2026 : BoursoBank. Format F18 « Parraine à ton tour » (4e F18 en QG, 1re BoursoBank, 1re en style X),
# style X « Explainer mascotte », variante « nuit pétrole » (fond bleu pétrole à points cuivrés + halo cuivre, au lieu de
# l'anthracite doré proche de la routine nuit & or) ; mascotte Sou avec une écharpe cuivre.
# Règles anti-bannissement du 26/11 : AUCUN montant écrit (écran, sous-titres), bandeau de mentions permanent en haut,
# un seul niveau (toi -> tes amis), 4 étapes animées, « plafond fixé par la banque » en mots.
# Conditions vérifiées le 04/12/2026 sur boursobank.com (aide en ligne, rubrique parrainage) :
#  - « la prime de parrainage versée au parrain est limitée à 20 versements sur une période de 12 mois glissants » (par personne) ;
#  - le montant de la prime parrain est « le montant de l'offre en cours » (affiché dans l'espace client, non public) -> aucun montant dit ;
#  - un filleul peut devenir parrain à son tour, sous réserve d'éligibilité.
# Pas de total (règle 6 : la prime parrain n'est pas publiée sur le site officiel).
# Voix : Etienne (cartesia sonic-3.5, speed 1.2 ; réplique 5 à speed 1.15), une synthèse par réplique, pauses internes à 0,18 s, atempo 0.95.
NAME = 'qg_boursorama5'
TITLE = 'QG BoursoBank F18 explainer petrole'
GAP = 0.25
TAIL = 1.2
MINLEN = 1.6
ROOT = ':root{--bg:#081719}'
LINES = [
 ("Parrainage BoursoBank : et si c'était toi, le parrain ?",
  [("<em>Parrainage BoursoBank</em> :", None), ("et si c'était <em>toi</em>,", None), ("le <em>parrain</em> ?", None)]),
 ("Je t'invite, tu ouvres ton compte et tu remplis les conditions.",
  [("Je t'<em>invite</em>,", None), ("tu ouvres ton compte", None), ("et tu remplis", None), ("les <em>conditions</em>.", None)]),
 ("Une fois client, tu as ton propre lien.",
  [("Une fois <em>client</em>,", None), ("tu as ton propre <em>lien</em>.", None)]),
 ("Chaque ami qui remplit les conditions, c'est une prime de la banque. Vingt au plus sur douze mois : plafond fixé par la banque.",
  [("Chaque <em>ami</em>", None), ("qui remplit les conditions,", None), ("c'est une <em>prime</em>", None), ("de la banque.", None),
   ("<em>20</em> au plus", None), ("sur 12 mois :", None), ("<em>plafond</em> fixé par la banque.", None)]),
 ("Et moi, je ne touche rien sur les amis de mes filleuls.",
  [("Et moi,", None), ("je ne touche <em>rien</em>", None), ("sur les amis de mes filleuls.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi en <em>privé</em>.", None)]),
 ("Tu inviterais qui en premier ? Dis-le en commentaire.",
  [("Tu inviterais qui", None), ("en <em>premier</em> ?", None), ("Dis-le en <em>commentaire</em>.", None)]),
]
SPLITS = [(0.3, 3.225), (3.725, 6.957), (7.457, 9.571), (10.071, 17.067), (17.567, 20.445), (20.945, 23.464), (23.964, 26.556)]

CSS = '''
html,body,#stage{background:#081719}
#bgtex{background:
  radial-gradient(46% 30% at 47% 46%,rgba(224,140,88,.17),rgba(224,140,88,0) 70%),
  radial-gradient(circle,rgba(240,190,140,.09) 2.6px,transparent 3.2px) 0 0/40px 40px,
  linear-gradient(180deg,#0f2b30 0%,#081719 100%)}
#sub{background:rgba(6,20,22,.94);border-color:rgba(224,140,88,.55)}
#sub em{color:#f0b27a}
.xt .l2{color:#f0b27a}
.uline path{stroke:#e08c58}
.lab em{color:#f0b27a}
.ment{position:absolute;left:70px;top:208px;width:800px;padding:9px 20px;border-radius:18px;background:rgba(244,239,228,.95);color:#0f2b30;font:800 30px/1.3 Inter;text-align:center;z-index:12}
.stp{position:absolute;left:80px;display:flex;align-items:center;gap:22px;font:800 52px/1.1 Inter;white-space:nowrap;color:#f4efe4}
.stp b{display:inline-flex;align-items:center;justify-content:center;width:92px;height:92px;border-radius:50%;background:#e08c58;color:#081719;font:400 58px Anton;flex:none}
.stp em{font-style:normal;color:#f0b27a}
.stp.dim{opacity:.38}
.env{position:absolute;width:300px;height:200px;background:#f4efe4;border-radius:20px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.env:before{content:'';position:absolute;left:0;top:0;border-left:150px solid transparent;border-right:150px solid transparent;border-top:110px solid #e6dcc8}
.env span{position:absolute;left:0;right:0;bottom:18px;text-align:center;font:400 40px Anton;color:#0f2b30;letter-spacing:2px}
.ck{position:absolute;font:800 40px Inter;color:#f4efe4;white-space:nowrap}
.ck i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:62px;height:62px;border-radius:16px;background:#3fae74;color:#fff;margin-right:18px;font-size:40px}
.link{position:absolute;left:150px;width:640px;padding:28px 0;border-radius:60px;background:#f4efe4;color:#0f2b30;text-align:center;font:400 78px/1 Anton;letter-spacing:2px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.link small{display:block;font:700 28px Inter;color:#4b6b70;letter-spacing:0;margin-top:10px}
.fr{position:absolute;width:150px;text-align:center}
.fr .ok{display:inline-block;margin-top:6px;font:800 26px Inter;color:#081719;background:#3fae74;border-radius:20px;padding:4px 14px}
.lim{position:absolute;left:110px;width:720px;border:6px solid #e08c58;border-radius:34px;padding:22px 26px;text-align:center;background:rgba(6,20,22,.7)}
.lim .a{font:400 80px/1 Anton;color:#f4efe4}
.lim .b{font:800 36px Inter;color:#f0b27a;margin-top:8px}
.lim .c{font:700 28px Inter;color:#b9c7c4;margin-top:6px}
.bd{font-size:66px}
.bd em{color:#c46a33}
.no{position:absolute;font:400 70px Anton;color:#ff7a59;border:8px solid #ff7a59;border-radius:20px;padding:4px 26px;rotate:-8deg;white-space:nowrap}
.qbox{position:absolute;left:80px;width:770px;background:#f4efe4;color:#0f2b30;border-radius:40px;padding:34px 30px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.55)}
.qbox .q{font:400 84px/1.04 Anton;text-transform:uppercase}
.qbox .c{font:800 38px Inter;color:#c46a33;margin-top:14px}
.inp{position:absolute;left:80px;width:770px;height:96px;border-radius:48px;background:rgba(244,239,228,.12);border:3px solid rgba(244,239,228,.35);font:600 34px/90px Inter;color:#b9c7c4;padding-left:36px}
.inp .cur{display:inline-block;width:4px;height:40px;background:#f0b27a;vertical-align:middle;margin-left:6px}
.chat{border-color:rgba(224,140,88,.45);background:#0d2226}
.chat .hd{background:#123036}
.msg.me{background:#e08c58}
.scarf{position:absolute}
'''

# écharpe cuivre de Sou, dessinée dans le corps de la mascotte (elle suit les sauts)
SCARF = ('<path d="M36 236 Q150 286 264 236 L266 266 Q150 318 34 266 Z" style="fill:#e08c58;stroke:#8f4a22;stroke-width:6"/>'
         '<path d="M196 272 L214 326 L240 316 L222 266 Z" style="fill:#c46a33;stroke:#8f4a22;stroke-width:6"/>'
         '<path d="M80 254 L86 282 M124 264 L128 294 M168 264 L170 294" style="stroke:#f4efe4;stroke-width:6;opacity:.55"/>')


def sou(*a, **k):
    m = mascot(*a, **k)
    i = m.rindex('</g></svg>')
    return m[:i] + SCARF + m[i:]


COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage BoursoBank, conditions consultées le 04/12/2026 sur boursobank.com : '
        'prime parrain selon l\'offre en cours, limitée à 20 versements sur 12 mois glissants (par personne) ; filleul éligible à '
        'l\'offre et sous réserve d\'acceptation du dossier. Un seul niveau. <b>Lien de parrainage : je touche une prime.</b>')

MENT = '<div class="ment">Lien de parrainage : je touche une prime · Offre soumise à conditions</div>'

BODY = MENT + '''
  <div class="scene" data-s="0">''' + xtitle('Parrainage BoursoBank', 'et si c\'était toi ?', 325, g_line='0.1', s1=84, s2=96, uw=640) + \
    sou(330, 640, 1.05, 'open', 'up', 'jump', 'up') + '''
   <div class="pill" style="left:285px;top:1060px;background:#e08c58;color:#081719" data-g="0.2" data-fx="stamp">toi, le parrain ?</div>
   <div class="lab" style="left:0;width:930px;top:1190px;font:700 30px Inter;color:#b9c7c4" data-g="0.1" data-fx="fade">4 étapes · un seul niveau</div></div>
  <div class="scene" data-s="1" data-in="right">
   <div class="stp" style="top:330px" data-g="1.0" data-fx="left"><b>1</b><span>je t'<em>invite</em></span></div>
   <div class="env" style="left:560px;top:290px;rotate:6deg" data-g="1.0" data-fx="pop"><span>INVITATION</span></div>
   <div class="stp" style="top:560px" data-g="1.1" data-fx="left"><b>2</b>tu ouvres ton compte</div>
   <div class="ck" style="left:200px;top:700px" data-g="1.2" data-fx="left"><i>✓</i>pièces justificatives</div>
   <div class="ck" style="left:200px;top:790px" data-g="1.3" data-fx="left"><i>✓</i>conditions remplies</div>''' + \
    sou(600, 880, 0.75, 'smile', 'pointl', 'idle', '', '1.1', 'pop') + '''</div>
  <div class="scene" data-s="2" data-in="up">
   <div class="stp" style="top:330px"><b>3</b><span>une fois <em>client</em></span></div>''' + icon('phone', 80, 500, 260, '2.0', 'pop', -8) + \
    sou(600, 520, 0.7, 'open', 'up', 'jump', 'up', '2.1', 'pop') + '''
   <div class="link" style="top:840px" data-g="2.1" data-fx="stamp">TON PROPRE LIEN 🔗<small>dans ton espace client</small></div></div>
  <div class="scene" data-s="3" data-in="right">
   <div class="stp" style="top:320px"><b>4</b><span>tu invites <em>tes amis</em></span></div>''' + \
    ''.join(icon('client', 70 + k * 165, 470, 150, f'3.{k // 2}', 'pop') for k in range(5)) + \
    ''.join(f'<div class="fr" style="left:{70 + k * 165}px;top:625px" data-g="3.{1 + k // 3}" data-fx="up"><span class="ok">✓ conditions</span></div>' for k in range(5)) + '''
   <div class="pill" style="left:195px;top:720px;background:#e08c58;color:#081719" data-g="3.2" data-fx="stamp">1 prime par ami</div>
   <div class="lim" style="top:880px" data-g="3.4" data-fx="fade"><div class="b">plafond fixé par la banque :</div><div class="c" style="font-size:36px;color:#f4efe4">20 parrainages récompensés sur 12 mois</div><div class="c">montant selon l'offre en cours · seulement si les conditions sont remplies</div></div></div>
  <div class="scene" data-s="4" data-in="up">''' + sou(80, 760, 1.0, 'flat', 'hip', 'idle', 'up') + '''
   <div class="bd" style="left:70px;top:330px;--tx:170px" data-g="4.0" data-fx="pop">Les amis de<br>mes filleuls ?</div>
   <div class="no" style="left:440px;top:860px;font-size:60px" data-g="4.0" data-fx="stamp">RIEN POUR MOI</div>
   <div class="lab" style="left:450px;top:1010px;width:430px;font-size:36px;white-space:normal" data-g="4.2" data-fx="fade">un seul niveau :<br><em>toi → tes amis</em></div></div>
  <div class="scene" data-s="5" data-in="up">
   <div class="env" style="left:300px;top:380px;width:340px;height:230px;rotate:-5deg" data-g="5.0" data-fx="pop"><span>EN PRIVÉ</span></div>
   <div class="lab" style="left:0;width:930px;top:700px;font:400 92px/1.05 Anton;text-transform:uppercase" data-g="5.1" data-fx="up">je te <em>parraine</em> ?</div>
   <div class="lab" style="left:0;width:930px;top:830px;font-size:44px" data-g="5.2" data-fx="fade">écris-moi en <em>message privé</em></div>''' + sou(380, 950, 0.6, 'smile', 'up', 'idle', '', '5.0', 'pop') + '''</div>
  <div class="scene" data-s="6" data-in="up">
   <div class="qbox" style="top:320px" data-g="6.0" data-fx="pop"><div class="q">Tu inviterais qui<br>en premier ?</div><div class="c">💬 Dis-le en commentaire</div></div>
   <div class="inp" style="top:720px" data-g="6.2" data-fx="up">Ajouter un commentaire…<span class="cur"></span></div>''' + \
    sou(380, 850, 0.6, 'open', 'up', 'jump', 'up', '6.1', 'pop') + '''
   <div class="cond" style="top:1080px;color:#b9c7c4">''' + COND + '''</div></div>
'''
