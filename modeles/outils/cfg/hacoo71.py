import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from luxe import *
from hacoo_items import icon
# Vidéo Hacoo du 29/11/2026 (tâche de 12:47, seule vidéo Hacoo de cette tâche) - style V3 nuit & or, accent cuivre / rose doré.
# Format F2 démystification « Calcule ta réduction de tête en 5 secondes » (brief veille/briefs/2026-11-29.md, vidéo 1) :
# panier doudoune 48 € + bonnet 12 € + gants 15 € = 75,00 € -> 14 = 10 + 4 -> 10 % : la virgule glisse (7,50) -> 4 % = 4 x 0,75 = 3,00
# -> addition posée 7,50 + 3,00 = 10,50 € ; 75,00 € barré -> 64,50 € (seul ralenti) -> fin « Enregistre-la » + CODE PROMO hzklink.
# Prix d'exemple : 75,00 x 0,14 = 10,50 ; 75,00 x 0,86 = 64,50. Sans sujet R.
# RÈGLE DU 26/11 : le nom de l'appli n'est JAMAIS écrit (ni à l'image ni dans les sous-titres), seulement dit à l'oral.
# Voix : Speko Etienne (cartesia sonic-3.5), speed 1.08, une synthèse par réplique, silences internes plafonnés à 0,12 s,
# atempo 1.2, -19 dB moyen, 0,2 s au début et 0,3 s entre les répliques. Aucune réplique refaite.
NAME = 'hacoo71'
TITLE = 'Calcul de tete reduction cuivre'
ROOT = ':root{--bg:#0a0605}'
LINES = [
 ("Sur l'appli Hacou, calcule ta réduction de tête en cinq secondes.", [("Sur l'appli,", None), ("calcule ta réduction", None), ("de tête en 5 secondes.", None)]),
 ("Ton panier fait soixante-quinze euros. Moins quatorze pour cent, c'est combien ?", [("Ton panier : 75 €.", None), ("-14 %,", None), ("c'est combien ?", None)]),
 ("L'astuce : quatorze, c'est dix plus quatre.", [("L'astuce :", None), ("14 = <em>10&nbsp;+&nbsp;4.</em>", "14 = 10 + 4.")]),
 ("Dix pour cent : tu décales la virgule. Sept euros cinquante.", [("10 % :", None), ("tu décales <em>la&nbsp;virgule.</em>", "tu décales la virgule."), ("7,50 €.", None)]),
 ("Quatre pour cent : quatre fois soixante-quinze centimes. Trois euros.", [("4 % :", None), ("4 × 0,75 €.", None), ("3 €.", None)]),
 ("Total : dix euros cinquante de moins. Tu paies soixante-quatre euros et cinquante centimes.", [("Total :", None), ("<em>10,50&nbsp;€</em> de moins.", "10,50 € de moins."), ("Tu paies 64,50 €.", None)]),
 ("Code promo Hacou : H, Z, K, link. Enregistre la vidéo pour ta prochaine commande.", [("Code promo <i>hzklink</i>.", "Code promo hzklink."), ("Enregistre la vidéo", None), ("pour ta prochaine commande.", None)]),
]
SPLITS = [(0.2, 2.973), (3.273, 6.075), (6.375, 8.503), (8.803, 11.199), (11.499, 14.284), (14.584, 18.334), (18.634, 23.282)]
MINLEN = 1.6
GAP = 0.3
TAIL = 1.9

CSS = '''
#hud .r{display:none}
.em{color:#f2a27c;text-shadow:0 0 18px rgba(240,150,110,.5)}
.cu{color:#f2a27c}
.chipc{position:absolute;left:170px;width:740px;height:88px;border-radius:44px;background:rgba(30,16,12,.9);border:4px solid #e8956b;display:flex;align-items:center;justify-content:center;white-space:nowrap;font:900 34px Inter;letter-spacing:3px;color:#fbe3d6;z-index:6}
.chipc i{font-style:normal;font-family:'DejaVu Sans Mono',monospace;color:#f3c766;letter-spacing:0;margin-left:14px}
.strip3{position:absolute;left:150px;width:780px;display:flex;justify-content:space-between;align-items:flex-end}
.strip3 div{width:230px;text-align:center}.strip3 svg{background:#21140f;border-radius:30px;border:3px solid rgba(232,149,107,.35)}
.strip3 b{display:block;margin-top:8px;font:900 44px 'DejaVu Serif',serif;color:#f1ece2;white-space:nowrap}
.strip3 span{display:block;font:700 28px Inter;color:#cdb8ad}
.ask{position:absolute;left:0;width:1080px;text-align:center;font:900 96px 'DejaVu Serif',serif;color:#f3c766;white-space:nowrap}
.ex{position:absolute;left:0;width:1080px;text-align:center;font:800 26px Inter;letter-spacing:4px;color:#b59a8c}
.rcp{position:absolute;left:190px;width:700px;border-radius:30px;background:#f6efe6;color:#1d120d;padding:30px 44px;box-shadow:0 30px 90px rgba(0,0,0,.7)}
.rcp .tt{font:900 32px Inter;letter-spacing:5px;color:#b0603e;text-align:center;margin-bottom:10px}
.rcp .r{display:flex;justify-content:space-between;font:700 38px Inter;padding:8px 0;border-bottom:3px dashed rgba(0,0,0,.15);white-space:nowrap}
.rcp .r b{font:900 40px 'DejaVu Serif',serif}
.rcp .s{display:flex;justify-content:space-between;font:900 44px Inter;padding-top:14px;white-space:nowrap}
.rcp .s b{font:900 52px 'DejaVu Serif',serif;color:#b0603e}
.eq{position:absolute;left:0;width:1080px;text-align:center;font:900 140px 'DejaVu Serif',serif;line-height:1;white-space:nowrap}
.eq small{font-size:96px}
.box2{position:absolute;width:330px;height:200px;border-radius:30px;border:4px solid #e8956b;background:rgba(30,16,12,.85);display:flex;flex-direction:column;align-items:center;justify-content:center}
.box2 b{font:900 96px 'DejaVu Serif',serif;color:#f3c766;line-height:1}
.box2 span{font:800 30px Inter;color:#fbe3d6;letter-spacing:2px;margin-top:8px}
.num{position:absolute;left:0;width:1080px;text-align:center;font:900 170px 'DejaVu Serif',serif;line-height:1;white-space:nowrap;color:#7d6d66}
.comma{display:inline-block;color:#f2a27c}
.arr{position:absolute;left:0;width:1080px;text-align:center;font:900 80px Inter;color:#e8956b}
.mul{position:absolute;left:190px;width:700px;display:flex;justify-content:center;gap:22px}
.mul div{width:150px;height:150px;border-radius:50%;border:4px solid #e8956b;background:radial-gradient(circle,#2c1a12,#0d0806);display:flex;align-items:center;justify-content:center;font:900 44px 'DejaVu Serif',serif;color:#f3c766;white-space:nowrap}
.add{position:absolute;left:300px;width:480px;font:900 104px 'DejaVu Serif',serif;text-align:right;line-height:1.15;white-space:nowrap}
.add .op{float:left;color:#e8956b}
.add hr{border:0;height:8px;background:#e8956b;margin:8px 0 14px;transform-origin:100% 50%}
.old{position:absolute;left:0;width:1080px;text-align:center;font:900 84px 'DejaVu Serif',serif;color:#8b7a72;text-decoration:line-through;text-decoration-color:#ff6a5a;text-decoration-thickness:8px}
.tot{position:absolute;left:0;width:1080px;text-align:center}
.tot .v{font:900 150px 'DejaVu Serif',serif;line-height:1;white-space:nowrap}
.card3{position:absolute;left:170px;width:740px;border-radius:36px;background:#f6efe6;color:#1d120d;text-align:center;padding:30px 30px 34px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.card3 .lab{font:900 34px Inter;letter-spacing:5px;color:#b0603e}
.card3 .code{font:900 112px 'DejaVu Sans Mono',monospace;line-height:1.1;margin-top:6px}
.card3 .sm{font:800 34px Inter;margin-top:4px}
.bm{position:absolute;left:470px;width:140px;height:170px}
'''

ITEMS = [('Doudoune', 'Doudoune', '48 €'), ('Bonnet', 'Bonnet', '12 €'), ('Gants', 'Gants', '15 €')]


def strip(top, g=None, size=150):
    a = f' data-g="{g}" data-fx="up"' if g else ''
    return f'<div class="strip3" style="top:{top}px"{a}>' + ''.join(f'<div>{icon(n, size)}<span>{lab}</span><b>{p}</b></div>' for n, lab, p in ITEMS) + '</div>'


def hd(top, items):
    out = []
    for cls, txt, g, st in items:
        a = f' data-g="{g}" data-fx="tw"' if g else ''
        s = f' style="{st}"' if st else ''
        out.append(f'<div class="{cls}"{s}{a}>{txt}</div>')
    return f'<div class="hd" style="top:{top}px;left:90px;width:840px">' + ''.join(out) + '</div>'


CHIP = '<div class="chipc" style="top:1300px">CODE PROMO :<i>hzklink</i>&nbsp;· -14 %</div>'

BODY = hud('FRANCE · CALCUL MENTAL', 'CODE PROMO') + CHIP + '''
  <div class="scene" data-s="0"><div class="floor"></div>''' + hd(330, [('h1', 'CALCULE TA RÉDUCTION', None, 'font-size:70px'), ('it em', 'de tête en 5 secondes', None, 'font-size:68px')]) + strip(610) + '''
   <div class="ask" style="top:1000px">-14 % = ?</div></div>
  <div class="scene" data-s="1" data-in="up">''' + hd(330, [('h1', 'TON PANIER', '1.0', 'font-size:72px'), ('it em', '-14 %, ça fait combien ?', '1.1', 'font-size:62px')]) + '''
   <div class="rcp" style="top:560px" data-g="1.0" data-fx="pop"><div class="tt">MON PANIER</div>
    <div class="r"><span>Doudoune</span><b>48,00 €</b></div><div class="r"><span>Bonnet</span><b>12,00 €</b></div><div class="r"><span>Gants</span><b>15,00 €</b></div>
    <div class="s"><span>Total</span><b>75,00 €</b></div></div>
   <div class="ask" style="top:1060px" data-g="1.1" data-fx="stamp">-14 % = ?</div>
   <div class="ex" style="top:1200px">PRIX D'EXEMPLE</div></div>
  <div class="scene" data-s="2" data-in="pop"><div class="rays" style="top:560px"></div>''' + hd(330, [('h1', "L'ASTUCE", '2.0', 'font-size:76px')]) + '''
   <div class="eq gold" style="top:520px" data-g="2.1" data-fx="stamp">14 <small class="cu">=</small> 10 <small class="cu">+</small> 4</div>
   <div class="box2" style="left:170px;top:820px" data-g="2.1" data-fx="left"><b>10 %</b><span>LA VIRGULE</span></div>
   <div class="box2" style="left:580px;top:820px" data-g="2.1" data-fx="right"><b>4 %</b><span>4 × 1 %</span></div></div>
  <div class="scene" data-s="3" data-in="right">''' + hd(330, [('h1', '10 % :', '3.0', 'font-size:80px'), ('it em', 'décale la virgule', '3.1', 'font-size:66px')]) + '''
   <div class="num" style="top:560px" data-g="3.0" data-fx="pop">75<span class="comma">,</span>00 €</div>
   <div class="arr" style="top:760px" data-g="3.1" data-fx="up">↓ ← 1 cran</div>
   <div class="num gold" style="top:880px;color:#f3c766" data-g="3.2" data-fx="stamp">7<span class="comma">,</span>50 €</div></div>
  <div class="scene" data-s="4" data-in="left">''' + hd(330, [('h1', '4 % :', '4.0', 'font-size:80px'), ('it em', '4 fois 1 %', '4.1', 'font-size:66px')]) + '''
   <div class="ex" style="top:540px;font-size:34px;color:#fbe3d6" data-g="4.0" data-fx="fade">1 % DE 75,00 € = 0,75 €</div>
   <div class="mul" style="top:620px"><div data-g="4.1" data-fx="pop">0,75</div><div data-g="4.1" data-fx="pop">0,75</div><div data-g="4.1" data-fx="pop">0,75</div><div data-g="4.1" data-fx="pop">0,75</div></div>
   <div class="num gold" style="top:850px;color:#f3c766" data-g="4.2" data-fx="stamp">= 3,00 €</div></div>
  <div class="scene" data-s="5" data-in="up"><div class="rays" style="top:780px"></div>
   <div class="add" style="top:300px" data-g="5.0" data-fx="pop"><span class="op">+</span>7,50 €<br>3,00 €<hr><span class="gold">10,50 €</span></div>
   <div class="old" style="top:740px" data-g="5.1" data-fx="pop">75,00 €</div>
   <div class="tot" style="top:860px" data-g="5.2" data-fx="stamp" data-slow="5.2"><div class="v gold">64,50 €</div></div>
   <div class="ex" style="top:1050px" data-g="5.2" data-fx="fade">AVEC LE CODE PROMO hzklink · PRIX D'EXEMPLE</div>
   <div class="spark" style="left:190px;top:870px" data-g="5.2" data-fx="pop">✦</div><div class="spark" style="left:850px;top:930px" data-g="5.2" data-fx="pop">✦</div></div>
  <div class="scene" data-s="6" data-in="pop"><div class="floor"></div>''' + hd(330, [('h1', 'ENREGISTRE-LA', '6.1', 'font-size:76px'), ('it em', 'pour ta prochaine commande', '6.2', 'font-size:58px')]) + '''
   <div class="card3" style="top:560px" data-g="6.0" data-fx="stamp"><div class="lab">CODE PROMO</div><div class="code">hzklink</div><div class="sm">-14 % avec le code hzklink</div></div>
   <div class="ex" style="top:920px;font-size:30px;color:#fbe3d6" data-g="6.1" data-fx="fade">LIENS DES ARTICLES TENDANCE EN BIO</div>
   <div class="cond" style="top:1000px">Prix d'exemple · -14 % avec le code promo hzklink<br>Offre soumise aux conditions en vigueur</div></div>
'''
