import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
from qg_figs import *
# Vidéo QG du 21/12/2026 : Fortuneo S2 « Vrai ou faux ? » (banque en ligne moins sûre ?), style T (papier crème quadrillé orange), plateau de quiz. Voix : Luna (xai).
# Sources (fortuneo.fr, lues le 21/12/2026) : /parrainage (Fosfo 90 € / Gold 150 € parrain, offre 01/12-31/12/2026) ; /mentions-legales-avertissement-legal (adhésion au FGDR) ; accueil (banque du Crédit Mutuel Arkéa).
NAME = 'qg_fortuneo8'
TITLE = 'QG Fortuneo S2 T crème quiz'
JS = 'const CAM=0.6, PUSH=0.011;' + FIGJS
GAP = 0.14
TAIL = 0.6
MINLEN = 1.5
LINES = [
 ("Parrainage Fortuneo : banque en ligne, moins sûre ? Vrai ou faux ?",
  [("<em>Parrainage Fortuneo</em> :", None), ("banque <em>en ligne</em>,", None), ("moins <i>sûre</i> ?", None), ("Vrai ou <em>faux</em> ?", None)]),
 ("Faux ! Fortuneo appartient au Crédit Mutuel Arkéa.",
  [("<i>Faux</i> !", None), ("Fortuneo appartient", None), ("au <em>Crédit Mutuel</em> Arkéa.", None)]),
 ("Elle adhère au F.G.D.R., le fonds qui protège les dépôts.",
  [("Elle <em>adhère</em>", None), ("au <em>F.G.D.R.</em>,", None), ("le fonds qui <em>protège</em>", None), ("les dépôts.", None)]),
 ("Astuce : vérifie que ta banque y adhère.",
  [("<em>Astuce</em> :", None), ("vérifie", None), ("que <em>ta banque</em>", None), ("y adhère.", None)]),
 ("Pour ouvrir chez Fortuneo, je peux te parrainer : écris-moi.",
  [("Pour ouvrir", None), ("chez <em>Fortuneo</em>,", None), ("je peux", None), ("te <em>parrainer</em> :", None), ("écris-moi.", None)]),
 ("Une fois client, toi aussi tu pourras parrainer tes amis : jusqu'à cent cinquante euros par ami qui remplit les conditions.",
  [("Une fois <em>client</em>,", None), ("toi aussi", None), ("tu pourras", None), ("<em>parrainer</em> tes amis :", None), ("<em>jusqu'à</em>", "jusqu'à cent cinquante euros"), ("par ami", None), ("qui remplit", None), ("les <i>conditions</i>.", None)]),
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
  <div class="scene" data-s="0">''' + title('Parrainage<br><mark>Fortuneo</mark>', 330, size=100) + '''
   <div class="note" style="left:90px;top:540px;width:820px;text-align:center;font-size:80px;line-height:1.1;transform:rotate(-2deg)" data-g="0.0" data-fx="pop">banque en ligne,<br>moins sûre ?</div>
   <div class="paper qz v" style="top:780px" data-g="0.1" data-fx="left">VRAI</div><div class="paper qz f" style="top:780px" data-g="0.1" data-fx="pop">FAUX</div>''' + \
    guy(60, 1040, 'curly', 'open', 'shrug', 0.62) + guy(700, 1040, 'cap', 'smile', 'hip', 0.62) + '''
   <div class="qm" style="left:450px;top:1080px" data-g="0.2" data-fx="pop">?</div></div>
  <div class="scene" data-s="1" data-in="right">''' + title('La réponse', 330, size=84) + '''
   <div class="stampr" style="left:250px;top:520px;font-size:120px;transform:rotate(-5deg)" data-g="1.0" data-fx="stamp">FAUX</div>
   <div class="paper big" style="top:800px" data-g="1.2" data-fx="up">Crédit Mutuel Arkéa<small>le groupe de la banque</small></div>''' + \
    guy(80, 1080, 'bun', 'smile', 'point', 0.58, g='1.1', fx='up') + '''</div>
  <div class="scene" data-s="2" data-in="pop">''' + title('Les dépôts', 330, size=88) + '''
   <div class="paper card" style="top:520px" data-g="2.1" data-fx="up"><div class="t"><b>F.G.D.R.</b></div><div class="s">fonds qui protège les dépôts</div></div>''' + \
    guy(110, 930, 'curly', 'smile', 'up', 0.62, g='2.0', fx='up') + guy(670, 930, 'cap', 'open', 'point', 0.62, g='2.2', fx='up') + '''
   <div class="stampr" style="left:300px;top:1010px;transform:rotate(-4deg);font-size:40px" data-g="2.3" data-fx="stamp">adhérente<br>au F.G.D.R.</div></div>
  <div class="scene" data-s="3" data-in="right">''' + title('<mark>Astuce</mark>', 330, size=96) + '''
   <div class="paper stp" style="top:560px" data-g="3.1" data-fx="left"><i>✓</i><div>MA BANQUE ADHÈRE<small>au F.G.D.R. ?</small></div></div>
   <div class="paper stp" style="top:800px" data-g="3.2" data-fx="left"><i>✓</i><div>JE LE VÉRIFIE<small>sur son site officiel</small></div></div>''' + \
    guy(70, 1060, 'bun', 'smile', 'point', 0.6, g='3.0', fx='up') + '''
   <div class="note" style="left:350px;top:1120px;font-size:50px;transform:rotate(-2deg)" data-g="3.3" data-fx="pop">avant d'ouvrir</div></div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="endw" data-g="4.0" data-fx="up"><div class="k">POUR OUVRIR CHEZ FORTUNEO</div><div class="c" style="font-size:76px">JE PEUX TE PARRAINER</div><div class="d">écris-moi</div></div>''' + \
    guy(120, 840, 'cap', 'smile', 'up', 0.55, g='4.2', fx='up') + guy(660, 840, 'curly', 'open', 'up', 0.55, g='4.3', fx='up') + '''
   <div class="cond" style="top:1180px;left:110px;width:780px;font-size:32px;line-height:1.25;text-align:left;z-index:5">Offre soumise aux conditions en vigueur. Lien de parrainage : je touche une prime.</div></div>
  <div class="scene" data-s="5" data-in="pop">''' + title('Une fois client', 330, size=84) + '''
   <div class="paper card" style="top:520px;height:260px" data-g="5.0" data-fx="up"><div class="t"><b>tes amis</b></div><div class="s">sous conditions</div></div>''' + \
    guy(110, 880, 'bun', 'smile', 'hip', 0.6, g='5.1', fx='up') + guy(400, 880, 'spiky', 'open', 'up', 0.6, g='5.3', fx='up') + guy(690, 880, 'curly', 'smile', 'up', 0.6, g='5.5', fx='up') + '''
   <div class="cond" style="top:1180px;left:110px;width:780px;font-size:32px;line-height:1.25;text-align:left;z-index:5">Offre Fortuneo du 01/12 au 31/12/2026, sous conditions.<br>Lien de parrainage : je touche une prime.</div></div>
'''
