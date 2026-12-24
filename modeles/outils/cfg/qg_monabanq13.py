import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_explainer import *
import qg_explainer as _qe
# Vidéo QG du 24/12/2026 : Monabanq, S6 « Ce que personne ne te dit », style X variante « carnet à spirale bleu nuit », mascotte « Allo » (combiné rouge corail, casque).
# Anti-ban (version 12/12) : aucun montant écrit, un seul montant dit à l'oral (prime parrain « jusqu'à cinquante euros », phrase de fin), « prime » jamais dit.
# Voix : Clémence (gradium). Source : https://www.monabanq.com/fr/parrainage.html lue le 24/12/2026.
NAME = 'qg_monabanq13'
TITLE = 'QG Monabanq S6 carnet'
GAP = 0.12
TAIL = 0.8
MINLEN = 1.2
ROOT = ':root{--bg:#0b1530}'
LINES = [
 ("Parrainage Monabanq : ce que personne ne te dit.",
  [("<em>Parrainage Monabanq</em> :", None), ("ce que personne", None), ("ne te dit.", None)]),
 ("Le service client répond même le samedi.",
  [("Le <em>service client</em>", None), ("répond même", None), ("le <em>samedi</em>.", None)]),
 ("L'appel ne coûte rien.",
  [("L'appel", None), ("ne coûte <em>rien</em>.", None)]),
 ("Tu peux aussi les joindre par tchat.",
  [("Tu peux aussi", None), ("les joindre", None), ("par <em>tchat</em>.", None)]),
 ("Et ton compte entre dans la garantie des dépôts.",
  [("Et ton compte entre", None), ("dans la <em>garantie</em>", None), ("des dépôts.", None)]),
 ("Si tu veux ouvrir chez Monabanq, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>Monabanq</em>,", None), ("je peux te parrainer :", None), ("<em>écris-moi</em>.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer tes amis : Monabanq verse jusqu'à cinquante euros par ami qui remplit les conditions.",
  [("Et une fois client,", None), ("toi aussi", None), ("tu pourras parrainer", None), ("tes amis :", None), ("Monabanq verse", None), ("jusqu'à…", "jusqu'à cinquante euros"), ("par ami qui remplit", None), ("les <em>conditions</em>.", None)]),
]
SPLITS = [(0.0, 2.5), (2.95, 5.3), (5.5, 7.0), (7.15, 8.8), (9.2, 11.3), (11.6, 14.8), (15.1, 22.0)]

CSS = '''
html,body,#stage{background:#0b1530}
#bgtex{background:
  radial-gradient(circle at 36px 50%,#0b1530 0 15px,#c8d0ee 16px 19px,transparent 20px) 0 0/80px 110px repeat-y,
  radial-gradient(46% 30% at 47% 46%,rgba(255,122,89,.17),rgba(255,122,89,0) 70%),
  radial-gradient(circle,rgba(200,210,255,.09) 2.6px,transparent 3.2px) 0 0/40px 40px,
  linear-gradient(180deg,#17285a 0%,#0b1530 100%)}
#sub{background:rgba(8,16,40,.94);border-color:rgba(255,122,89,.55)}
#sub em{color:#ffc9b8}
.xt .l2{color:#ffc9b8}
.uline path{stroke:#ff7a59}
.lab em{color:#ffc9b8}
.ment{position:absolute;left:70px;top:208px;width:800px;padding:9px 20px;border-radius:18px;background:rgba(244,239,228,.95);color:#17285a;font:800 30px/1.3 Inter;text-align:center;z-index:12}
.stp{position:absolute;left:80px;display:flex;align-items:center;gap:22px;font:800 52px/1.1 Inter;white-space:nowrap;color:#f4efe4}
.stp b{display:inline-flex;align-items:center;justify-content:center;width:92px;height:92px;border-radius:50%;background:#ff7a59;color:#0b1530;font:400 58px Anton;flex:none}
.stp em{font-style:normal;color:#ffc9b8}
.stp.dim{opacity:.38}
.env{position:absolute;width:300px;height:200px;background:#f4efe4;border-radius:20px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.env:before{content:'';position:absolute;left:0;top:0;border-left:150px solid transparent;border-right:150px solid transparent;border-top:110px solid #e6dcc8}
.env span{position:absolute;left:0;right:0;bottom:18px;text-align:center;font:400 40px Anton;color:#17285a;letter-spacing:2px}
.ck{position:absolute;font:800 40px Inter;color:#f4efe4;white-space:nowrap}
.ck i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:62px;height:62px;border-radius:16px;background:#3fae74;color:#fff;margin-right:18px;font-size:40px}
.link{position:absolute;left:150px;width:640px;padding:28px 0;border-radius:60px;background:#f4efe4;color:#17285a;text-align:center;font:400 78px/1 Anton;letter-spacing:2px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.link small{display:block;font:700 28px Inter;color:#8a96c8;letter-spacing:0;margin-top:10px}
.fr{position:absolute;width:150px;text-align:center}
.fr .ok{display:inline-block;margin-top:6px;font:800 26px Inter;color:#0b1530;background:#3fae74;border-radius:20px;padding:4px 14px}
.lim{position:absolute;left:110px;width:720px;border:6px solid #ff7a59;border-radius:34px;padding:22px 26px;text-align:center;background:rgba(8,16,40,.7)}
.lim .a{font:400 80px/1 Anton;color:#f4efe4}
.lim .b{font:800 36px Inter;color:#ffc9b8;margin-top:8px}
.lim .c{font:700 28px Inter;color:#c8d0ee;margin-top:6px}
.bd{font-size:66px}
.bd em{color:#d4482a}
.no{position:absolute;font:400 70px Anton;color:#ff7a59;border:8px solid #ff7a59;border-radius:20px;padding:4px 26px;rotate:-8deg;white-space:nowrap}
.qbox{position:absolute;left:80px;width:770px;background:#f4efe4;color:#17285a;border-radius:40px;padding:34px 30px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.55)}
.qbox .q{font:400 84px/1.04 Anton;text-transform:uppercase}
.qbox .c{font:800 38px Inter;color:#d4482a;margin-top:14px}
.inp{position:absolute;left:80px;width:770px;height:96px;border-radius:48px;background:rgba(244,239,228,.12);border:3px solid rgba(244,239,228,.35);font:600 34px/90px Inter;color:#c8d0ee;padding-left:36px}
.inp .cur{display:inline-block;width:4px;height:40px;background:#ffc9b8;vertical-align:middle;margin-left:6px}
.chat{border-color:rgba(255,122,89,.45);background:#101e45}
.chat .hd{background:#17285a}
.msg.me{background:#ff7a59}
.scarf{position:absolute}



.pcard{position:absolute;left:150px;width:680px;padding:36px 20px 30px;border-radius:44px;background:#f4efe4;color:#17285a;text-align:center;box-shadow:0 22px 50px rgba(0,0,0,.55);rotate:-3deg}
.pcard .ok{display:inline-flex;align-items:center;justify-content:center;width:150px;height:150px;border-radius:50%;background:#3fae74;color:#fff;font:400 100px Anton}
.pcard .t{font:400 84px/1.05 Anton;margin-top:12px;text-transform:uppercase}
.cl{position:absolute;left:100px;width:800px;display:flex;align-items:center;gap:22px;font:800 46px/1.1 Inter;color:#f4efe4;white-space:nowrap}
.cl i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:70px;height:70px;border-radius:18px;background:#3fae74;color:#fff;font-size:44px;flex:none}

.kw{position:absolute;left:0;width:930px;top:128px;text-align:center;font:800 36px Inter;color:#ffc9b8;letter-spacing:1px;z-index:12}

.bd{font-size:66px}
'''

# Allo : combiné téléphonique corail à casque, repris de la mascotte Sou (corps carré arrondi, couleurs différentes)
def allo(*a, **k):
    m = _qe.mascot(*a, **k, name='ALLO')
    for x, y in (('#fff0b3', '#ffe1d8'), ('#e3bf4c', '#ff7a59'), ('#9c7716', '#b8402a'), ('#8a6a12', '#8a2d1b')):
        m = m.replace(x, y)
    m = m.replace('<circle cx="150" cy="150" r="126" style="fill:url(#cg);stroke:#8a2d1b;stroke-width:9"/>',
                  '<rect x="34" y="26" width="232" height="250" rx="70" style="fill:url(#cg);stroke:#8a2d1b;stroke-width:9"/>')
    m = m.replace('<circle cx="150" cy="150" r="102" style="fill:none;stroke:rgba(138,106,18,.55);stroke-width:5;stroke-dasharray:4 9"/>',
                  '<rect x="54" y="46" width="192" height="210" rx="52" style="fill:none;stroke:rgba(138,45,27,.5);stroke-width:5;stroke-dasharray:4 9"/>')
    head = ('<path d="M40 130 Q40 -4 150 -4 Q260 -4 260 130" style="fill:none;stroke:#f4efe4;stroke-width:14;stroke-linecap:round"/>'
            '<rect x="22" y="104" width="34" height="64" rx="14" style="fill:#f4efe4;stroke:#8a2d1b;stroke-width:5"/>'
            '<rect x="244" y="104" width="34" height="64" rx="14" style="fill:#f4efe4;stroke:#8a2d1b;stroke-width:5"/>'
            '<path d="M262 160 Q268 214 214 222" style="fill:none;stroke:#f4efe4;stroke-width:8;stroke-linecap:round"/><circle cx="208" cy="222" r="11" style="fill:#f4efe4"/>')
    i = m.rindex('</g></svg>')
    return m[:i] + head + m[i:]

COND = ('<b>Offre soumise aux conditions en vigueur</b> (monabanq.com, lu le 24/12/2026). <b>Lien de parrainage : je touche une prime.</b>')
MENT = '<div class="ment">Lien de parrainage : je touche une prime · Offre soumise à conditions</div><div class="kw">parrainage Monabanq</div>'
PILL = 'background:#ff7a59;color:#0b1530'

BODY = MENT + '''
  <div class="scene" data-s="0">''' + xtitle('Ce que personne', 'ne te dit', 330, g_line='0.1', s1=100, s2=108, uw=700) + \
    allo(330, 700, 1.05, 'open', 'up', 'jump', 'up') + '''
   <div class="pill" style="left:150px;top:1120px;%s" data-g="0.2" data-fx="stamp">sur Monabanq</div></div>
  <div class="scene" data-s="1" data-in="right">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 70px/1 Anton;text-transform:uppercase" data-g="1.0" data-fx="up">le service client</div>''' % PILL + \
    icon('phone', 330, 520, 380, '1.0', 'pop', -5) + '''
   <div class="pill" style="left:230px;top:960px;%s" data-g="1.2" data-fx="stamp">même le samedi</div>''' % PILL + \
    allo(360, 1070, 0.7, 'smile', 'hip', 'idle', '', '1.1', 'pop') + '''</div>
  <div class="scene" data-s="2" data-in="up">
   <div class="lab" style="left:0;width:930px;top:380px;font:400 84px/1 Anton;text-transform:uppercase" data-g="2.0" data-fx="up">l'appel ne coûte rien</div>''' + \
    icon('phone', 130, 600, 330, '2.0', 'pop', -6) + icon('card', 540, 640, 290, '2.1', 'pop', 6) + \
    allo(340, 1060, 0.75, 'o', 'point', 'jump', 'up', '2.1', 'pop') + '''</div>
  <div class="scene" data-s="3" data-in="right">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 70px/1 Anton;text-transform:uppercase" data-g="3.0" data-fx="up">ou par tchat</div>
   <div class="chat" style="top:520px;height:560px"><div class="hd"><div class="av"></div><div><div class="nm">Conseiller</div><div class="st">en ligne</div></div></div>
    <div class="msg me" style="top:170px" data-g="3.1" data-fx="pop">Bonjour, une question</div>
    <div class="dots" style="top:330px" data-g="3.2" data-fx="pop"><i></i><i></i><i></i></div></div>''' + \
    allo(340, 1130, 0.6, 'smile', 'up', 'idle', '', '3.2', 'pop') + '''</div>
  <div class="scene" data-s="4" data-in="up">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="4.0" data-fx="up">ton compte est protégé</div>''' + \
    icon('bank', 330, 560, 380, '4.0', 'pop', 0) + '''
   <div class="pill" style="left:150px;top:1000px;%s" data-g="4.1" data-fx="stamp">garantie des dépôts</div>''' % PILL + \
    allo(360, 1110, 0.62, 'smile', 'point', 'idle', '', '4.2', 'pop') + '''</div>
  <div class="scene" data-s="5" data-in="up">
   <div class="chat" style="top:340px;height:700px"><div class="hd"><div class="av"></div><div><div class="nm">@htm.invest</div><div class="st">parrainage Monabanq</div></div></div>
    <div class="msg me" style="top:180px" data-g="5.0" data-fx="pop">Je veux un compte<span class="tm">lu ✓✓</span></div>
    <div class="dots" style="top:350px" data-g="5.1" data-fx="pop"><i></i><i></i><i></i></div>
    <div class="msg you" style="top:350px" data-g="5.2" data-fx="pop">Je peux te parrainer 🤝</div></div>
   <div class="cond" style="top:1080px;color:#c8d0ee">''' + COND + '''</div></div>
  <div class="scene" data-s="6" data-in="up">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="6.1" data-fx="up">une fois client</div>
   <div class="link" style="top:600px" data-g="6.2" data-fx="pop">Parrainer<small>un espace dans ton espace client</small></div>''' + \
    allo(340, 960, 0.8, 'smile', 'point', 'jump', 'up', '6.3', 'pop') + '''
   <div class="cond" style="top:1180px;color:#c8d0ee">''' + COND + '''</div></div>
'''
