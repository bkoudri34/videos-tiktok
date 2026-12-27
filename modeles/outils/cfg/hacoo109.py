import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from luxe import *
# Hacoo, 27/12/2026, vidéo du soir (compte affiliation hzklink846, tâche de 16:30) - style V3 nuit & or, accent or champagne sur noir aubergine.
# Sujet R retours « 3 réflexes avant Payer. Zéro retour. » (fiche de réserve « Vidéo 4 » du brief du 25/12) :
# 1) la taille : guide des tailles + avis avec photos (un retour en moins) ; 2) le code HACOO846, deux lettres O, Appliquer ;
# 3) la ligne -14 % (pas de ligne : on ne paie pas encore). Sans témoignage, sans « compte bloqué », le retour n'est jamais présenté comme interdit ou risqué.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : le nom de l'appli n'est jamais écrit hors du code, seulement dit à l'oral.
# Voix : Speko Eve (xai, eve), speed 1.08, une synthèse par réplique, silences de bord coupés, -19 LUFS, atempo 1.06,
# 0,2 s au début et 0,3 s entre les répliques. Aucune réplique refaite.
NAME = 'hacoo109'
TITLE = '3 reflexes avant Payer or champagne noir aubergine'
ROOT = ':root{--bg:#09040b}'
LINES = [
 ("Code promo Hacou, huit cent quarante-six, sur l'appli Hacou : avant de toucher Payer, trois réflexes.",
  [("Code promo HACOO846,", "Code promo Hacou, huit cent quarante-six,"), ("sur l'appli :", "sur l'appli Hacou :"), ("avant de toucher Payer,", None), ("trois réflexes.", None)]),
 ("Un : la taille. Le guide des tailles, et les avis avec photos.",
  [("Un : la taille.", None), ("Le guide des tailles,", None), ("et les avis avec photos.", None)]),
 ("La bonne taille dès la commande, c'est un retour en moins.",
  [("La bonne taille dès la commande,", None), ("c'est un retour en moins.", None)]),
 ("Deux : le code. Code promo Hacou, huit cent quarante-six, deux lettres O, et appliquer.",
  [("Deux : le code.", None), ("Code promo HACOO846,", "Code promo Hacou, huit cent quarante-six,"), ("<em>deux lettres O,</em>", None), ("et appliquer.", None)]),
 ("Trois : la ligne moins quatorze pour cent. Pas de ligne ? Tu ne paies pas encore.",
  [("Trois : la ligne -14 %.", "Trois : la ligne moins quatorze pour cent."), ("Pas de ligne ?", None), ("Tu ne paies pas encore.", None)]),
 ("Moins quatorze pour cent sur ta commande, selon les conditions de l'appli.",
  [("-14 %", "Moins quatorze pour cent"), ("sur ta commande,", None), ("selon les conditions de l'appli.", None)]),
 ("Enregistre la vidéo : les liens des articles tendance sont en bio.",
  [("Enregistre la vidéo :", None), ("les liens des articles tendance sont en bio.", None)]),
]
SPLITS = [(0.2, 6.198), (6.498, 10.037), (10.337, 12.786), (13.086, 18.28), (18.58, 23.206), (23.506, 26.661), (26.961, 30.248)]
MINLEN = 1.6
GAP = 0.26
TAIL = 1.1

CSS = '''
#hud .r{display:none}
#hud .c{border-color:#e6cfa0}
#bgtex{background:radial-gradient(90% 60% at 50% 40%,#2a1230 0%,#150918 60%,#060208 100%)}
.gold{background:linear-gradient(180deg,#fff6e6 0%,#efd9a8 40%,#c79f63 75%,#f8e8c8 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 16px rgba(240,215,170,.45))}
.pg{color:#f0dcb4;text-shadow:0 0 18px rgba(240,214,172,.4)}
.floor{background:linear-gradient(rgba(236,212,168,.4) 2px,transparent 2px) 0 0/100% 70px,linear-gradient(90deg,rgba(236,212,168,.4) 2px,transparent 2px) 0 0/90px 100%}
.rays{background:repeating-conic-gradient(rgba(240,216,174,.15) 0 4deg,transparent 4deg 14deg)}
.ccode{font-family:'Archivo Black','Arial Black',sans-serif;font-weight:400;letter-spacing:6px}
.chipk{position:absolute;left:120px;width:840px;height:140px;border-radius:40px;background:rgba(21,9,24,.94);border:5px solid #e6cfa0;display:flex;align-items:center;justify-content:center;gap:26px;white-space:nowrap;box-shadow:0 0 50px rgba(230,207,160,.22)}
.chipk .k{font:900 38px Inter;letter-spacing:2px;color:#f7eee0}
.chipk .c{font-size:66px;letter-spacing:4px;color:#efd9a8;line-height:1}
.ico{position:absolute;left:290px;width:500px;height:440px}
.lab{position:absolute;left:0;width:1080px;text-align:center;font:800 italic 54px 'Liberation Serif',serif;color:#f0dcb4;white-space:nowrap}
.dots{position:absolute;left:290px;width:500px;top:1390px;display:flex;justify-content:space-between}
.dots div{width:130px;height:130px;border-radius:50%;border:5px solid rgba(230,207,160,.35);color:rgba(230,207,160,.4);font:900 64px/120px 'DejaVu Serif',serif;text-align:center;background:rgba(21,9,24,.8)}
.dots div.on{border-color:#efd9a8;color:#150918;background:radial-gradient(circle,#fff3dc,#dcbc84);box-shadow:0 0 40px rgba(240,214,172,.55)}
.num{position:absolute;left:465px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle,#fff3dc,#dcbc84);color:#150918;font:900 92px/150px 'DejaVu Serif',serif;text-align:center;box-shadow:0 0 50px rgba(240,214,172,.5)}
.ph{position:absolute;left:250px;width:580px;height:600px;border:7px solid #e6cfa0;border-radius:60px;background:rgba(16,7,19,.92);padding:60px 46px 0;box-shadow:0 0 60px rgba(230,207,160,.18)}
.ph .tt{font:900 34px Inter;letter-spacing:2px;color:#efd9a8;text-align:center;margin-bottom:28px;white-space:nowrap}
.ph .row{display:flex;align-items:center;gap:26px;height:96px;border-bottom:3px dashed rgba(230,207,160,.22)}
.ph .row b{flex:none;width:58px;height:58px;border:5px solid #e6cfa0;border-radius:14px;color:#150918;font:900 46px/52px Inter;text-align:center}
.ph .row b.k{background:#e6cfa0}
.ph .row em{display:block;height:22px;border-radius:11px;background:rgba(230,207,160,.32)}
.cards{position:absolute;left:110px;width:860px;display:flex;justify-content:space-between}
.cards > div{width:400px;height:470px;border-radius:40px;border:6px solid #e6cfa0;background:rgba(16,7,19,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px}
.cards span{font:900 40px Inter;letter-spacing:3px;color:#f7eee0;white-space:nowrap}
.ou{position:absolute;left:0;width:1080px;text-align:center;font:700 italic 64px 'Liberation Serif',serif;color:#f0dcb4}
.rul{position:absolute;left:110px;width:860px;height:200px;border-radius:30px;background:#f4ead8;color:#1e0c22;display:flex;align-items:stretch;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.6)}
.rul div{flex:1;display:flex;align-items:center;justify-content:center;font:900 64px 'DejaVu Sans';border-right:3px solid rgba(30,12,34,.18);position:relative}
.rul div:after{content:'';position:absolute;left:0;right:0;top:0;height:36px;background:repeating-linear-gradient(90deg,#1e0c22 0 3px,transparent 3px 22px);opacity:.5}
.rul .m{background:#dcbc84}
.rev{position:absolute;left:150px;width:780px;height:240px;border-radius:40px;border:6px solid #e6cfa0;background:rgba(16,7,19,.94);display:flex;align-items:center;gap:34px;padding:0 40px}
.rev .pic{flex:none;width:170px;height:170px;border-radius:24px;background:linear-gradient(160deg,#5a2f5c,#2c1531);position:relative;overflow:hidden}
.rev .pic:before{content:'';position:absolute;left:30px;top:28px;width:44px;height:44px;border-radius:50%;background:#efd9a8}
.rev .pic:after{content:'';position:absolute;left:-10px;bottom:-30px;width:200px;height:110px;background:#1d0b21;transform:rotate(-12deg)}
.rev .st{font:400 62px 'DejaVu Sans';color:#efd9a8;letter-spacing:6px}
.rev .tx{font:800 38px Inter;color:#f7eee0;margin-top:8px;white-space:nowrap}
.case{position:absolute;left:110px;width:860px;border-radius:40px;background:#f4ead8;color:#1e0c22;padding:34px 44px 40px;box-shadow:0 30px 90px rgba(0,0,0,.7)}
.case .tt{font:900 34px Inter;letter-spacing:6px;color:#86643a;margin-bottom:18px}
.case .in{border:6px solid #1e0c22;border-radius:22px;height:150px;display:flex;align-items:center;justify-content:center;font:400 104px/1 'Archivo Black','Arial Black',sans-serif;letter-spacing:6px;background:#fffdf3}
.case .in u{text-decoration:none;border-bottom:10px solid #c49a52;padding-bottom:2px;margin:0 4px}
.case .ap{margin:26px auto 0;width:420px;height:96px;border-radius:48px;background:#1e0c22;color:#efd9a8;font:900 44px/96px Inter;text-align:center;letter-spacing:2px}
.twoO{position:absolute;left:0;width:1080px;text-align:center;font:700 italic 70px 'Liberation Serif',serif;white-space:nowrap}
.line14{position:absolute;left:150px;width:780px;border:7px solid #e6cfa0;border-radius:26px;padding:22px 0;text-align:center;font:900 64px Inter;color:#150918;background:#efd9a8;white-space:nowrap;box-shadow:0 0 60px rgba(240,214,172,.45)}
.big14{position:absolute;left:0;width:1080px;text-align:center;font:900 230px 'DejaVu Serif',serif;line-height:1;white-space:nowrap}
.sub2{position:absolute;left:0;width:1080px;text-align:center;font:700 italic 72px 'Liberation Serif',serif;white-space:nowrap}
.cnd{position:absolute;left:120px;width:840px;text-align:center;font:700 42px Inter;color:#ddd0c4;white-space:nowrap}
.endc{position:absolute;left:130px;width:820px;border-radius:40px;background:#f4ead8;color:#1e0c22;text-align:center;padding:34px 20px 40px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.endc .k{font:900 50px Inter;letter-spacing:6px;color:#86643a}
.endc .c{font:400 110px/1.15 'Archivo Black','Arial Black',sans-serif;letter-spacing:4px;margin-top:4px}
.endc .s{font:800 40px Inter;margin-top:8px}
.bio{position:absolute;left:0;width:1080px;text-align:center;font:800 36px Inter;letter-spacing:4px;color:#f7eee0;white-space:nowrap}

.pay{position:absolute;left:240px;width:600px;height:150px;border-radius:75px;background:linear-gradient(180deg,#f8e8c8,#c79f63);color:#150918;font:900 70px/150px Inter;letter-spacing:6px;text-align:center;box-shadow:0 0 70px rgba(240,214,172,.45)}
.stopb{position:absolute;left:590px;width:390px;white-space:nowrap;height:110px;border-radius:24px;background:#b8324a;color:#fff3ea;font:900 50px/110px Inter;letter-spacing:3px;text-align:center;transform:rotate(-8deg);box-shadow:0 14px 40px rgba(0,0,0,.6)}
.okc{position:absolute;left:640px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle,#fff3dc,#dcbc84);color:#150918;font:900 96px/150px 'DejaVu Sans';text-align:center;box-shadow:0 0 50px rgba(240,214,172,.5)}
.nol{position:absolute;left:150px;width:780px;border:6px dashed rgba(230,207,160,.6);border-radius:26px;padding:22px 0;text-align:center;font:800 italic 58px 'Liberation Serif',serif;color:#f0dcb4;white-space:nowrap}
'''


def hd(top, items):
    out = []
    for cls, txt, g, st in items:
        a = f' data-g="{g}" data-fx="tw"' if g else ''
        s = f' style="{st}"' if st else ''
        out.append(f'<div class="{cls}"{s}{a}>{txt}</div>')
    return f'<div class="hd" style="top:{top}px;left:90px;width:900px">' + ''.join(out) + '</div>'


def chip(top, g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="chipk" style="top:{top}px"{a}><span class="k">CODE PROMO :</span><span class="c ccode">HACOO846</span></div>'


def dots(lit, g=None):
    a = f' data-g="{g}" data-fx="pop"' if g else ''
    return '<div class="dots"' + a + '>' + ''.join(f'<div class="{"on" if k == lit else ""}">{k}</div>' for k in (1, 2, 3)) + '</div>'


TSHIRT = '''<svg viewBox="0 0 500 440" width="500" height="440" fill="none" stroke="#f0dcb4" stroke-width="10" stroke-linejoin="round" stroke-linecap="round">
 <path d="M175 70 Q250 115 325 70 L405 105 L450 185 L385 215 L370 190 L370 380 L130 380 L130 190 L115 215 L50 185 L95 105 Z"/>
 <path d="M200 78 Q250 128 300 78" stroke-width="7"/>
 <path d="M20 300 L95 300 M70 275 L95 300 L70 325" stroke="#ff8a6a"/><path d="M480 300 L405 300 M430 275 L405 300 L430 325" stroke="#ff8a6a"/>
</svg>'''

TSHIRT = '''<svg viewBox="0 0 500 440" width="500" height="440" fill="none" stroke="#f0dcb4" stroke-width="10" stroke-linejoin="round" stroke-linecap="round">
 <path d="M175 70 Q250 115 325 70 L405 105 L450 185 L385 215 L370 190 L370 380 L130 380 L130 190 L115 215 L50 185 L95 105 Z"/>
 <path d="M200 78 Q250 128 300 78" stroke-width="7"/>
</svg>'''

BODY = hud('FRANCE · AVANT PAYER', 'CODE PROMO') + """
  <div class="scene" data-s="0"><div class="floor"></div><div class="rays" style="top:700px"></div>""" + hd(240, [
    ('h1', '3 RÉFLEXES', None, 'font-size:104px'),
    ('it pg', 'avant Payer.', None, 'font-size:84px'),
    ('h1 gold', 'ZÉRO RETOUR.', None, 'font-size:100px;margin-top:6px')]) + chip(640) + """
   <div class="pay" style="top:900px">PAYER</div>
   <div class="stopb" style="top:770px" data-g="0.2" data-fx="stamp">PAS ENCORE</div>
   <div class="lab" style="top:1110px" data-g="0.3" data-fx="up">d’abord, trois réflexes</div>
   """ + dots(0, '0.3') + """
   <div class="spark" style="left:150px;top:640px">✦</div><div class="spark" style="left:890px;top:1150px">✦</div></div>
  <div class="scene" data-s="1" data-in="right"><div class="num" style="top:230px" data-g="1.0" data-fx="stamp">1</div>""" + hd(410, [
    ('h1', 'LA TAILLE', '1.0', 'font-size:90px'), ('it pg', 'guide + avis photos', '1.1', 'font-size:72px')]) + """
   <div class="rul" style="top:680px" data-g="1.1" data-fx="left"><div>S</div><div class="m">M</div><div>L</div><div>XL</div></div>
   <div class="lab" style="top:910px;font-size:46px" data-g="1.1" data-fx="fade">guide des tailles</div>
   <div class="rev" style="top:1030px" data-g="1.2" data-fx="up"><div class="pic"></div><div><div class="st">★★★★★</div><div class="tx">avis avec photos</div></div></div>
   """ + dots(1) + """</div>
  <div class="scene" data-s="2" data-in="up"><div class="rays" style="top:600px"></div>""" + hd(300, [
    ('h1', 'LA BONNE TAILLE', '2.0', 'font-size:82px'), ('it pg', 'dès la commande', '2.0', 'font-size:74px')]) + """
   <div class="ico" style="top:640px" data-g="2.0" data-fx="pop">""" + TSHIRT + """</div>
   <div class="okc" style="top:640px" data-g="2.1" data-fx="stamp">✓</div>
   <div class="sub2 gold" style="top:1130px" data-g="2.1" data-fx="up">= un retour en moins</div>
   """ + dots(1) + """</div>
  <div class="scene" data-s="3" data-in="pop"><div class="num" style="top:200px" data-g="3.0" data-fx="stamp">2</div>""" + hd(380, [
    ('h1', 'LE CODE', '3.0', 'font-size:90px')]) + """
   <div class="case" style="top:540px" data-g="3.1" data-fx="up"><div class="tt">CODE PROMO</div>
    <div class="in">HAC<u>O</u><u>O</u>846</div><div class="ap" data-g="3.3" data-fx="pop">APPLIQUER</div></div>
   <div class="twoO gold" style="top:1060px" data-g="3.2" data-fx="up">deux lettres O, pas de zéro</div>
   """ + dots(2) + """</div>
  <div class="scene" data-s="4" data-in="up"><div class="num" style="top:200px" data-g="4.0" data-fx="stamp">3</div>""" + hd(380, [
    ('h1', 'LA LIGNE', '4.0', 'font-size:90px')]) + """
   <div class="line14" style="top:560px" data-g="4.0" data-fx="stamp" data-slow="4.0">✔ Code promo : -14 %</div>
   <div class="nol" style="top:800px" data-g="4.1" data-fx="up">pas de ligne ?</div>
   <div class="pay" style="top:1080px" data-g="4.2" data-fx="fade">PAYER</div>
   <div class="stopb" style="top:960px" data-g="4.2" data-fx="stamp">PAS ENCORE</div>
   """ + dots(3) + """</div>
  <div class="scene" data-s="5" data-in="up"><div class="rays" style="top:180px"></div>
   <div class="big14 gold" style="top:420px" data-g="5.0" data-fx="stamp">-14 %</div>
   <div class="sub2 pg" style="top:690px" data-g="5.1" data-fx="up">sur ta commande</div>
   <div class="cnd" style="top:830px" data-g="5.2" data-fx="fade">selon les conditions de l'appli</div>
   <div class="lab" style="top:1000px;font-size:50px" data-g="5.2" data-fx="fade">bonne taille · bon code · zéro retour</div></div>
  <div class="scene" data-s="6" data-in="pop"><div class="floor"></div>""" + hd(240, [('h1', 'ENREGISTRE-LA', '6.0', 'font-size:84px'), ('it pg', 'avant ta prochaine commande', '6.0', 'font-size:62px')]) + """
   <div class="endc" style="top:520px" data-g="6.0" data-fx="stamp"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="s">-14 % sur ta commande</div></div>
   <div class="bio" style="top:960px" data-g="6.1" data-fx="fade">LIENS DES ARTICLES TENDANCE EN BIO</div>
   <div class="cond" style="top:1060px">-14 % avec le code promo HACOO846<br>Offre soumise aux conditions de l'appli</div></div>
"""
