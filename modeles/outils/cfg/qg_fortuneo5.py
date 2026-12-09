import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
from qg_figs import *
# Vidéo QG du 09/12/2026 : Fortuneo F16 « Ta prime arrive quand ? », style T (papier bleu ciel quadrillé), bonshommes au trait. Voix : Leo (xai).
# Sources (fortuneo.fr, consultées le 09/12/2026) : /parrainage/cartes-bancaires (offre 01/12-31/12/2026, Fosfo 90 €), /parrainage (versement initial dans les
# 6 jours ; prime filleul au plus tard le 31/01/2027), FAQ filleul (prime versée dans les trois mois suivant l'ouverture).
NAME = 'qg_fortuneo5'
TITLE = 'QG Fortuneo F16 T ciel'
JS = 'const CAM=0.6, PUSH=0.011;' + FIGJS
GAP = 0.14
TAIL = 0.6
MINLEN = 1.5
LINES = [
 ("Parrainage Fortuneo : ta prime arrive quand ?",
  [("<em>Parrainage Fortuneo</em> :", None), ("ta <em>prime</em>", None), ("arrive <i>quand</i> ?", None)]),
 ("D'abord, tu ouvres ton compte avec le code parrain, puis le versement initial demandé, dans les six jours.",
  [("D'abord,", None), ("tu <em>ouvres</em> ton compte", None), ("avec le <em>code parrain</em>,", None), ("puis le <em>versement initial</em>", None), ("dans les <i>six jours</i>.", None)]),
 ("Ensuite, la banque verse la prime dans les trois mois, au plus tard le trente et un janvier deux mille vingt-sept.",
  [("Ensuite,", None), ("la banque <em>verse</em> la prime", None), ("dans les <i>trois mois</i>,", None), ("au plus tard", None), ("le <em>31 janvier 2027</em>.", None)]),
 ("Jusqu'à quatre-vingt-dix euros pour la carte Fosfo, si tu remplis les conditions.",
  [("<em>Jusqu'à</em>,", "Jusqu'à quatre-vingt-dix euros"), ("pour la carte <em>Fosfo</em>,", None), ("si tu remplis", None), ("les <i>conditions</i>.", None)]),
 ("Tu attends ta prime depuis combien de temps ? Dis-le en commentaire.",
  [("Tu attends ta prime", None), ("depuis <em>combien</em> de temps ?", None), ("Dis-le en <i>commentaire</i>.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi", None), ("en <em>privé</em>.", None)]),
]

CSS = FIGCSS + '''
#bgtex{background:linear-gradient(rgba(60,130,220,.18) 2px,transparent 2px) 0 0/48px 48px,linear-gradient(90deg,rgba(60,130,220,.18) 2px,transparent 2px) 0 0/48px 48px,#e8f3ff !important}
#sub{left:80px;width:840px;font-size:66px}
.ment{position:absolute;left:110px;top:196px;width:780px;padding:10px 16px 12px;border:5px solid #111;border-radius:18px;background:#fff;text-align:center;z-index:9;box-shadow:6px 7px 0 #111}
.ment b{display:block;font:900 28px Inter;color:#111;white-space:nowrap}
.ment span{display:block;font:800 28px Inter;color:#e63946;white-space:nowrap}
.ttl{top:330px;left:80px;width:840px}
.qm{position:absolute;font:700 140px/1 'Comic Relief',cursive;color:#e63946}
.stp{position:absolute;left:110px;width:780px;height:150px;display:flex;align-items:center;gap:26px;padding:0 28px;font:900 44px/1.1 Inter;white-space:nowrap}
.stp i{flex:none;width:84px;height:84px;border-radius:50%;border:6px solid #111;background:#ffe14d;font:900 48px/72px Inter;text-align:center;font-style:normal}
.stp small{display:block;font:700 30px Inter;color:#444}
.stp.dn{background:#dff5e3}
.stp .v{margin-left:auto;font:900 60px Inter;color:#1b8a3c}
.vl{position:absolute;left:192px;width:8px;background:#111;z-index:0}
.card{position:absolute;left:150px;top:520px;width:700px;height:330px;padding:30px;text-align:center}
.card .t{font:900 70px/1.1 Inter}
.card .t b{color:#1b8a3c}
.card .s{margin-top:20px;font:800 38px Inter;color:#e63946}
.stampr{position:absolute;padding:12px 26px;border:8px solid #e63946;border-radius:22px;color:#e63946;font:900 46px/1.15 Inter;text-align:center;background:rgba(250,249,246,.92);white-space:nowrap}
.cmt{position:absolute;left:90px;top:520px;width:820px;padding:30px 34px 34px}
.cmt .h{font:900 38px Inter;border-bottom:4px solid #111;padding-bottom:16px;margin-bottom:22px}
.cmt .q{font:900 54px/1.15 Inter}
.cmt .in{margin-top:28px;height:96px;border:5px solid #111;border-radius:48px;display:flex;align-items:center;padding:0 30px;font:700 34px Inter;color:#888;white-space:nowrap}
.endw{top:330px;left:110px;width:780px}
.endw .k{font-size:40px}
.cond{left:110px;width:780px;font-size:26px}
'''

BODY = '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0">''' + title('Parrainage<br><mark>Fortuneo</mark>', 330, size=100) + '''
   <div class="note" style="left:170px;top:600px;font-size:62px;transform:rotate(-3deg)">ta prime arrive quand ?</div>''' + \
    guy(380, 720, 'spiky', 'open', 'shrug', 1.0) + \
    '''<div class="qm" style="left:700px;top:760px" data-g="0.2" data-fx="pop">?</div><div class="qm" style="left:170px;top:1000px" data-g="0.2" data-fx="pop">?</div></div>
  <div class="scene" data-s="1" data-in="right">''' + title('<mark>1</mark> ouverture <mark>2</mark> versement', 330, size=64) + '''
   <div class="vl" style="top:640px;height:380px"></div>
   <div class="paper stp" style="top:560px" data-g="1.1" data-fx="left"><i>1</i><div>OUVERTURE<small>avec le code parrain</small></div></div>
   <div class="paper stp" style="top:800px" data-g="1.3" data-fx="left"><i>2</i><div>VERSEMENT INITIAL<small>dans les <span class="hl">6 jours</span></small></div></div>''' + \
    guy(70, 1040, 'bun', 'smile', 'point', 0.62, g='1.0', fx='up') + '''
   <div class="note" style="left:330px;top:1100px;font-size:50px;transform:rotate(-2deg)" data-g="1.4" data-fx="pop">selon les conditions<br>de l'offre</div></div>
  <div class="scene" data-s="2" data-in="right">''' + title('<mark>3</mark> conditions <mark>4</mark> prime', 330, size=64) + '''
   <div class="vl" style="top:640px;height:380px"></div>
   <div class="paper stp dn" style="top:560px"><i>✓</i><div>OUVERTURE<small>+ versement initial</small></div></div>
   <div class="paper stp" style="top:800px" data-g="2.1" data-fx="left"><i>3</i><div>CONDITIONS VÉRIFIÉES<small>par la banque</small></div></div>
   <div class="paper stp" style="top:1040px" data-g="2.2" data-fx="left"><i>4</i><div>PRIME VERSÉE<small>sous <span class="hl">3 mois</span> · au plus tard le <span class="hl">31/01/2027</span></small></div></div>
   <div class="cond" style="top:1240px;font-size:26px;font-weight:700">Délais relevés sur fortuneo.fr le 09/12/2026 (offre du 01/12 au 31/12/2026).</div></div>
  <div class="scene" data-s="3" data-in="pop">''' + title('Carte <mark>Fosfo</mark>', 330, size=88) + '''
   <div class="paper card" data-g="3.0" data-fx="up" style="top:520px"><div class="t"><b>Prime validée ✓</b></div><div class="s">prime si conditions remplies</div></div>''' + \
    guy(110, 930, 'bun', 'open', 'up', 0.62, g='3.1', fx='up') + guy(670, 930, 'spiky', 'smile', 'up', 0.62) + '''
   <div class="stampr" style="left:290px;top:1000px;transform:rotate(-4deg);font-size:40px" data-g="3.2" data-fx="stamp">si tu remplis<br>les conditions</div></div>
  <div class="scene" data-s="4" data-in="pop">''' + title('À toi de jouer', 330, size=84) + '''
   <div class="paper cmt" data-g="4.0" data-fx="up"><div class="h">Commentaires</div><div class="q">Tu attends ta prime<br>depuis <span class="hl">combien</span><br>de temps ?</div>
    <div class="in" data-g="4.2" data-fx="pop">Dis-le en commentaire</div></div>''' + \
    guy(620, 1000, 'spiky', 'smile', 'hip', 0.58) + '''<div class="qm" style="left:180px;top:1080px" data-g="4.1" data-fx="pop">?</div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="endw" data-g="5.0" data-fx="up"><div class="k">SI TU VEUX QUE JE TE PARRAINE</div><div class="c" style="font-size:84px">ÉCRIS-MOI</div><div class="d">en privé</div></div>''' + \
    guy(110, 830, 'bun', 'smile', 'up', 0.55) + '''
   <div class="cond" style="top:1040px;left:380px;width:560px;font-size:27px;line-height:1.25;text-align:left;z-index:5">Offre soumise aux conditions en vigueur (offre Fortuneo du 01/12 au 31/12/2026).<br>Lien de parrainage : je touche une prime.</div></div>
'''
