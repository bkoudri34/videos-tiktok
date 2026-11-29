import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from parraine import *
# BoursoBank, 29/11/2026 (seule vidéo parrainage du jour, non programmée) - style v3 nuit & or, accent orange signalisation.
# Format F1 « STOP / erreurs à éviter » (la précédente BoursoBank livrée, le 26/11, était une F18 ; hier 3-banques en F18 -> pas de F18 aujourd'hui).
# Décor nouveau « route de nuit » : chaussée en perspective, lignes blanches, panneau STOP octogonal, panneaux d'erreur numérotés,
# mascotte jaune moutarde à casquette dorée, sans habillage caméra (liseré orange). Ordre : STOP -> erreur 1 (sans lien) -> erreur 2 (1er versement, jauge sans chiffre)
# -> erreur 3 (carte, 3 mois cochés) -> EasyMove sous 30 jours -> check-list complète (seul ralenti) -> appel discret.
# AUCUN montant écrit : « jusqu'à trois cents euros » à l'oral seulement.
# Source (boursobank.com/bon-plan/parrainage-boursobank, consultée le 29/11/2026) : filleul « prime maximale de 300 € » si 1er versement
# d'au moins 300 €, au moins une opération carte chaque mois pendant 3 mois et EasyMove dans les 30 jours (60 € ouverture, jusqu'à 80 €
# versement, 80 € carte, 80 € EasyMove). Pas de date de fin indiquée. Pas de total (pas une F18).
# Voix : Speko (voix par défaut, speechify simba-3.5), speed 1.08, une synthèse par réplique, silences coupés (internes plafonnés à 0,12 s),
# atempo 1.15, -19 dB moyen, 0,2 s au début et 0,35 s entre les répliques.
NAME = 'bourso19'
TITLE = 'BoursoBank STOP 3 erreurs route de nuit'
ROOT = ':root{--bg:#06070b;--ac:#ff9a3c}'
LINES = [
 ("Parrainage Bourso Bank : stop ! Trois erreurs à éviter avant d'ouvrir ton compte.", [("Parrainage BoursoBank :", None), ("stop !", None), ("3 erreurs à éviter", None), ("avant d'ouvrir ton compte.", None)]),
 ("Erreur un : ouvrir sans lien de parrainage. Tu passes à côté de l'offre.", [("Erreur 1 :", None), ("ouvrir sans lien de parrainage.", None), ("Tu passes à côté de l'offre.", None)]),
 ("Erreur deux : négliger le premier versement. La prime dépend du montant versé.", [("Erreur 2 :", None), ("négliger le 1er versement.", None), ("La prime dépend du montant versé.", None)]),
 ("Erreur trois : oublier ta carte. Au moins un paiement par mois, pendant trois mois.", [("Erreur 3 :", None), ("oublier ta carte.", None), ("Au moins 1 paiement par mois,", None), ("pendant 3 mois.", None)]),
 ("Et le transfert de compte Easy Move, dans les trente jours.", [("Et le transfert EasyMove,", None), ("dans les 30 jours.", None)]),
 ("Tout est bon : jusqu'à trois cents euros de prime de bienvenue, si tu remplis les conditions.", [("Tout est bon :", None), ("prime de bienvenue,", None), ("si tu remplis les conditions.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.", [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi en privé.", None)]),
]
SPLITS = [(0.2, 3.267), (3.617, 6.304), (6.654, 9.596), (9.946, 12.705), (13.055, 15.036), (15.386, 18.287), (18.637, 20.216)]
MINLEN = 1.6
GAP = 0.35
TAIL = 2.2

CSS = PCSS + '''
#hud{display:none}
#stage:after{content:'';position:absolute;inset:26px;border:3px solid rgba(255,154,60,.45);border-radius:40px;pointer-events:none;z-index:9}
.em{color:#ffb15c;text-shadow:0 0 18px rgba(255,150,60,.5)}
.road{position:absolute;left:-200px;top:1000px;width:1480px;height:900px;background:linear-gradient(#15161c,#0c0d11);transform:perspective(700px) rotateX(58deg);transform-origin:50% 0;
 background-image:repeating-linear-gradient(180deg,transparent 0 70px,rgba(255,255,255,.75) 70px 150px,transparent 150px 220px);background-size:18px 100%;background-repeat:no-repeat;background-position:50% 0}
.road:before,.road:after{content:'';position:absolute;top:0;bottom:0;width:14px;background:#f3c766;opacity:.7}
.road:before{left:180px}.road:after{right:180px}
.stop{position:absolute;width:330px;height:330px;clip-path:polygon(30% 0,70% 0,100% 30%,100% 70%,70% 100%,30% 100%,0 70%,0 30%);background:#d8282a;display:flex;align-items:center;justify-content:center}
.stop:before{content:'';position:absolute;inset:14px;clip-path:inherit;border:0;background:#d8282a;box-shadow:inset 0 0 0 10px #fff}
.stop b{position:relative;font:900 104px Inter;color:#fff;letter-spacing:4px}
.pole{position:absolute;width:22px;background:linear-gradient(90deg,#8d8f99,#cfd1da,#8d8f99);border-radius:6px}
.sgn{position:absolute;left:170px;width:740px;border-radius:30px;background:#ff9a3c;color:#1a1206;padding:26px 36px;box-shadow:0 0 0 8px #1a1206,0 0 0 12px #ff9a3c,0 30px 80px rgba(0,0,0,.6)}
.sgn .n{font:900 34px Inter;letter-spacing:5px}
.sgn .t{font:900 54px Inter;line-height:1.12;margin-top:6px;white-space:nowrap}
.brk{position:absolute;width:190px;height:90px;border-radius:45px;border:16px solid #f3c766}
.gauge{position:absolute;left:290px;width:500px;height:240px;display:flex;align-items:flex-end;gap:22px}
.gauge i{flex:1;border-radius:14px 14px 4px 4px;background:linear-gradient(#f3c766,#a86a1c)}
.gl{position:absolute;left:0;width:1080px;text-align:center;font:800 34px Inter;color:#f0e6d6;white-space:nowrap}
.bcard{position:absolute;left:330px;width:420px;height:260px;border-radius:30px;background:linear-gradient(135deg,#3a3f52,#14161f);border:3px solid #6d7185;box-shadow:0 30px 70px rgba(0,0,0,.6)}
.bcard .chip{position:absolute;left:40px;top:80px;width:80px;height:60px;border-radius:12px;background:linear-gradient(135deg,#f3c766,#a8782c)}
.bcard .wv{position:absolute;right:40px;top:40px;font:900 50px Inter;color:#cfd1da}
.bcard .ln{position:absolute;left:40px;bottom:46px;width:300px;height:18px;border-radius:9px;background:rgba(255,255,255,.25)}
.months{position:absolute;left:190px;width:700px;display:flex;justify-content:space-between}
.months div{width:200px;height:150px;border-radius:24px;background:rgba(20,18,24,.9);border:3px solid #ff9a3c;text-align:center;padding-top:16px}
.months b{display:block;font:900 36px Inter;color:#ffb15c;letter-spacing:2px}
.months i{display:block;font:900 62px Inter;font-style:normal;color:#7be38f;margin-top:4px}
.cal{position:absolute;left:390px;width:300px;height:300px;border-radius:34px;background:#f6efe6;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.cal .top{height:80px;background:#d8282a;color:#fff;font:900 36px Inter;display:flex;align-items:center;justify-content:center;letter-spacing:4px}
.cal .d{font:900 150px 'DejaVu Serif',serif;color:#1a1206;text-align:center;line-height:210px}
.cal .d small{font-size:60px}
.mv{position:absolute;left:0;width:1080px;text-align:center;font:900 52px Inter;color:#f3efe6;white-space:nowrap}
.mv span{color:#ffb15c}
'''

STOPSIGN = '<div class="pole" style="left:529px;top:900px;height:420px"></div><div class="stop" style="left:375px;top:600px"><b>STOP</b></div>'

BODY = hud('FRANCE · ROUTE DE NUIT', 'PARRAINAGE') + BANNER + '''
  <div class="scene" data-s="0"><div class="road"></div>''' + hdx(260, [('h1', 'PARRAINAGE BOURSOBANK', None, 'font-size:66px'), ('it em', 'STOP : 3 erreurs à éviter', None, 'font-size:68px')]) + STOPSIGN \
    + mascot(640, 1010, 230, '#e2b23c', 'cap', '0.1', 'pop') + '''
   <div class="bubble2" style="left:560px;top:930px" data-g="0.2" data-fx="pop">avant d'ouvrir !</div></div>
  <div class="scene" data-s="1" data-in="right"><div class="road"></div>
   <div class="sgn" style="top:300px" data-g="1.0" data-fx="stamp"><div class="n">ERREUR 1</div><div class="t">Ouvrir sans lien<br>de parrainage</div></div>
   <div class="brk" style="left:300px;top:700px;transform:rotate(-14deg)" data-g="1.1" data-fx="left"></div>
   <div class="brk" style="left:590px;top:700px;transform:rotate(14deg)" data-g="1.1" data-fx="right"></div>
   <div class="x" style="left:500px;top:670px" data-g="1.2" data-fx="stamp">✕</div>
   <div class="gl" style="top:880px" data-g="1.2" data-fx="up">Tu passes à côté de <b class="em">l'offre</b></div>''' + mascot(140, 1030, 200, '#e2b23c', 'cap', '1.2', 'up') + '''</div>
  <div class="scene" data-s="2" data-in="up"><div class="road"></div>
   <div class="sgn" style="top:300px" data-g="2.0" data-fx="stamp"><div class="n">ERREUR 2</div><div class="t">Négliger le<br>1er versement</div></div>
   <div class="gauge" style="top:640px"><i data-g="2.1" data-fx="growY" style="height:30%;transform-origin:50% 100%"></i><i data-g="2.1" data-fx="growY" style="height:55%;transform-origin:50% 100%"></i><i data-g="2.2" data-fx="growY" style="height:80%;transform-origin:50% 100%"></i><i data-g="2.2" data-fx="growY" style="height:100%;transform-origin:50% 100%"></i></div>
   <div class="gl" style="top:920px" data-g="2.2" data-fx="up">La prime <b class="em">dépend du montant versé</b></div>
   <div class="gl" style="top:980px;font-size:28px;color:#b9ad9b" data-g="2.2" data-fx="fade">détail des paliers sur le site de la banque</div></div>
  <div class="scene" data-s="3" data-in="left"><div class="road"></div>
   <div class="sgn" style="top:300px" data-g="3.0" data-fx="stamp"><div class="n">ERREUR 3</div><div class="t">Oublier ta carte</div></div>
   <div class="bcard" style="top:520px" data-g="3.1" data-fx="pop"><div class="chip"></div><div class="wv">)))</div><div class="ln"></div></div>
   <div class="months" style="top:830px"><div data-g="3.2" data-fx="up"><b>MOIS 1</b><i>✓</i></div><div data-g="3.2" data-fx="up"><b>MOIS 2</b><i>✓</i></div><div data-g="3.3" data-fx="up"><b>MOIS 3</b><i>✓</i></div></div>
   <div class="gl" style="top:1010px" data-g="3.3" data-fx="fade">au moins 1 paiement par mois</div></div>
  <div class="scene" data-s="4" data-in="pop"><div class="road"></div>''' + hdx(300, [('h1', '+ EASYMOVE', '4.0', 'font-size:76px'), ('it em', 'le transfert de compte', '4.0', 'font-size:62px')]) + '''
   <div class="cal" style="top:560px" data-g="4.0" data-fx="stamp"><div class="top">DÉLAI</div><div class="d">30<small> j</small></div></div>
   <div class="mv" style="top:920px" data-g="4.1" data-fx="up">dans les <span>30 jours</span></div></div>
  <div class="scene" data-s="5" data-in="up"><div class="rays" style="top:700px"></div>''' + hdx(280, [('h1', 'TOUT EST BON', '5.0', 'font-size:76px')]) + '''
   <div class="card2" style="left:190px;top:420px;width:700px" data-g="5.0" data-fx="pop"><div class="t">Ta check-list</div>
    <div class="chk"><i>✓</i>Lien de parrainage</div><div class="chk"><i>✓</i>1er versement</div><div class="chk"><i>✓</i>Carte, 3 mois de suite</div><div class="chk"><i>✓</i>EasyMove sous 30 jours</div></div>
   <div class="tagp" style="left:270px;top:900px" data-g="5.1" data-fx="stamp" data-slow="5.1">PRIME DE BIENVENUE</div>
   <div class="gl" style="top:1010px" data-g="5.2" data-fx="fade">si tu remplis les conditions</div>
   <div class="spark" style="left:200px;top:900px" data-g="5.1" data-fx="pop">✦</div><div class="spark" style="left:850px;top:950px" data-g="5.1" data-fx="pop">✦</div></div>
  <div class="scene" data-s="6" data-in="pop"><div class="road"></div>''' + hdx(300, [('h1', 'TU VEUX UN PARRAIN ?', '6.0', 'font-size:68px'), ('it em', 'écris-moi en privé', '6.2', 'font-size:66px')]) \
    + mascot(410, 640, 260, '#e2b23c', 'cap', '6.0', 'pop') + '''
   <div class="bubble2" style="left:300px;top:960px" data-g="6.1" data-fx="pop">message privé ✉</div></div>
'''
