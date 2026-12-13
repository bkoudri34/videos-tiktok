import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from luxe import *
# Hacoo, 13/12/2026, vidéo du soir (compte affiliation hzklink846, tâche de 16:30) - style V3 nuit & or, accent or rose sur noir bleuté.
# Quiz « Code promo : 3 idées reçues, vrai ou faux ? » (fiche « Vidéo 1 » du brief du 11/12, jamais fabriquée) :
# 1) le code se met après avoir payé -> FAUX (avant, dans la case code promo) ; 2) il s'écrit avec des zéros -> FAUX (deux lettres O) ;
# 3) pas de ligne -14 %, c'est appliqué quand même -> FAUX (pas de ligne, pas de réduction : vérifier avant de payer).
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : le nom de l'appli n'est jamais écrit hors du code, seulement dit à l'oral. Sans sujet R.
# Voix : Speko Eve (xai), speed 1.08, une synthèse par réplique, silences internes plafonnés à 0,14 s, atempo 1.15,
# -19 LUFS, 0,2 s au début et 0,3 s entre les répliques. Aucune réplique refaite.
NAME = 'hacoo89'
TITLE = 'Quiz vrai ou faux or rose'
ROOT = ':root{--bg:#070a12}'
LINES = [
 ("Sur l'appli Hacou, le code promo Hacou, huit cent quarante-six : trois idées reçues. Vrai ou faux ?",
  [("Code promo HACOO846 :", "Sur l'appli Hacou, le code promo Hacou, huit cent quarante-six :"), ("3 idées reçues.", "trois idées reçues."), ("Vrai ou faux ?", None)]),
 ("Un : le code se met après avoir payé. Faux ! Il se met avant, dans la case code promo.",
  [("Un :", None), ("le code se met après avoir payé.", None), ("Faux !", None), ("Il se met avant,", None), ("dans la case code promo.", None)]),
 ("Deux : il s'écrit avec des zéros. Faux ! Ce sont deux lettres O.",
  [("Deux :", None), ("il s'écrit avec des zéros.", None), ("Faux !", None), ("Ce sont deux lettres O.", None)]),
 ("Trois : pas de ligne moins quatorze pour cent ? C'est appliqué quand même. Faux !",
  [("Trois :", None), ("pas de ligne -14 % ?", "pas de ligne moins quatorze pour cent ?"), ("C'est appliqué quand même.", None), ("Faux !", None)]),
 ("Pas de ligne, pas de réduction. Vérifie-la avant de payer.",
  [("Pas de ligne,", None), ("pas de réduction.", None), ("Vérifie-la avant de payer.", None)]),
 ("Tu as moins quatorze pour cent sur ta commande, selon les conditions de l'appli.",
  [("Tu as -14 %", "Tu as moins quatorze pour cent"), ("sur ta commande,", None), ("selon les conditions de l'appli.", None)]),
 ("Code promo Hacou, huit cent quarante-six. Enregistre la vidéo : les liens des articles tendance sont en bio.",
  [("Code promo HACOO846.", "Code promo Hacou, huit cent quarante-six."), ("Enregistre la vidéo :", None), ("les liens des articles tendance sont en bio.", None)]),
]
SPLITS = [(0.2, 4.932), (5.232, 9.693), (9.993, 13.159), (13.459, 17.025), (17.325, 20.085), (20.385, 23.53), (23.83, 29.327)]
MINLEN = 1.6
GAP = 0.26
TAIL = 1.5

CSS = '''
#hud .r{display:none}
#bgtex{background:radial-gradient(90% 60% at 50% 40%,#151a2a 0%,#090c16 60%,#04050a 100%)}
.rose{color:#f2b8a2;text-shadow:0 0 18px rgba(242,170,140,.45)}
.ccode{font-family:'Archivo Black','Arial Black',sans-serif;font-weight:400;letter-spacing:6px}
.chipk{position:absolute;left:120px;width:840px;height:150px;border-radius:40px;background:rgba(16,18,30,.92);border:5px solid #e9a98f;display:flex;align-items:center;justify-content:center;gap:26px;white-space:nowrap;box-shadow:0 0 50px rgba(233,169,143,.25)}
.chipk .k{font:900 38px Inter;letter-spacing:2px;color:#f4e6de}
.chipk .c{font-size:68px;letter-spacing:4px;color:#f3c766;line-height:1}
.tag{position:absolute;left:0;width:1080px;text-align:center;font:800 36px Inter;letter-spacing:8px;color:#f2b8a2}
.quote{position:absolute;left:100px;width:880px;text-align:center;font:700 italic 74px/1.18 'Liberation Serif',serif;color:#fbf3ea}
.faux{position:absolute;left:310px;width:460px;height:190px;border:12px solid #ff5a52;border-radius:28px;color:#ff5a52;font:900 136px/166px Inter;text-align:center;letter-spacing:6px;transform-origin:center;background:rgba(40,6,8,.55);box-shadow:0 0 40px rgba(255,80,70,.35)}
.fix{position:absolute;left:0;width:1080px;text-align:center}
.fix .a{font:900 66px Inter;color:#fff;text-transform:uppercase;white-space:nowrap;text-shadow:0 0 18px rgba(255,236,220,.45)}
.fix .b{font:700 italic 64px 'Liberation Serif',serif;white-space:nowrap;margin-top:6px}
.meds{position:absolute;left:150px;width:780px;display:flex;justify-content:space-between}
.med{width:220px;height:220px;border-radius:50%;border:5px solid #e9a98f;background:radial-gradient(circle,#1c1d2c,#090a12);display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 0 40px rgba(233,169,143,.25)}
.med b{font:900 110px/1 'DejaVu Serif',serif;color:#f3c766}
.med span{font:800 28px Inter;color:#f4e6de;letter-spacing:3px;margin-top:6px}
.med.x b{font:900 64px/1 Inter;color:#ff5a52;letter-spacing:2px}
.oz{position:absolute;left:150px;width:780px;display:flex;justify-content:space-between}
.oz div{width:360px;height:330px;border-radius:36px;background:rgba(16,18,30,.92);display:flex;flex-direction:column;align-items:center;justify-content:center}
.oz .ok{border:6px solid #4fd19a}.oz .no{border:6px solid #ff5a52}
.oz b{font:400 200px/1 'Archivo Black','Arial Black',sans-serif;color:#fbf3ea}
.oz .no b{font:700 200px/1 'DejaVu Sans Mono',monospace}
.oz span{font:900 36px Inter;letter-spacing:3px;margin-top:14px}
.oz .ok span{color:#4fd19a}.oz .no span{color:#ff5a52}
.empty{position:absolute;left:150px;width:780px;height:120px;border-radius:26px;border:5px dashed rgba(244,230,222,.45);display:flex;align-items:center;justify-content:space-between;padding:0 40px;font:800 44px Inter;color:rgba(244,230,222,.6);white-space:nowrap}
.ord{position:absolute;left:170px;width:740px;border-radius:36px;background:#f7efe9;color:#141522;padding:34px 44px 40px;box-shadow:0 30px 90px rgba(0,0,0,.7)}
.ord .tt{font:900 34px Inter;letter-spacing:6px;color:#b0604a;text-align:center;margin-bottom:18px}
.ord .r{display:flex;align-items:center;gap:22px;padding:14px 0;border-bottom:3px dashed rgba(0,0,0,.14)}
.ord .r i{display:block;width:70px;height:70px;border-radius:16px;background:#e3d8d1}
.ord .r em{display:block;height:24px;border-radius:12px;background:#d9cdc5}
.ord .cp{margin-top:20px;border:6px solid #b0604a;border-radius:20px;padding:16px 22px;font:900 50px Inter;color:#b0604a;white-space:nowrap;text-align:center;background:#fde7de}
.big14{position:absolute;left:0;width:1080px;text-align:center;font:900 230px 'DejaVu Serif',serif;line-height:1;white-space:nowrap}
.sub2{position:absolute;left:0;width:1080px;text-align:center;font:700 italic 72px 'Liberation Serif',serif;white-space:nowrap}
.cnd{position:absolute;left:120px;width:840px;text-align:center;font:700 40px Inter;color:#d8cdc6;white-space:nowrap}
.rec3{position:absolute;left:160px;width:760px;display:flex;justify-content:space-between}
.rec3 div{width:230px;height:120px;border:7px solid #ff5a52;border-radius:20px;color:#ff5a52;font:900 54px/106px Inter;text-align:center;transform:rotate(-6deg);background:rgba(40,6,8,.5)}
.endc{position:absolute;left:130px;width:820px;border-radius:40px;background:#f7efe9;color:#141522;text-align:center;padding:34px 20px 40px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.endc .k{font:900 50px Inter;letter-spacing:6px;color:#b0604a}
.endc .c{font:400 110px/1.15 'Archivo Black','Arial Black',sans-serif;letter-spacing:4px;margin-top:4px}
.endc .s{font:800 40px Inter;margin-top:8px}
.bio{position:absolute;left:0;width:1080px;text-align:center;font:800 36px Inter;letter-spacing:4px;color:#f4e6de;white-space:nowrap}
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


def idea(n, quote, gq, gf):
    return (f'<div class="tag" style="top:330px" data-g="{n}.0" data-fx="fade">IDÉE REÇUE {n}/3</div>'
            f'<div class="quote" style="top:410px" data-g="{gq}" data-fx="up">« {quote} »</div>'
            f'<div class="faux" style="top:{"720" if n != 3 else "800"}px" data-g="{gf}" data-fx="stamp">FAUX</div>')


BODY = hud('FRANCE · QUIZ DU SOIR', 'CODE PROMO') + '''
  <div class="scene" data-s="0"><div class="floor"></div><div class="rays" style="top:560px"></div>''' + hd(260, [
    ('h1', 'CODE PROMO :', None, 'font-size:84px'),
    ('it rose', '3 idées reçues,', None, 'font-size:80px'),
    ('h1 gold', 'VRAI OU FAUX ?', None, 'font-size:96px;margin-top:8px')]) + chip(700) + '''
   <div class="meds" style="top:960px"><div class="med" data-g="0.1" data-fx="pop"><b>?</b><span>1/3</span></div><div class="med" data-g="0.1" data-fx="pop"><b>?</b><span>2/3</span></div><div class="med" data-g="0.2" data-fx="pop"><b>?</b><span>3/3</span></div></div>
   <div class="spark" style="left:150px;top:640px">✦</div><div class="spark" style="left:890px;top:900px">✦</div></div>
  <div class="scene" data-s="1" data-in="right">''' + idea(1, 'Le code se met après avoir payé', '1.1', '1.2') + '''
   <div class="fix" style="top:1000px" data-g="1.3" data-fx="up"><div class="a">✔ AVANT DE VALIDER</div><div class="b rose">dans la case code promo</div></div>
   <div class="empty" style="top:1240px;border-style:solid;border-color:#e9a98f;color:#f4e6de" data-g="1.4" data-fx="pop"><span>CODE PROMO</span><span style="color:#f3c766">▢ ▢ ▢</span></div></div>
  <div class="scene" data-s="2" data-in="left">''' + idea(2, 'Il s’écrit avec des zéros', '2.1', '2.2') + '''
   <div class="oz" style="top:960px" data-g="2.3" data-fx="up"><div class="ok"><b>O</b><span>✔ LETTRE O</span></div><div class="no"><b>0</b><span>✘ ZÉRO</span></div></div>
   ''' + chip(1340, '2.3', 'pop') + '''</div>
  <div class="scene" data-s="3" data-in="up">''' + idea(3, 'Pas de ligne -14 % ? C’est appliqué quand même', '3.1', '3.3') + '''
   <div class="empty" style="top:1100px" data-g="3.2" data-fx="fade"><span>Code promo</span><span>— — —</span></div></div>
  <div class="scene" data-s="4" data-in="pop">''' + hd(260, [('h1', 'PAS DE LIGNE,', '4.0', 'font-size:80px'), ('it rose', 'pas de réduction', '4.1', 'font-size:76px')]) + '''
   <div class="ord" style="top:520px" data-g="4.0" data-fx="up"><div class="tt">MA COMMANDE</div>
    <div class="r"><i></i><div style="flex:1"><em style="width:70%"></em><em style="width:40%;margin-top:10px"></em></div></div>
    <div class="r"><i></i><div style="flex:1"><em style="width:60%"></em><em style="width:35%;margin-top:10px"></em></div></div>
    <div class="cp" data-g="4.2" data-fx="stamp" data-slow="4.2">✔ Code promo : -14 %</div></div>
   <div class="fix" style="top:1180px" data-g="4.2" data-fx="fade"><div class="b gold" style="font-size:66px">vérifie-la avant de payer</div></div></div>
  <div class="scene" data-s="5" data-in="up"><div class="rays" style="top:220px"></div>
   <div class="big14 gold" style="top:300px" data-g="5.0" data-fx="stamp">-14 %</div>
   <div class="sub2 rose" style="top:560px" data-g="5.1" data-fx="up">sur ta commande</div>
   <div class="cnd" style="top:700px" data-g="5.2" data-fx="fade">selon les conditions de l'appli</div>
   <div class="tag" style="top:880px" data-g="5.0" data-fx="fade">LES 3 IDÉES REÇUES</div>
   <div class="rec3" style="top:960px" data-g="5.1" data-fx="pop"><div>FAUX</div><div>FAUX</div><div>FAUX</div></div></div>
  <div class="scene" data-s="6" data-in="pop"><div class="floor"></div>''' + hd(250, [('h1', 'ENREGISTRE-LA', '6.1', 'font-size:84px'), ('it rose', 'pour ta prochaine commande', '6.1', 'font-size:64px')]) + '''
   <div class="endc" style="top:520px" data-g="6.0" data-fx="stamp"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="s">-14 % sur ta commande</div></div>
   <div class="bio" style="top:960px" data-g="6.2" data-fx="fade">LIENS DES ARTICLES TENDANCE EN BIO</div>
   <div class="cond" style="top:1060px">-14 % avec le code promo HACOO846<br>Offre soumise aux conditions de l'appli</div></div>
'''
