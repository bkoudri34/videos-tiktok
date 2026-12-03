import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from parraine import *
# Hello bank, 03/12/2026 (seule vidéo parrainage du jour, non programmée) - style v3 nuit & or, accent bleu glacier.
# Format F18 « Parraine à ton tour » (hier 29/11 = F1 -> F18 aujourd'hui), angle « le parrainage a changé » (nouvelle offre parrain).
# Décor nouveau « nuit d'hiver » : ciel étoilé, lune, collines enneigées, flocons ; mascotte bleu glacier à écharpe dorée ;
# objets : boîte aux lettres (invitation), checklist, clé dorée (ton lien), constellation à un seul niveau (toi -> tes amis),
# tampon « plafond fixé par la banque » (seul ralenti). Sans habillage caméra (liseré bleu glacier).
# AUCUN montant écrit : montants à l'oral seulement.
# Source (hellobank.fr/fr/votre-offre-parrainage, consultée le 03/12/2026) : parrain 20 € par parrainage validé, jusqu'à 20 parrainages
# validés par année civile ; filleul jusqu'à 330 € d'avantages (80 € ouverture + 50 € avec Hello Prime et 5 paiements/retraits par mois
# sur 12 mois, + bon d'achat 200 € avec Hello Start+) ; invitation avant le 08/12/2026 à 15 h. Pas de total : l'offre finit avant 12 mois.
# Corrigé après contrôle (03/12) : mascotte rose givré à noeud (au lieu de bleu glacier à écharpe), enveloppes remplacées par des bulles,
# « 5 paiements/retraits par mois », mascotte visible dès 0 s, textes ramenés hors des 150 px de droite.
# Voix : Speko voix par défaut (gradium), speed 1.08, une synthèse par réplique ; réplique 1 refaite (« Hello bank » écrit « Hello banque »,
# compris « Barénage et Lobanque ») puis coupée après « a changé » (durée) ; silences internes plafonnés à 0,12 s, atempo 1.22,
# -19 LUFS, 0,2 s au début et 0,3 s entre les répliques.
NAME = 'hellobank19'
TITLE = 'Hello bank parraine a ton tour nuit d hiver'
ROOT = ':root{--bg:#04070f;--ac:#8fd3ff}'
LINES = [
 ("Parrainage Hello bank : le parrainage a changé.", [("Parrainage Hello bank :", None), ("le parrainage a changé.", None)]),
 ("Un : je te parraine, l'invitation t'arrive en privé.", [("1 : je te parraine,", None), ("l'invitation t'arrive", None), ("en privé.", None)]),
 ("Deux : tu ouvres ton compte. Jusqu'à trois cent trente euros d'avantages, si tu remplis les conditions.", [("2 : tu ouvres ton compte.", None), ("Des avantages de bienvenue,", None), ("si tu remplis les conditions.", None)]),
 ("Trois : une fois client, tu as toi aussi ton lien, dans l'appli.", [("3 : une fois client,", None), ("tu as toi aussi ton lien,", None), ("dans l'appli.", None)]),
 ("Quatre : tu le partages à tes amis. Jusqu'à vingt euros par ami validé, vingt amis par an au maximum, plafond fixé par la banque.", [("4 : tu le partages", None), ("à tes amis.", None), ("Une prime par ami validé,", None), ("20 amis par an au maximum,", None), ("plafond fixé par la banque.", None)]),
 ("Un seul niveau : je ne touche rien sur les amis de mes filleuls.", [("Un seul niveau :", None), ("je ne touche rien", None), ("sur les amis de mes filleuls.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.", [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi en privé.", None)]),
]
SPLITS = [(0.2, 2.4), (2.7, 4.886), (5.186, 9.293), (9.593, 12.276), (12.576, 18.455), (18.755, 21.23), (21.53, 23.525)]
MINLEN = 1.6
GAP = 0.22
TAIL = 1.1

CSS = PCSS + '''
#hud{display:none}
#stage:after{content:'';position:absolute;inset:26px;border:3px solid rgba(143,211,255,.45);border-radius:40px;pointer-events:none;z-index:9}
#bgtex{background:radial-gradient(ellipse at 50% 20%,#122347 0%,#070d1d 55%,#04070f 100%)}
.ice{color:#9fdcff;text-shadow:0 0 18px rgba(120,200,255,.55)}
.stars{position:absolute;inset:0;background-image:radial-gradient(2px 2px at 80px 120px,#fff,transparent),radial-gradient(2px 2px at 300px 60px,#dfefff,transparent),radial-gradient(3px 3px at 520px 180px,#fff,transparent),radial-gradient(2px 2px at 760px 90px,#fff,transparent),radial-gradient(2px 2px at 960px 220px,#cfe6ff,transparent),radial-gradient(2px 2px at 180px 330px,#fff,transparent),radial-gradient(2px 2px at 860px 400px,#fff,transparent),radial-gradient(2px 2px at 420px 470px,#dfefff,transparent);opacity:.8}
.moon{position:absolute;left:800px;top:150px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#fff8e6,#e8d6a8);box-shadow:0 0 60px 18px rgba(255,236,190,.25)}
.hills{position:absolute;left:-60px;top:1120px;width:1200px;height:760px}
.hills i{position:absolute;border-radius:50% 50% 0 0;background:linear-gradient(#e9f3ff,#9fb7d6)}
.flake{position:absolute;color:#e6f3ff;font:400 34px 'DejaVu Sans';opacity:.75}
.mbox{position:absolute;width:260px;height:360px}
.mbox .b{position:absolute;left:0;top:0;width:260px;height:190px;border-radius:120px 120px 16px 16px;background:linear-gradient(#3e6fa8,#22446e);border:5px solid #8fd3ff}
.mbox .s{position:absolute;left:40px;top:80px;width:180px;height:16px;border-radius:8px;background:#0a1426}
.mbox .p{position:absolute;left:114px;top:190px;width:32px;height:170px;background:linear-gradient(90deg,#6c7a90,#c7d1e0,#6c7a90)}
.mbox .f{position:absolute;left:238px;top:30px;width:12px;height:110px;background:#f3c766;border-radius:4px}
.mbox .f:after{content:'';position:absolute;left:12px;top:0;width:60px;height:42px;background:#f3c766;border-radius:0 8px 8px 0}
.lett{position:absolute;width:230px;height:150px;border-radius:14px;background:#f4ede0;box-shadow:0 20px 50px rgba(0,0,0,.6);overflow:hidden}
.lett:before{content:'';position:absolute;left:0;top:0;border-left:115px solid transparent;border-right:115px solid transparent;border-top:80px solid #d9cfbd}
.lett b{position:absolute;left:0;right:0;bottom:16px;text-align:center;font:900 22px Inter;color:#22446e;letter-spacing:2px}
.key{position:absolute;width:420px;height:180px}
.key .r{position:absolute;left:0;top:20px;width:140px;height:140px;border-radius:50%;border:26px solid #f3c766;box-shadow:0 0 40px rgba(240,190,90,.5)}
.key .sh{position:absolute;left:130px;top:76px;width:280px;height:28px;background:#f3c766;border-radius:6px}
.key .t1{position:absolute;left:330px;top:100px;width:26px;height:56px;background:#f3c766}
.key .t2{position:absolute;left:378px;top:100px;width:26px;height:40px;background:#f3c766}
.applink{position:absolute;left:240px;width:600px;padding:22px 30px;border-radius:30px;background:rgba(14,24,46,.92);border:3px solid #8fd3ff;text-align:center;font:800 38px Inter;color:#f3efe6;white-space:nowrap}
.applink span{color:#9fdcff}
.star{position:absolute;width:120px;height:120px;clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%);background:#f3c766;box-shadow:0 0 30px #f3c766}
.stamp{position:absolute;padding:18px 28px;border:6px solid #8fd3ff;border-radius:18px;color:#9fdcff;font:900 36px Inter;letter-spacing:2px;transform:rotate(-6deg);background:rgba(4,10,22,.85);white-space:nowrap}
.lvl{position:absolute;left:0;width:1080px;text-align:center;font:900 46px Inter;color:#f3efe6;white-space:nowrap}
.lvl span{color:#9fdcff}
.zero{position:absolute;width:200px;height:200px;border-radius:50%;border:6px dashed #ff7b7b;opacity:.9}
'''

SKY = '<div class="stars"></div><div class="moon"></div><div class="hills"><i style="left:-80px;top:120px;width:760px;height:700px"></i><i style="left:480px;top:60px;width:820px;height:760px"></i></div><span class="flake" style="left:120px;top:540px">❄</span><span class="flake" style="left:930px;top:640px">❄</span><span class="flake" style="left:470px;top:980px;font-size:26px">❄</span>'

BODY = hud('NUIT D\'HIVER', 'PARRAINAGE') + BANNER + '''
  <div class="scene" data-s="0">''' + SKY + hdx(270, [('h1', 'PARRAINAGE HELLO BANK', None, 'font-size:60px'), ('it ice', 'le parrainage a changé', None, 'font-size:72px')]) + '''
   <div class="tagp" style="left:380px;top:520px">NOUVEAU</div>''' + mascot(390, 650, 300, '#f6dde6', 'bow') + '''
   <div class="bubble2" style="left:250px;top:980px" data-g="0.1" data-fx="pop">voilà comment ça marche</div></div>
  <div class="scene" data-s="1" data-in="right">''' + SKY + '''
   <div class="num" style="left:90px;top:280px" data-g="1.0" data-fx="stamp">1</div>
   <div class="h1" style="position:absolute;left:270px;top:310px;font-size:58px" data-g="1.0" data-fx="tw">JE TE PARRAINE</div>
   <div class="mbox" style="left:200px;top:560px" data-g="1.1" data-fx="up"><div class="b"><div class="s"></div></div><div class="p"></div><div class="f"></div></div>
   <div class="bubble2" style="left:560px;top:620px" data-g="1.1" data-fx="right">invitation ✓</div>
   <div class="applink" style="top:960px" data-g="1.2" data-fx="up">en <span>message privé</span></div></div>
  <div class="scene" data-s="2" data-in="up">''' + SKY + '''
   <div class="num" style="left:90px;top:280px" data-g="2.0" data-fx="stamp">2</div>
   <div class="h1" style="position:absolute;left:260px;top:314px;font-size:48px" data-g="2.0" data-fx="tw">TU OUVRES TON COMPTE</div>
   <div class="card2" style="left:170px;top:500px;width:740px" data-g="2.0" data-fx="pop"><div class="t">Tes conditions</div>
    <div class="chk" data-g="2.1" data-fx="left"><i>✓</i>Invitation reçue</div><div class="chk" data-g="2.1" data-fx="left"><i>✓</i>Ouverture en ligne</div><div class="chk" data-g="2.2" data-fx="left"><i>✓</i>5 paiements/retraits par mois</div></div>
   <div class="tagp" style="left:230px;top:920px" data-g="2.1" data-fx="stamp">AVANTAGES DE BIENVENUE</div>
   <div class="lvl" style="top:1030px;font-size:34px;color:#cfe0f0" data-g="2.2" data-fx="fade">si tu remplis les conditions</div></div>
  <div class="scene" data-s="3" data-in="left">''' + SKY + '''
   <div class="num" style="left:90px;top:280px" data-g="3.0" data-fx="stamp">3</div>
   <div class="h1" style="position:absolute;left:270px;top:310px;font-size:58px" data-g="3.0" data-fx="tw">UNE FOIS CLIENT</div>
   <div class="key" style="left:330px;top:540px" data-g="3.1" data-fx="pop"><div class="r"></div><div class="sh"></div><div class="t1"></div><div class="t2"></div></div>
   <div class="applink" style="top:800px" data-g="3.1" data-fx="up">🔗 <span>ton propre lien</span></div>
   <div class="lvl" style="top:930px" data-g="3.2" data-fx="up">dans <span>l'appli</span></div>''' + mascot(120, 950, 200, '#f6dde6', 'bow', '3.1', 'left') + '''</div>
  <div class="scene" data-s="4" data-in="up">''' + SKY + '''
   <div class="num" style="left:90px;top:280px" data-g="4.0" data-fx="stamp">4</div>
   <div class="h1" style="position:absolute;left:270px;top:310px;font-size:56px" data-g="4.0" data-fx="tw">TU LE PARTAGES</div>
   <div class="star" style="left:480px;top:520px" data-g="4.0" data-fx="pop"></div>''' \
    + link(540, 640, 220, 800, '4.1') + link(540, 640, 540, 800, '4.1') + link(540, 640, 860, 800, '4.1') \
    + friend(150, 790, 140, '#9fdcff', '4.1') + friend(470, 790, 140, '#9fdcff', '4.1') + friend(790, 790, 140, '#9fdcff', '4.2') + '''
   <div class="lvl" style="top:960px;font-size:40px" data-g="4.2" data-fx="up">une prime <span>par ami validé</span></div>
   <div class="stamp" style="left:215px;top:1040px" data-g="4.4" data-fx="stamp" data-slow="4.4">PLAFOND FIXÉ PAR LA BANQUE</div></div>
  <div class="scene" data-s="5" data-in="pop">''' + SKY + hdx(280, [('h1', 'UN SEUL NIVEAU', '5.0', 'font-size:72px')]) \
    + friend(470, 440, 140, '#f3c766', '5.0') + link(540, 580, 540, 700, '5.1') + friend(470, 700, 140, '#9fdcff', '5.1') + '''
   <div class="zero" style="left:440px;top:880px" data-g="5.2" data-fx="pop"></div><div class="x" style="left:505px;top:920px" data-g="5.2" data-fx="stamp">✕</div>
   <div class="lvl" style="top:1100px;font-size:36px" data-g="5.2" data-fx="fade">rien sur <span>les amis de mes filleuls</span></div></div>
  <div class="scene" data-s="6" data-in="pop">''' + SKY + hdx(290, [('h1', 'TU VEUX UN PARRAIN ?', '6.0', 'font-size:66px'), ('it ice', 'écris-moi en privé', '6.2', 'font-size:66px')]) \
    + mascot(400, 600, 280, '#f6dde6', 'bow', '6.0', 'pop') + '''
   <div class="bubble2" style="left:640px;top:700px" data-g="6.1" data-fx="right">en privé</div></div>
'''
