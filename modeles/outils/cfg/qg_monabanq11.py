import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_explainer import *
# Vidéo QG du 16/12/2026 : Monabanq, S4 « Pourquoi la banque en ligne propose du parrainage », style X variante « vert sapin », Sou à lunettes.
# Anti-ban (version 12/12) : aucun montant écrit, un seul montant dit à l'oral (prime parrain « jusqu'à cinquante euros », phrase de fin),
# « prime » jamais dit, offre seulement à la fin, bandeau légal permanent. Voix : Manon (smallest), speed 0.78.
# Source : https://www.monabanq.com/fr/parrainage.html lue le 16/12/2026 (parrain : jusqu'à 50 € selon le compte du filleul, 5 parrainages par an).
NAME = 'qg_monabanq11'
TITLE = 'QG Monabanq S4 explainer vert'
GAP = 0.12
TAIL = 0.8
MINLEN = 1.4
ROOT = ':root{--bg:#071c1a}'
LINES = [
 ("Parrainage Monabanq : pourquoi une banque en ligne en propose ?",
  [("<em>Parrainage Monabanq</em> :", None), ("pourquoi une banque", None), ("en ligne", None), ("en propose ?", None)]),
 ("La publicité coûte cher.",
  [("La <em>publicité</em>", None), ("coûte cher.", None)]),
 ("Alors elle préfère remercier le parrain et le filleul.",
  [("Alors elle préfère", None), ("<em>remercier</em>", None), ("le parrain", None), ("et le filleul.", None)]),
 ("Elle espère surtout que tu restes client.",
  [("Elle espère surtout", None), ("que tu <em>restes</em>", None), ("client.", None)]),
 ("Si tu veux ouvrir chez Monabanq, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>Monabanq</em>,", None), ("je peux te parrainer :", None), ("<em>écris-moi</em>.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer tes amis : Monabanq verse jusqu'à cinquante euros par ami qui remplit les conditions.",
  [("Et une fois client,", None), ("toi aussi", None), ("tu pourras parrainer", None), ("tes amis :", None), ("Monabanq verse", None), ("jusqu'à…", "jusqu'à cinquante euros"), ("par ami qui remplit", None), ("les <em>conditions</em>.", None)]),
]
SPLITS = [(0.0, 3.23), (3.47, 5.24), (5.38, 8.75), (8.78, 10.65), (10.91, 14.34), (14.74, 22.0)]

CSS = '''
html,body,#stage{background:#071c1a}
#bgtex{background:
  radial-gradient(46% 30% at 47% 46%,rgba(79,209,181,.17),rgba(79,209,181,0) 70%),
  radial-gradient(circle,rgba(150,235,215,.09) 2.6px,transparent 3.2px) 0 0/40px 40px,
  linear-gradient(180deg,#10403a 0%,#071c1a 100%)}
#sub{background:rgba(5,20,18,.94);border-color:rgba(79,209,181,.55)}
#sub em{color:#a8f0dc}
.xt .l2{color:#a8f0dc}
.uline path{stroke:#4fd1b5}
.lab em{color:#a8f0dc}
.ment{position:absolute;left:70px;top:208px;width:800px;padding:9px 20px;border-radius:18px;background:rgba(244,239,228,.95);color:#10403a;font:800 30px/1.3 Inter;text-align:center;z-index:12}
.stp{position:absolute;left:80px;display:flex;align-items:center;gap:22px;font:800 52px/1.1 Inter;white-space:nowrap;color:#f4efe4}
.stp b{display:inline-flex;align-items:center;justify-content:center;width:92px;height:92px;border-radius:50%;background:#4fd1b5;color:#071c1a;font:400 58px Anton;flex:none}
.stp em{font-style:normal;color:#a8f0dc}
.stp.dim{opacity:.38}
.env{position:absolute;width:300px;height:200px;background:#f4efe4;border-radius:20px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.env:before{content:'';position:absolute;left:0;top:0;border-left:150px solid transparent;border-right:150px solid transparent;border-top:110px solid #e6dcc8}
.env span{position:absolute;left:0;right:0;bottom:18px;text-align:center;font:400 40px Anton;color:#10403a;letter-spacing:2px}
.ck{position:absolute;font:800 40px Inter;color:#f4efe4;white-space:nowrap}
.ck i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:62px;height:62px;border-radius:16px;background:#3fae74;color:#fff;margin-right:18px;font-size:40px}
.link{position:absolute;left:150px;width:640px;padding:28px 0;border-radius:60px;background:#f4efe4;color:#10403a;text-align:center;font:400 78px/1 Anton;letter-spacing:2px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.link small{display:block;font:700 28px Inter;color:#6a9a90;letter-spacing:0;margin-top:10px}
.fr{position:absolute;width:150px;text-align:center}
.fr .ok{display:inline-block;margin-top:6px;font:800 26px Inter;color:#071c1a;background:#3fae74;border-radius:20px;padding:4px 14px}
.lim{position:absolute;left:110px;width:720px;border:6px solid #4fd1b5;border-radius:34px;padding:22px 26px;text-align:center;background:rgba(5,20,18,.7)}
.lim .a{font:400 80px/1 Anton;color:#f4efe4}
.lim .b{font:800 36px Inter;color:#a8f0dc;margin-top:8px}
.lim .c{font:700 28px Inter;color:#bfdcd5;margin-top:6px}
.bd{font-size:66px}
.bd em{color:#1f8f7a}
.no{position:absolute;font:400 70px Anton;color:#ff7a59;border:8px solid #ff7a59;border-radius:20px;padding:4px 26px;rotate:-8deg;white-space:nowrap}
.qbox{position:absolute;left:80px;width:770px;background:#f4efe4;color:#10403a;border-radius:40px;padding:34px 30px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.55)}
.qbox .q{font:400 84px/1.04 Anton;text-transform:uppercase}
.qbox .c{font:800 38px Inter;color:#1f8f7a;margin-top:14px}
.inp{position:absolute;left:80px;width:770px;height:96px;border-radius:48px;background:rgba(244,239,228,.12);border:3px solid rgba(244,239,228,.35);font:600 34px/90px Inter;color:#bfdcd5;padding-left:36px}
.inp .cur{display:inline-block;width:4px;height:40px;background:#a8f0dc;vertical-align:middle;margin-left:6px}
.chat{border-color:rgba(79,209,181,.45);background:#0d2a27}
.chat .hd{background:#10403a}
.msg.me{background:#4fd1b5}
.scarf{position:absolute}



.pcard{position:absolute;left:150px;width:680px;padding:36px 20px 30px;border-radius:44px;background:#f4efe4;color:#10403a;text-align:center;box-shadow:0 22px 50px rgba(0,0,0,.55);rotate:-3deg}
.pcard .ok{display:inline-flex;align-items:center;justify-content:center;width:150px;height:150px;border-radius:50%;background:#3fae74;color:#fff;font:400 100px Anton}
.pcard .t{font:400 84px/1.05 Anton;margin-top:12px;text-transform:uppercase}
.cl{position:absolute;left:100px;width:800px;display:flex;align-items:center;gap:22px;font:800 46px/1.1 Inter;color:#f4efe4;white-space:nowrap}
.cl i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:70px;height:70px;border-radius:18px;background:#3fae74;color:#fff;font-size:44px;flex:none}

.kw{position:absolute;left:0;width:930px;top:128px;text-align:center;font:800 36px Inter;color:#a8f0dc;letter-spacing:1px;z-index:12}
'''


# Sou à lunettes rondes
GLASS = ('<circle cx="116" cy="130" r="34" style="fill:none;stroke:#10403a;stroke-width:8"/><circle cx="184" cy="130" r="34" style="fill:none;stroke:#10403a;stroke-width:8"/>'
         '<path d="M150 128 L150 128" style="stroke:#10403a;stroke-width:8"/><path d="M82 124 L56 112 M218 124 L244 112" style="stroke:#10403a;stroke-width:7;stroke-linecap:round"/>')


def sou(*a, **k):
    m = mascot(*a, **k)
    i = m.rindex('</g></svg>')
    return m[:i] + GLASS + m[i:]


COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage Monabanq, conditions lues le 16/12/2026 sur monabanq.com : '
        'prime de bienvenue soumise à conditions (nouveau client majeur, première alimentation) ; prime parrain selon le compte ouvert par le filleul, '
        'versée si les conditions sont remplies. <b>Lien de parrainage : je touche une prime.</b>')

MENT = '<div class="ment">Lien de parrainage : je touche une prime · Offre soumise à conditions</div><div class="kw">parrainage Monabanq</div>'

BODY = MENT + '''
  <div class="scene" data-s="0">''' + xtitle('Parrainage Monabanq', 'pourquoi en proposer ?', 330, g_line='0.1', s1=80, s2=88, uw=760) + \
    sou(330, 650, 1.05, 'open', 'up', 'jump', 'up') + '''
   <div class="pill" style="left:225px;top:1070px;background:#4fd1b5;color:#071c1a" data-g="0.2" data-fx="stamp">la vraie raison</div></div>
  <div class="scene" data-s="1" data-in="right">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="1.0" data-fx="up">la pub, ça coûte cher</div>''' + \
    icon('tv', 80, 560, 380, '1.0', 'pop', -6) + icon('pub', 500, 600, 360, '1.1', 'pop', 6) + \
    sou(330, 1020, 0.75, 'o', 'hip', 'idle', 'up', '1.1', 'pop') + '''</div>
  <div class="scene" data-s="2" data-in="up">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="2.0" data-fx="up">elle préfère remercier</div>''' + \
    icon('client', 90, 560, 300, '2.1', 'pop', -4) + icon('client', 540, 560, 300, '2.3', 'pop', 4) + \
    icon('arrow', 380, 640, 170, '2.2', 'pop', 0) + '''
   <div class="pill" style="left:110px;top:900px;font-size:48px;background:#4fd1b5;color:#071c1a" data-g="2.1" data-fx="stamp">le parrain</div>
   <div class="pill" style="left:560px;top:900px;font-size:48px;background:#4fd1b5;color:#071c1a" data-g="2.3" data-fx="stamp">le filleul</div>''' + \
    sou(340, 1100, 0.7, 'smile', 'up', 'jump', 'up', '2.2', 'pop') + '''</div>
  <div class="scene" data-s="3" data-in="right">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="3.0" data-fx="up">elle espère que tu restes</div>''' + \
    icon('bank', 90, 560, 330, '3.0', 'pop', -4) + icon('client', 540, 560, 330, '3.1', 'pop', 4) + \
    sou(340, 1020, 0.75, 'smile', 'point', 'idle', '', '3.2', 'pop') + '''</div>
  <div class="scene" data-s="4" data-in="up">
   <div class="chat" style="top:340px;height:700px"><div class="hd"><div class="av"></div><div><div class="nm">@htm.invest</div><div class="st">parrainage Monabanq</div></div></div>
    <div class="msg me" style="top:180px" data-g="4.0" data-fx="pop">Je veux un compte<span class="tm">lu ✓✓</span></div>
    <div class="dots" style="top:350px" data-g="4.1" data-fx="pop"><i></i><i></i><i></i></div>
    <div class="msg you" style="top:350px" data-g="4.2" data-fx="pop">Je peux te parrainer 🤝</div></div>
   <div class="cond" style="top:1080px;color:#bfdcd5">''' + COND + '''</div></div>
  <div class="scene" data-s="5" data-in="up">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="5.1" data-fx="up">toi aussi, plus tard</div>''' + \
    icon('client', 60, 560, 300, '5.0', 'pop', -4) + icon('arrow', 360, 640, 150, '5.3', 'pop', 0) + \
    icon('client', 520, 520, 190, '5.3', 'pop', 4) + icon('client', 720, 560, 190, '5.4', 'pop', -4) + '''
   <div class="pill" style="left:90px;top:900px;font-size:44px;background:#4fd1b5;color:#071c1a" data-g="5.2" data-fx="stamp">toi, client</div>
   <div class="pill" style="left:560px;top:980px;font-size:44px;background:#f4efe4;color:#071c1a" data-g="5.6" data-fx="stamp">tes amis</div>
   <div class="cond" style="top:1130px;color:#bfdcd5">''' + COND + '''</div></div>
'''
