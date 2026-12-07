import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_explainer import *
# Vidéo QG du 07/12/2026, vidéo 2 : BoursoBank. Format F15 « La 1re prime », style X variante « nuit prune » (violet), Sou en bonnet.
# Règles anti-bannissement : aucun montant écrit (le « jusqu'à 300 euros » est dit à l'oral seulement, avec « seulement si tu remplis toutes
# les conditions »), carte « Prime validée ✓ » dessinée sans montant avec « prime si conditions remplies », bandeau permanent, fin : question puis CTA.
# Source : https://www.boursobank.com/bon-plan/parrainage-boursobank consultée le 07/12/2026 (prime maximale filleul 300 € : 1er versement >= 300 €,
# 1 opération carte par mois pendant 3 mois, mobilité bancaire EasyMove dans les 30 jours). Voix : Eve (xai, speed 1.1, test), atempo 1.04.
NAME = 'qg_boursorama6'
TITLE = 'QG BoursoBank F15 explainer prune'
GAP = 0.14
TAIL = 0.6
MINLEN = 1.6
ROOT = ':root{--bg:#140a1e}'
LINES = [
 ("Parrainage BoursoBank : la première prime validée, ça fait quoi ?",
  [("<em>Parrainage BoursoBank</em> :", None), ("la première <em>prime</em>", None), ("validée,", None), ("ça fait quoi ?", None)]),
 ("Tu ouvres ton compte avec le lien d'un parrain, puis tu remplis les conditions.",
  [("Tu ouvres ton compte", None), ("avec le <em>lien</em> d'un parrain,", None), ("puis tu remplis", None), ("les <em>conditions</em>.", None)]),
 ("Quand tout est validé, la banque verse la prime. Jusqu'à trois cents euros, seulement si tu remplis toutes les conditions.",
  [("Quand tout est <em>validé</em>,", None), ("la banque verse la prime.", None), ("Jusqu'à", None), ("<em>trois cents euros</em>,", "jusqu'à trois cents euros,"), ("seulement si", None), ("tu remplis", None), ("toutes les <em>conditions</em>.", None)]),
 ("Premier versement, paiements par carte, mobilité bancaire : tout est détaillé sur le site officiel.",
  [("<em>1er versement</em>,", None), ("paiements par carte,", None), ("mobilité bancaire :", None), ("tout est détaillé", None), ("sur le <em>site officiel</em>.", None)]),
 ("Tu attends ta prime depuis combien de temps ? Dis-le en commentaire.",
  [("Tu attends ta prime", None), ("depuis <em>combien</em> de temps ?", None), ("Dis-le en <em>commentaire</em>.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi en <em>privé</em>.", None)]),
]
SPLITS = [(0.3, 3.908), (4.408, 8.573), (9.073, 14.83), (15.33, 21.09), (21.59, 24.893), (25.393, 28.074)]

CSS = '''
html,body,#stage{background:#140a1e}
#bgtex{background:
  radial-gradient(46% 30% at 47% 46%,rgba(179,136,235,.17),rgba(179,136,235,0) 70%),
  radial-gradient(circle,rgba(200,170,245,.09) 2.6px,transparent 3.2px) 0 0/40px 40px,
  linear-gradient(180deg,#2a1740 0%,#140a1e 100%)}
#sub{background:rgba(14,6,22,.94);border-color:rgba(179,136,235,.55)}
#sub em{color:#d9c2ff}
.xt .l2{color:#d9c2ff}
.uline path{stroke:#b388eb}
.lab em{color:#d9c2ff}
.ment{position:absolute;left:70px;top:208px;width:800px;padding:9px 20px;border-radius:18px;background:rgba(244,239,228,.95);color:#2a1740;font:800 30px/1.3 Inter;text-align:center;z-index:12}
.stp{position:absolute;left:80px;display:flex;align-items:center;gap:22px;font:800 52px/1.1 Inter;white-space:nowrap;color:#f4efe4}
.stp b{display:inline-flex;align-items:center;justify-content:center;width:92px;height:92px;border-radius:50%;background:#b388eb;color:#140a1e;font:400 58px Anton;flex:none}
.stp em{font-style:normal;color:#d9c2ff}
.stp.dim{opacity:.38}
.env{position:absolute;width:300px;height:200px;background:#f4efe4;border-radius:20px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.env:before{content:'';position:absolute;left:0;top:0;border-left:150px solid transparent;border-right:150px solid transparent;border-top:110px solid #e6dcc8}
.env span{position:absolute;left:0;right:0;bottom:18px;text-align:center;font:400 40px Anton;color:#2a1740;letter-spacing:2px}
.ck{position:absolute;font:800 40px Inter;color:#f4efe4;white-space:nowrap}
.ck i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:62px;height:62px;border-radius:16px;background:#3fae74;color:#fff;margin-right:18px;font-size:40px}
.link{position:absolute;left:150px;width:640px;padding:28px 0;border-radius:60px;background:#f4efe4;color:#2a1740;text-align:center;font:400 78px/1 Anton;letter-spacing:2px;box-shadow:0 18px 40px rgba(0,0,0,.5)}
.link small{display:block;font:700 28px Inter;color:#8a78a8;letter-spacing:0;margin-top:10px}
.fr{position:absolute;width:150px;text-align:center}
.fr .ok{display:inline-block;margin-top:6px;font:800 26px Inter;color:#140a1e;background:#3fae74;border-radius:20px;padding:4px 14px}
.lim{position:absolute;left:110px;width:720px;border:6px solid #b388eb;border-radius:34px;padding:22px 26px;text-align:center;background:rgba(14,6,22,.7)}
.lim .a{font:400 80px/1 Anton;color:#f4efe4}
.lim .b{font:800 36px Inter;color:#d9c2ff;margin-top:8px}
.lim .c{font:700 28px Inter;color:#c9bfdc;margin-top:6px}
.bd{font-size:66px}
.bd em{color:#7a3fc4}
.no{position:absolute;font:400 70px Anton;color:#ff7a59;border:8px solid #ff7a59;border-radius:20px;padding:4px 26px;rotate:-8deg;white-space:nowrap}
.qbox{position:absolute;left:80px;width:770px;background:#f4efe4;color:#2a1740;border-radius:40px;padding:34px 30px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.55)}
.qbox .q{font:400 84px/1.04 Anton;text-transform:uppercase}
.qbox .c{font:800 38px Inter;color:#7a3fc4;margin-top:14px}
.inp{position:absolute;left:80px;width:770px;height:96px;border-radius:48px;background:rgba(244,239,228,.12);border:3px solid rgba(244,239,228,.35);font:600 34px/90px Inter;color:#c9bfdc;padding-left:36px}
.inp .cur{display:inline-block;width:4px;height:40px;background:#d9c2ff;vertical-align:middle;margin-left:6px}
.chat{border-color:rgba(179,136,235,.45);background:#1c1030}
.chat .hd{background:#2a1740}
.msg.me{background:#b388eb}
.scarf{position:absolute}



.pcard{position:absolute;left:150px;width:680px;padding:36px 20px 30px;border-radius:44px;background:#f4efe4;color:#2a1740;text-align:center;box-shadow:0 22px 50px rgba(0,0,0,.55);rotate:-3deg}
.pcard .ok{display:inline-flex;align-items:center;justify-content:center;width:150px;height:150px;border-radius:50%;background:#3fae74;color:#fff;font:400 100px Anton}
.pcard .t{font:400 84px/1.05 Anton;margin-top:12px;text-transform:uppercase}
.cl{position:absolute;left:100px;width:800px;display:flex;align-items:center;gap:22px;font:800 46px/1.1 Inter;color:#f4efe4;white-space:nowrap}
.cl i{font-style:normal;display:inline-flex;align-items:center;justify-content:center;width:70px;height:70px;border-radius:18px;background:#3fae74;color:#fff;font-size:44px;flex:none}
'''


# écharpe remplacée par un petit bonnet violet
HAT = ('<path d="M52 92 Q150 -40 248 92 Z" style="fill:#7a3fc4;stroke:#3d1d6e;stroke-width:6"/>'
       '<rect x="44" y="84" width="212" height="22" rx="11" style="fill:#d9c2ff;stroke:#3d1d6e;stroke-width:5"/>'
       '<circle cx="150" cy="-6" r="18" style="fill:#d9c2ff;stroke:#3d1d6e;stroke-width:5"/>')


def sou(*a, **k):
    m = mascot(*a, **k)
    i = m.rindex('</g></svg>')
    return m[:i] + HAT + m[i:]


COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage BoursoBank, conditions consultées le 07/12/2026 sur boursobank.com : '
        'prime filleul selon l\'offre en cours, versée si les conditions sont remplies (1er versement, opérations par carte, mobilité bancaire) ; '
        'sous réserve d\'acceptation du dossier. <b>Lien de parrainage : je touche une prime.</b> Investir comporte un risque de perte en capital.')

MENT = '<div class="ment">Lien de parrainage : je touche une prime · Offre soumise à conditions</div>'

BODY = MENT + '''
  <div class="scene" data-s="0">''' + xtitle('Parrainage BoursoBank', 'ta 1re prime validée', 325, g_line='0.1', s1=84, s2=92, uw=700) + \
    sou(330, 640, 1.05, 'open', 'up', 'jump', 'up') + '''
   <div class="pill" style="left:215px;top:1060px;background:#b388eb;color:#140a1e" data-g="0.2" data-fx="stamp">ça fait quoi ?</div></div>
  <div class="scene" data-s="1" data-in="right">
   <div class="stp" style="top:330px" data-g="1.0" data-fx="left"><b>1</b><span>le lien d'un <em>parrain</em></span></div>''' + icon('phone', 700, 380, 190, '1.0', 'pop', 6) + '''
   <div class="stp" style="top:620px" data-g="1.1" data-fx="left"><b>2</b>tu ouvres ton compte</div>
   <div class="stp" style="top:800px" data-g="1.2" data-fx="left"><b>3</b>tu remplis les <em>conditions</em></div>''' + \
    sou(120, 1000, 0.7, 'smile', 'pointl', 'idle', '', '1.2', 'pop') + '''</div>
  <div class="scene" data-s="2" data-in="up">
   <div class="pcard" style="top:330px" data-g="2.0" data-fx="pop"><span class="ok">✓</span><div class="t">Prime<br>validée</div></div>
   <div class="pill" style="left:130px;top:920px;font-size:40px;background:#b388eb;color:#140a1e" data-g="2.1" data-fx="stamp">prime si conditions remplies</div>''' + \
    sou(340, 1230, 0.7, 'open', 'up', 'jump', 'up', '2.0', 'pop') + '''
   <div class="lab" style="left:0;width:930px;top:1060px;font-size:34px;color:#c9bfdc" data-g="2.2" data-fx="fade">selon l'offre en cours · jamais garanti</div></div>
  <div class="scene" data-s="3" data-in="right">
   <div class="lab" style="left:0;width:930px;top:320px;font:400 100px/1 Anton;text-transform:uppercase" data-g="3.0" data-fx="up">et après ?</div>
   <div class="cl" style="top:560px" data-g="3.0" data-fx="left"><i>✓</i>un 1er versement</div>
   <div class="cl" style="top:690px" data-g="3.1" data-fx="left"><i>✓</i>des paiements par carte</div>
   <div class="cl" style="top:820px" data-g="3.2" data-fx="left"><i>✓</i>la mobilité bancaire</div>''' + icon('card', 640, 960, 220, '3.1', 'pop', -6) + \
    sou(120, 1010, 0.7, 'flat', 'point', 'idle', 'up', '3.2', 'pop') + '''
   <div class="pill dk" style="left:120px;top:1260px;font-size:34px" data-g="3.3" data-fx="up">détails sur le site officiel</div></div>
  <div class="scene" data-s="4" data-in="up">
   <div class="qbox" style="top:320px" data-g="4.0" data-fx="pop"><div class="q">Tu attends ta prime<br>depuis combien<br>de temps ?</div><div class="c">💬 Dis-le en commentaire</div></div>
   <div class="inp" style="top:900px" data-g="4.2" data-fx="up">Ajouter un commentaire…<span class="cur"></span></div>''' + \
    sou(380, 1020, 0.6, 'open', 'up', 'jump', 'up', '4.1', 'pop') + '''</div>
  <div class="scene" data-s="5" data-in="up">
   <div class="chat" style="top:220px;height:800px"><div class="hd"><div class="av"></div><div><div class="nm">@htm.invest</div><div class="st">parrainage BoursoBank</div></div></div>
    <div class="msg me" style="top:180px" data-g="5.0" data-fx="pop">Tu peux me parrainer ?<span class="tm">lu ✓✓</span></div>
    <div class="dots" style="top:350px" data-g="5.1" data-fx="pop"><i></i><i></i><i></i></div>
    <div class="msg you" style="top:350px" data-g="5.2" data-fx="pop">Oui, écris-moi en privé 🤝</div></div>
   <div class="cond" style="top:1080px;color:#c9bfdc">''' + COND + '''</div></div>
'''
