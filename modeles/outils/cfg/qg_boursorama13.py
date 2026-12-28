import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
from qg_figs import *
# Vidéo QG du 28/12/2026 : BoursoBank S1 « L'erreur à éviter » (choisir sur une pub, pas sur son usage), style T (carnet à spirale, papier crème). Voix : Clémence (gradium).
# Sources (boursobank.com/bon-plan/parrainage-boursobank, lue le 28/12/2026) : montant de la prime parrain = offre en cours, non affiché sur la page -> phrase de fin sans chiffre.
NAME = 'qg_boursorama13'
TITLE = 'QG BoursoBank S1 T carnet'
JS = 'const CAM=0.6, PUSH=0.011;' + FIGJS
GAP = 0.14
TAIL = 0.6
MINLEN = 1.5
SPLITS = [(0.0,3.62),(3.78,6.3),(6.7,9.56),(9.74,13.01),(13.2,19.84)]
LINES = [
 ("Parrainage BoursoBank : l'erreur de tout le monde, en ouvrant un compte.",
  [("<em>Parrainage</em>", None), ("<em>BoursoBank</em> :", None), ("l'<i>erreur</i>", None), ("de tout le monde,", None), ("en ouvrant", None), ("un compte.", None)]),
 ("On choisit sur une pub, pas sur son usage.",
  [("On choisit", None), ("sur une <i>pub</i>,", None), ("pas sur", None), ("son <em>usage</em>.", None)]),
 ("Note d'abord tes dépenses : carte, virements, retraits.",
  [("<em>Note</em> d'abord", None), ("tes dépenses :", None), ("<em>carte</em>,", None), ("virements,", None), ("retraits.", None)]),
 ("Si tu veux ouvrir chez BoursoBank, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>BoursoBank</em>,", None), ("je peux", None), ("te <em>parrainer</em> :", None), ("écris-moi.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer tes amis : BoursoBank prévoit une prime pour chaque ami qui remplit les conditions.",
  [("Et une fois <em>client</em>,", None), ("toi aussi", None), ("tu pourras", None), ("<em>parrainer</em> tes amis :", None), ("BoursoBank", None), ("prévoit", None), ("une prime", None), ("pour chaque ami", None), ("qui remplit", None), ("les <i>conditions</i>.", None)]),
]

CSS = FIGCSS + '''
#bgtex{background:linear-gradient(rgba(240,150,40,.20) 2px,transparent 2px) 0 0/48px 48px,linear-gradient(90deg,rgba(240,150,40,.20) 2px,transparent 2px) 0 0/48px 48px,#fff4cf !important}
#sub{left:80px;width:840px;font-size:66px}
.ment{position:absolute;left:50px;top:190px;width:900px;padding:10px 16px 12px;border:5px solid #111;border-radius:18px;background:#fff;text-align:center;z-index:9;box-shadow:6px 7px 0 #111}
.ment b{display:block;font:900 36px Inter;color:#111;white-space:nowrap}
.ment span{display:block;font:800 36px Inter;color:#e63946;white-space:nowrap}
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


.qz{position:absolute;top:560px;width:380px;height:300px;display:flex;align-items:center;justify-content:center;font:900 90px Inter;border-radius:28px}
.qz.v{left:110px;background:#dff5e3;color:#1b8a3c}
.qz.f{left:510px;background:#ffe0e0;color:#e63946}
.big{position:absolute;left:120px;width:760px;text-align:center;font:900 64px/1.15 Inter;padding:34px 26px}
.big small{display:block;margin-top:14px;font:800 36px Inter;color:#e63946}
'''
BODY = '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0">''' + title('Parrainage<br><mark>BoursoBank</mark>', 330, size=96) + '''
   <div class="note" style="left:90px;top:560px;width:820px;text-align:center;font-size:84px;line-height:1.1;transform:rotate(-2deg)" data-g="0.0" data-fx="pop">l'erreur de<br>tout le monde</div>
   <div class="paper big" style="top:860px" data-g="0.4" data-fx="up">ouvrir un compte<small>sans réfléchir ?</small></div>''' + \
    guy(60, 1120, 'curly', 'open', 'shrug', 0.58) + guy(700, 1120, 'cap', 'smile', 'hip', 0.58) + '''
   <div class="qm" style="left:450px;top:1130px" data-g="0.2" data-fx="pop">?</div></div>
  <div class="scene" data-s="1" data-in="right">''' + title('On choisit…', 330, size=88) + '''
   <div class="paper qz f" style="left:110px;top:560px;font-size:70px" data-g="1.1" data-fx="left">sur une pub</div><div class="paper qz v" style="left:510px;top:560px;font-size:70px" data-g="1.2" data-fx="pop">sur son usage</div>
   <div class="stampr" style="left:150px;top:900px;font-size:70px;transform:rotate(-5deg)" data-g="1.0" data-fx="stamp">ERREUR</div>''' + \
    guy(80, 1060, 'bun', 'smile', 'point', 0.58, g='1.1', fx='up') + '''</div>
  <div class="scene" data-s="2" data-in="pop">''' + title('<mark>Note</mark> tes dépenses', 330, size=84) + '''
   <div class="paper stp" style="top:520px" data-g="2.2" data-fx="left"><i>1</i><div>LA CARTE<small>combien de paiements ?</small></div></div>
   <div class="paper stp" style="top:720px" data-g="2.3" data-fx="left"><i>2</i><div>LES VIREMENTS<small>combien par mois ?</small></div></div>
   <div class="paper stp" style="top:920px" data-g="2.4" data-fx="left"><i>3</i><div>LES RETRAITS<small>combien de fois ?</small></div></div>''' + \
    guy(80, 1130, 'curly', 'smile', 'up', 0.52, g='2.0', fx='up') + guy(740, 1130, 'spiky', 'open', 'point', 0.52, g='2.1', fx='up') + '''</div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="endw" data-g="3.0" data-fx="up"><div class="k">POUR OUVRIR CHEZ BOURSOBANK</div><div class="c" style="font-size:76px">JE PEUX TE PARRAINER</div><div class="d">écris-moi</div></div>''' + \
    guy(120, 840, 'cap', 'smile', 'up', 0.55, g='3.2', fx='up') + guy(660, 840, 'curly', 'open', 'up', 0.55, g='3.3', fx='up') + '''
   <div class="cond" style="top:1180px;left:110px;width:780px;font-size:32px;line-height:1.25;text-align:left;z-index:5">Offre soumise aux conditions en vigueur. Lien de parrainage : je touche une prime.</div></div>
  <div class="scene" data-s="4" data-in="pop">''' + title('Une fois client', 330, size=84) + '''
   <div class="paper card" style="top:520px;height:260px" data-g="4.0" data-fx="up"><div class="t"><b>tes amis</b></div><div class="s">sous conditions</div></div>''' + \
    guy(110, 880, 'bun', 'smile', 'hip', 0.6, g='4.1', fx='up') + guy(400, 880, 'spiky', 'open', 'up', 0.6, g='4.3', fx='up') + guy(690, 880, 'curly', 'smile', 'up', 0.6, g='4.5', fx='up') + '''
   <div class="cond" style="top:1180px;left:110px;width:780px;font-size:32px;line-height:1.25;text-align:left;z-index:5">Offre soumise aux conditions en vigueur.<br>Lien de parrainage : je touche une prime.</div></div>
'''
