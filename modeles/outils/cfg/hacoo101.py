import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from luxe import *
# Hacoo, 21/12/2026, vidéo du soir (compte affiliation hzklink846, tâche de 16:30) - style V3 nuit & or, accent or pâle sur vert bouteille très sombre.
# Sujet R retours « Trop petit ? Avant un retour, pense à ça » (fiche « Vidéo 2 » du brief du 21/12) :
# 1) lire les conditions de retour dans l'appli (sans chiffre) ; 2) l'offrir ou le revendre en seconde main (sans nom de site) ;
# 3) la prochaine fois : guide des tailles + avis avec photos ; puis le code pour la prochaine commande, ligne -14 %.
# Sans témoignage, sans « compte bloqué », le retour n'est jamais présenté comme interdit.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : le nom de l'appli n'est jamais écrit hors du code, seulement dit à l'oral.
# Voix : Speko Marc (azure, fr-FR-Marc:MAI-Voice-2.1), speed 1.08, une synthèse par réplique, silences de bord coupés,
# -19 LUFS, atempo 1.07, 0,2 s au début et 0,3 s entre les répliques. Aucune réplique refaite.
NAME = 'hacoo101'
TITLE = 'Trop petit avant un retour or pale vert bouteille'
ROOT = ':root{--bg:#030a07}'
LINES = [
 ("Code promo Hacou, huit cent quarante-six, sur l'appli Hacou : ton article est trop petit ? Avant un retour, pense à ça.",
  [("Code promo HACOO846,", "Code promo Hacou, huit cent quarante-six,"), ("sur l'appli :", "sur l'appli Hacou :"), ("ton article est trop petit ?", None), ("Avant un retour,", None), ("pense à ça.", None)]),
 ("Un : lis les conditions de retour, directement dans l'appli.",
  [("Un :", None), ("lis les conditions de retour,", None), ("directement dans l'appli.", None)]),
 ("Deux : il peut faire plaisir à quelqu'un, ou partir en seconde main.",
  [("Deux :", None), ("il peut faire plaisir à quelqu'un,", None), ("ou partir en seconde main.", None)]),
 ("Trois : la prochaine fois, regarde le guide des tailles et les avis avec photos.",
  [("Trois :", None), ("la prochaine fois,", None), ("regarde le guide des tailles", None), ("et les avis avec photos.", None)]),
 ("Et pour ta prochaine commande : code promo Hacou, huit cent quarante-six. Deux lettres O.",
  [("Et pour ta prochaine commande :", None), ("code promo HACOO846.", "code promo Hacou, huit cent quarante-six."), ("Deux lettres O.", None)]),
 ("Moins quatorze pour cent sur ta commande, selon les conditions de l'appli.",
  [("-14 %", "Moins quatorze pour cent"), ("sur ta commande,", None), ("selon les conditions de l'appli.", None)]),
 ("Enregistre la vidéo : les liens des articles tendance sont en bio.",
  [("Enregistre la vidéo :", None), ("les liens des articles tendance sont en bio.", None)]),
]
SPLITS = [(0.2, 5.732), (6.032, 9.157), (9.457, 13.377), (13.677, 16.757), (17.057, 22.059), (22.359, 24.987), (25.287, 28.97)]
MINLEN = 1.6
GAP = 0.28
TAIL = 1.6

CSS = '''
#hud .r{display:none}
#hud .c{border-color:#e9dba0}
#bgtex{background:radial-gradient(90% 60% at 50% 40%,#0f2a1f 0%,#06150f 60%,#020805 100%)}
.gold{background:linear-gradient(180deg,#fffbea 0%,#f2e4ab 40%,#cdb46c 75%,#f7ecc0 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 16px rgba(240,225,160,.45))}
.pg{color:#efe2aa;text-shadow:0 0 18px rgba(240,226,170,.4)}
.floor{background:linear-gradient(rgba(235,220,160,.4) 2px,transparent 2px) 0 0/100% 70px,linear-gradient(90deg,rgba(235,220,160,.4) 2px,transparent 2px) 0 0/90px 100%}
.rays{background:repeating-conic-gradient(rgba(240,228,170,.15) 0 4deg,transparent 4deg 14deg)}
.ccode{font-family:'Archivo Black','Arial Black',sans-serif;font-weight:400;letter-spacing:6px}
.chipk{position:absolute;left:120px;width:840px;height:140px;border-radius:40px;background:rgba(6,22,15,.94);border:5px solid #e9dba0;display:flex;align-items:center;justify-content:center;gap:26px;white-space:nowrap;box-shadow:0 0 50px rgba(233,219,160,.22)}
.chipk .k{font:900 38px Inter;letter-spacing:2px;color:#f6f0dc}
.chipk .c{font-size:66px;letter-spacing:4px;color:#f2e4ab;line-height:1}
.ico{position:absolute;left:290px;width:500px;height:440px}
.lab{position:absolute;left:0;width:1080px;text-align:center;font:800 italic 54px 'Liberation Serif',serif;color:#efe2aa;white-space:nowrap}
.dots{position:absolute;left:290px;width:500px;top:1390px;display:flex;justify-content:space-between}
.dots div{width:130px;height:130px;border-radius:50%;border:5px solid rgba(233,219,160,.35);color:rgba(233,219,160,.4);font:900 64px/120px 'DejaVu Serif',serif;text-align:center;background:rgba(6,22,15,.8)}
.dots div.on{border-color:#f2e4ab;color:#06150f;background:radial-gradient(circle,#fff8dc,#e3cf86);box-shadow:0 0 40px rgba(240,226,170,.55)}
.num{position:absolute;left:465px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle,#fff8dc,#e3cf86);color:#06150f;font:900 92px/150px 'DejaVu Serif',serif;text-align:center;box-shadow:0 0 50px rgba(240,226,170,.5)}
.ph{position:absolute;left:250px;width:580px;height:600px;border:7px solid #e9dba0;border-radius:60px;background:rgba(4,16,11,.92);padding:60px 46px 0;box-shadow:0 0 60px rgba(233,219,160,.18)}
.ph .tt{font:900 34px Inter;letter-spacing:2px;color:#f2e4ab;text-align:center;margin-bottom:28px;white-space:nowrap}
.ph .row{display:flex;align-items:center;gap:26px;height:96px;border-bottom:3px dashed rgba(233,219,160,.22)}
.ph .row b{flex:none;width:58px;height:58px;border:5px solid #e9dba0;border-radius:14px;color:#06150f;font:900 46px/52px Inter;text-align:center}
.ph .row b.k{background:#e9dba0}
.ph .row em{display:block;height:22px;border-radius:11px;background:rgba(233,219,160,.32)}
.cards{position:absolute;left:110px;width:860px;display:flex;justify-content:space-between}
.cards > div{width:400px;height:470px;border-radius:40px;border:6px solid #e9dba0;background:rgba(4,16,11,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px}
.cards span{font:900 40px Inter;letter-spacing:3px;color:#f6f0dc;white-space:nowrap}
.ou{position:absolute;left:0;width:1080px;text-align:center;font:700 italic 64px 'Liberation Serif',serif;color:#efe2aa}
.rul{position:absolute;left:110px;width:860px;height:200px;border-radius:30px;background:#f3ecd2;color:#0b1d15;display:flex;align-items:stretch;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.6)}
.rul div{flex:1;display:flex;align-items:center;justify-content:center;font:900 64px 'DejaVu Sans';border-right:3px solid rgba(11,29,21,.18);position:relative}
.rul div:after{content:'';position:absolute;left:0;right:0;top:0;height:36px;background:repeating-linear-gradient(90deg,#0b1d15 0 3px,transparent 3px 22px);opacity:.5}
.rul .m{background:#e3cf86}
.rev{position:absolute;left:150px;width:780px;height:240px;border-radius:40px;border:6px solid #e9dba0;background:rgba(4,16,11,.94);display:flex;align-items:center;gap:34px;padding:0 40px}
.rev .pic{flex:none;width:170px;height:170px;border-radius:24px;background:linear-gradient(160deg,#2f5a46,#16352a);position:relative;overflow:hidden}
.rev .pic:before{content:'';position:absolute;left:30px;top:28px;width:44px;height:44px;border-radius:50%;background:#f2e4ab}
.rev .pic:after{content:'';position:absolute;left:-10px;bottom:-30px;width:200px;height:110px;background:#0d241b;transform:rotate(-12deg)}
.rev .st{font:400 62px 'DejaVu Sans';color:#f2e4ab;letter-spacing:6px}
.rev .tx{font:800 38px Inter;color:#f6f0dc;margin-top:8px;white-space:nowrap}
.case{position:absolute;left:110px;width:860px;border-radius:40px;background:#f3ecd2;color:#0b1d15;padding:34px 44px 40px;box-shadow:0 30px 90px rgba(0,0,0,.7)}
.case .tt{font:900 34px Inter;letter-spacing:6px;color:#7a6a2c;margin-bottom:18px}
.case .in{border:6px solid #0b1d15;border-radius:22px;height:150px;display:flex;align-items:center;justify-content:center;font:400 104px/1 'Archivo Black','Arial Black',sans-serif;letter-spacing:6px;background:#fffdf3}
.case .in u{text-decoration:none;border-bottom:10px solid #c9a93a;padding-bottom:2px;margin:0 4px}
.case .ap{margin:26px auto 0;width:420px;height:96px;border-radius:48px;background:#0b1d15;color:#f2e4ab;font:900 44px/96px Inter;text-align:center;letter-spacing:2px}
.twoO{position:absolute;left:0;width:1080px;text-align:center;font:700 italic 70px 'Liberation Serif',serif;white-space:nowrap}
.line14{position:absolute;left:150px;width:780px;border:7px solid #e9dba0;border-radius:26px;padding:22px 0;text-align:center;font:900 64px Inter;color:#06150f;background:#f2e4ab;white-space:nowrap;box-shadow:0 0 60px rgba(240,226,170,.45)}
.big14{position:absolute;left:0;width:1080px;text-align:center;font:900 230px 'DejaVu Serif',serif;line-height:1;white-space:nowrap}
.sub2{position:absolute;left:0;width:1080px;text-align:center;font:700 italic 72px 'Liberation Serif',serif;white-space:nowrap}
.cnd{position:absolute;left:120px;width:840px;text-align:center;font:700 42px Inter;color:#d9d3bd;white-space:nowrap}
.endc{position:absolute;left:130px;width:820px;border-radius:40px;background:#f3ecd2;color:#0b1d15;text-align:center;padding:34px 20px 40px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.endc .k{font:900 50px Inter;letter-spacing:6px;color:#7a6a2c}
.endc .c{font:400 110px/1.15 'Archivo Black','Arial Black',sans-serif;letter-spacing:4px;margin-top:4px}
.endc .s{font:800 40px Inter;margin-top:8px}
.bio{position:absolute;left:0;width:1080px;text-align:center;font:800 36px Inter;letter-spacing:4px;color:#f6f0dc;white-space:nowrap}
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


TSHIRT = '''<svg viewBox="0 0 500 440" width="500" height="440" fill="none" stroke="#efe2aa" stroke-width="10" stroke-linejoin="round" stroke-linecap="round">
 <path d="M175 70 Q250 115 325 70 L405 105 L450 185 L385 215 L370 190 L370 380 L130 380 L130 190 L115 215 L50 185 L95 105 Z"/>
 <path d="M200 78 Q250 128 300 78" stroke-width="7"/>
 <path d="M20 300 L95 300 M70 275 L95 300 L70 325" stroke="#ff8a6a"/><path d="M480 300 L405 300 M430 275 L405 300 L430 325" stroke="#ff8a6a"/>
</svg>'''

GIFT = '''<svg viewBox="0 0 220 220" width="220" height="220" fill="none" stroke="#efe2aa" stroke-width="9" stroke-linejoin="round" stroke-linecap="round">
 <rect x="30" y="90" width="160" height="110" rx="8"/><rect x="20" y="60" width="180" height="40" rx="8"/>
 <path d="M110 60 L110 200"/><path d="M110 60 Q70 10 55 40 Q50 60 110 60 Q170 60 165 40 Q150 10 110 60"/>
</svg>'''

TAG = '''<svg viewBox="0 0 220 220" width="220" height="220" fill="none" stroke="#efe2aa" stroke-width="9" stroke-linejoin="round" stroke-linecap="round">
 <path d="M30 110 L110 30 L190 30 L190 110 L110 190 Z"/><circle cx="155" cy="65" r="14"/>
 <path d="M80 120 Q110 85 140 120" stroke-width="7"/><path d="M128 110 L140 120 L126 130" stroke-width="7"/>
 <path d="M140 128 Q110 163 80 128" stroke-width="7"/><path d="M92 138 L80 128 L94 118" stroke-width="7"/>
</svg>'''

BODY = hud('FRANCE · AVANT UN RETOUR', 'CODE PROMO') + '''
  <div class="scene" data-s="0"><div class="floor"></div><div class="rays" style="top:700px"></div>''' + hd(250, [
    ('h1', 'TROP PETIT ?', None, 'font-size:100px'),
    ('it pg', 'Avant un retour,', None, 'font-size:80px'),
    ('h1 gold', 'PENSE À ÇA', None, 'font-size:100px;margin-top:6px')]) + chip(620) + '''
   <div class="ico" style="top:820px">''' + TSHIRT + '''</div>
   <div class="lab" style="top:1270px" data-g="0.2" data-fx="up">trop petit…</div>
   ''' + dots(0, '0.3') + '''
   <div class="spark" style="left:150px;top:620px">✦</div><div class="spark" style="left:890px;top:930px">✦</div></div>
  <div class="scene" data-s="1" data-in="right"><div class="num" style="top:230px" data-g="1.0" data-fx="stamp">1</div>''' + hd(410, [
    ('h1', 'LIS LES CONDITIONS', '1.1', 'font-size:76px'), ('it pg', 'de retour, dans l’appli', '1.2', 'font-size:70px')]) + '''
   <div class="ph" style="top:690px" data-g="1.1" data-fx="up"><div class="tt">CONDITIONS DE RETOUR</div>
    <div class="row"><b class="k" data-g="1.1" data-fx="pop">✓</b><div style="flex:1"><em style="width:80%"></em></div></div>
    <div class="row"><b class="k" data-g="1.2" data-fx="pop">✓</b><div style="flex:1"><em style="width:62%"></em></div></div>
    <div class="row"><b class="k" data-g="1.2" data-fx="pop">✓</b><div style="flex:1"><em style="width:72%"></em></div></div>
    <div class="row" style="border:0"><b></b><div style="flex:1"><em style="width:50%"></em></div></div></div>
   ''' + dots(1) + '''</div>
  <div class="scene" data-s="2" data-in="left"><div class="num" style="top:230px" data-g="2.0" data-fx="stamp">2</div>''' + hd(410, [
    ('h1', 'FAIS PLAISIR', '2.1', 'font-size:80px'), ('it pg', 'ou seconde main', '2.2', 'font-size:74px')]) + '''
   <div class="cards" style="top:720px"><div data-g="2.1" data-fx="pop">''' + GIFT + '''<span>À OFFRIR</span></div><div data-g="2.2" data-fx="pop">''' + TAG + '''<span>SECONDE MAIN</span></div></div>
   <div class="ou" style="top:1240px" data-g="2.2" data-fx="fade">au lieu de le laisser au placard</div>
   ''' + dots(2) + '''</div>
  <div class="scene" data-s="3" data-in="up"><div class="num" style="top:230px" data-g="3.0" data-fx="stamp">3</div>''' + hd(410, [
    ('h1', 'LA PROCHAINE FOIS', '3.1', 'font-size:78px'), ('it pg', 'tailles + avis photos', '3.2', 'font-size:72px')]) + '''
   <div class="rul" style="top:700px" data-g="3.2" data-fx="left"><div>S</div><div class="m">M</div><div>L</div><div>XL</div></div>
   <div class="lab" style="top:930px;font-size:46px" data-g="3.2" data-fx="fade">guide des tailles</div>
   <div class="rev" style="top:1040px" data-g="3.3" data-fx="up"><div class="pic"></div><div><div class="st">★★★★★</div><div class="tx">avis avec photos</div></div></div>
   ''' + dots(3) + '''</div>
  <div class="scene" data-s="4" data-in="pop"><div class="floor"></div>''' + hd(260, [
    ('h1', 'ET POUR TA', '4.0', 'font-size:84px'), ('it pg', 'prochaine commande', '4.0', 'font-size:78px')]) + '''
   <div class="case" style="top:560px" data-g="4.1" data-fx="up"><div class="tt">CODE PROMO</div>
    <div class="in">HAC<u>O</u><u>O</u>846</div><div class="ap">APPLIQUER</div></div>
   <div class="twoO gold" style="top:1080px" data-g="4.2" data-fx="up">deux lettres O, pas de zéro</div></div>
  <div class="scene" data-s="5" data-in="up"><div class="rays" style="top:180px"></div>
   <div class="line14" style="top:330px" data-g="5.0" data-fx="stamp" data-slow="5.0">✔ Code promo : -14 %</div>
   <div class="big14 gold" style="top:560px" data-g="5.0" data-fx="stamp">-14 %</div>
   <div class="sub2 pg" style="top:830px" data-g="5.1" data-fx="up">sur ta commande</div>
   <div class="cnd" style="top:970px" data-g="5.2" data-fx="fade">selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop"><div class="floor"></div>''' + hd(240, [('h1', 'ENREGISTRE-LA', '6.0', 'font-size:84px'), ('it pg', 'avant ta prochaine commande', '6.0', 'font-size:62px')]) + '''
   <div class="endc" style="top:520px" data-g="6.0" data-fx="stamp"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="s">-14 % sur ta commande</div></div>
   <div class="bio" style="top:960px" data-g="6.1" data-fx="fade">LIENS DES ARTICLES TENDANCE EN BIO</div>
   <div class="cond" style="top:1060px">-14 % avec le code promo HACOO846<br>Offre soumise aux conditions de l'appli</div></div>
'''
