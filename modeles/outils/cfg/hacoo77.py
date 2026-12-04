import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from luxe import *
from hacoo_items import icon
# Hacoo, 04/12/2026, vidéo 4 (compte affiliation, tâche « 2 vidéos Hacoo en plus ») - style V3 nuit & or, accent vert émeraude.
# Format F8 « résultat d'abord » : « Ce panier a perdu 7,42 € en une seconde » : le ticket final (53,00 € barré -> 45,58 €) dès la 1re image,
# puis « on rembobine » : déco cocooning lampe 27 € + bouillotte 15 € + guirlande 11 € = 53,00 € -> une seule case : code promo
# -> hzklink tapé + Appliquer -> -14 % = -7,42 € -> 53,00 € barré -> 45,58 € (le seul ralenti) -> fin « Enregistre-la » + CODE PROMO hzklink.
# Prix d'exemple : 53,00 x 0,14 = 7,42 ; 53,00 x 0,86 = 45,58 ; vérif. 53,00 - 7,42 = 45,58. Sans sujet R.
# RÈGLE DU 26/11 : le nom de l'appli n'est JAMAIS écrit (ni à l'image ni dans les textes du modèle), seulement dit à l'oral.
# Voix : Speko Etienne (cartesia sonic-3.5), speed 1.08, une synthèse par réplique, silences internes plafonnés à 0,16 s, atempo 1.2,
# -19 LUFS, 0,2 s au début et 0,45 s entre les répliques. Aucune réplique refaite.
NAME = 'hacoo77'
TITLE = 'Resultat d abord emeraude'
ROOT = ':root{--bg:#050a08}'
LINES = [
 ("Ma déco cocooning sur l'appli Hacou : sept euros quarante-deux de moins, en une seconde.", [("Ma déco cocooning :", "Ma déco cocooning sur l'appli Hacou :"), ("7,42 € de moins,", "sept euros quarante-deux de moins,"), ("en une seconde.", None)]),
 ("On rembobine. Une lampe, une bouillotte et une guirlande : cinquante-trois euros.", [("On rembobine.", None), ("Une lampe, une bouillotte", None), ("et une guirlande :", None), ("53 €.", "cinquante-trois euros.")]),
 ("Avant de payer, il reste une seule case à remplir : le code promo.", [("Avant de payer,", None), ("il reste une seule case", None), ("à remplir :", None), ("le code promo.", None)]),
 ("Code promo Hacou : H, Z, K, link. Tu tapes, tu appliques.", [("Code promo", "Code promo Hacou :"), ("hzklink.", "H, Z, K, link."), ("Tu tapes,", None), ("tu appliques.", None)]),
 ("Moins quatorze pour cent : sept euros et quarante-deux centimes de moins.", [("-14 % :", "Moins quatorze pour cent :"), ("7,42 €", "sept euros et quarante-deux centimes"), ("de moins.", None)]),
 ("Tu paies quarante-cinq euros et cinquante-huit centimes, au lieu de cinquante-trois.", [("Tu paies", None), ("45,58 €,", "quarante-cinq euros et cinquante-huit centimes,"), ("au lieu de 53.", "au lieu de cinquante-trois.")]),
 ("Enregistre la vidéo : les liens des articles sont en bio.", [("Enregistre la vidéo :", None), ("les liens des articles", None), ("sont en bio.", None)]),
]
SPLITS = [(0.2, 3.898), (4.348, 7.796), (8.246, 11.17), (11.62, 15.638), (16.088, 18.555), (19.005, 22.143), (22.593, 25.113)]
MINLEN = 1.6
GAP = 0.3
TAIL = 1.9

CSS = '''
#hud .r{display:none}
.em{color:#4fd1a1;text-shadow:0 0 18px rgba(80,210,160,.5)}
.cu{color:#4fd1a1}
.chipc{position:absolute;left:170px;width:740px;height:88px;border-radius:44px;background:rgba(10,26,20,.9);border:4px solid #2fb383;display:flex;align-items:center;justify-content:center;white-space:nowrap;font:900 34px Inter;letter-spacing:3px;color:#dcf5ea;z-index:6}
.chipc i{font-style:normal;font-family:'DejaVu Sans Mono',monospace;color:#f3c766;letter-spacing:0;margin-left:14px}
.strip3{position:absolute;left:150px;width:780px;display:flex;justify-content:space-between;align-items:flex-end}
.strip3 div{width:230px;text-align:center}.strip3 svg{background:#0f1f19;border-radius:30px;border:3px solid rgba(47,179,131,.35)}
.strip3 b{display:block;margin-top:8px;font:900 44px 'DejaVu Serif',serif;color:#f1ece2;white-space:nowrap}
.strip3 span{display:block;font:700 28px Inter;color:#a9cbbd}
.ask{position:absolute;left:0;width:1080px;text-align:center;font:900 96px 'DejaVu Serif',serif;color:#f3c766;white-space:nowrap}
.ex{position:absolute;left:0;width:1080px;text-align:center;font:800 26px Inter;letter-spacing:4px;color:#8fb3a4}
.rcp{position:absolute;left:190px;width:700px;border-radius:30px;background:#f6efe6;color:#0c1a14;padding:30px 44px;box-shadow:0 30px 90px rgba(0,0,0,.7)}
.rcp .tt{font:900 32px Inter;letter-spacing:5px;color:#1f7a5a;text-align:center;margin-bottom:10px}
.rcp .r{display:flex;justify-content:space-between;font:700 38px Inter;padding:8px 0;border-bottom:3px dashed rgba(0,0,0,.15);white-space:nowrap}
.rcp .r b{font:900 40px 'DejaVu Serif',serif}
.rcp .s{display:flex;justify-content:space-between;font:900 44px Inter;padding-top:14px;white-space:nowrap}
.rcp .s b{font:900 52px 'DejaVu Serif',serif;color:#1f7a5a}
.eq{position:absolute;left:0;width:1080px;text-align:center;font:900 140px 'DejaVu Serif',serif;line-height:1;white-space:nowrap}
.eq small{font-size:96px}
.box2{position:absolute;width:330px;height:200px;border-radius:30px;border:4px solid #2fb383;background:rgba(10,26,20,.85);display:flex;flex-direction:column;align-items:center;justify-content:center}
.box2 b{font:900 96px 'DejaVu Serif',serif;color:#f3c766;line-height:1}
.box2 span{font:800 30px Inter;color:#dcf5ea;letter-spacing:2px;margin-top:8px}
.num{position:absolute;left:0;width:1080px;text-align:center;font:900 170px 'DejaVu Serif',serif;line-height:1;white-space:nowrap;color:#6b7c75}
.comma{display:inline-block;color:#4fd1a1}
.arr{position:absolute;left:0;width:1080px;text-align:center;font:900 80px Inter;color:#2fb383}
.mul{position:absolute;left:190px;width:700px;display:flex;justify-content:center;gap:22px}
.mul div{width:150px;height:150px;border-radius:50%;border:4px solid #2fb383;background:radial-gradient(circle,#12291f,#06100c);display:flex;align-items:center;justify-content:center;font:900 44px 'DejaVu Serif',serif;color:#f3c766;white-space:nowrap}
.add{position:absolute;left:300px;width:480px;font:900 104px 'DejaVu Serif',serif;text-align:right;line-height:1.15;white-space:nowrap}
.add .op{float:left;color:#2fb383}
.add hr{border:0;height:8px;background:#2fb383;margin:8px 0 14px;transform-origin:100% 50%}
.old{position:absolute;left:0;width:1080px;text-align:center;font:900 84px 'DejaVu Serif',serif;color:#7d8f88;text-decoration:line-through;text-decoration-color:#ff6a5a;text-decoration-thickness:8px}
.tot{position:absolute;left:0;width:1080px;text-align:center}
.tot .v{font:900 150px 'DejaVu Serif',serif;line-height:1;white-space:nowrap}
.card3{position:absolute;left:170px;width:740px;border-radius:36px;background:#f6efe6;color:#0c1a14;text-align:center;padding:30px 30px 34px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.card3 .lab{font:900 34px Inter;letter-spacing:5px;color:#1f7a5a}
.card3 .code{font:900 112px 'DejaVu Sans Mono',monospace;line-height:1.1;margin-top:6px}
.card3 .sm{font:800 34px Inter;margin-top:4px}
.bm{position:absolute;left:470px;width:140px;height:170px}
'''
CSS += """
.fldc{position:absolute;left:150px;width:780px;display:flex;gap:18px;align-items:center}
.fldc .f{flex:1;height:130px;border-radius:30px;border:5px solid #2fb383;background:rgba(10,26,20,.9);display:flex;align-items:center;padding:0 34px;font:900 70px 'DejaVu Sans Mono',monospace;color:#f3c766;white-space:pre}
.fldc .b{height:130px;padding:0 30px;border-radius:30px;background:#2fb383;color:#04120c;font:900 38px Inter;display:flex;align-items:center;white-space:nowrap}
.flab{position:absolute;left:150px;width:780px;font:900 34px Inter;letter-spacing:6px;color:#4fd1a1}
.rcp .r.cp{color:#1f7a5a}
.rcp .r.em2{border:5px solid #1f7a5a;border-radius:16px;padding:8px 14px;color:#7d8f88}
.big14{position:absolute;left:0;width:1080px;text-align:center;font:900 190px 'DejaVu Serif',serif;line-height:1;white-space:nowrap}
"""

ITEMS = [('Lampe', 'Lampe', '27 €'), ('Bouillotte', 'Bouillotte', '15 €'), ('Guirlande', 'Guirlande', '11 €')]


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


def receipt(top, code=None, g=None):
    a = f' data-g="{g}" data-fx="pop"' if g else ''
    c = ('<div class="r cp"><span>Code promo (-14 %)</span><b>-7,42 €</b></div><div class="s"><span>Total</span><b>45,58 €</b></div>' if code
         else '<div class="r em2"><span>Code promo : ______</span><b>?</b></div><div class="s"><span>Total</span><b>53,00 €</b></div>')
    return (f'<div class="rcp" style="top:{top}px"{a}><div class="tt">MON PANIER</div>'
            '<div class="r"><span>Lampe</span><b>27,00 €</b></div><div class="r"><span>Bouillotte</span><b>15,00 €</b></div><div class="r"><span>Guirlande</span><b>11,00 €</b></div>'
            + c + '</div>')


CHIP = '<div class="chipc" style="top:1300px">CODE PROMO :<i>hzklink</i>&nbsp;· -14 %</div>'

BODY = hud('FRANCE · DÉCO COCOONING', 'CODE PROMO') + CHIP + '''
  <div class="scene" data-s="0"><div class="floor"></div><div class="rays" style="top:640px"></div>''' + hd(300, [('h1', 'CE PANIER A PERDU', None, 'font-size:74px'), ('it em', '7,42 € en une seconde', None, 'font-size:70px')]) + '''
   <div class="old" style="top:640px">53,00 €</div>
   <div class="tot" style="top:760px"><div class="v gold">45,58 €</div></div>
   <div class="ex" style="top:940px;font-size:30px;color:#dcf5ea">AVEC LE CODE PROMO hzklink · PRIX D'EXEMPLE</div>
   <div class="spark" style="left:170px;top:770px">✦</div><div class="spark" style="left:870px;top:830px">✦</div></div>
  <div class="scene" data-s="1" data-in="left">''' + hd(300, [('h1', 'ON REMBOBINE', '1.0', 'font-size:76px'), ('it em', 'déco cocooning', '1.1', 'font-size:66px')]) + strip(560, '1.1') + '''
   <div class="ask" style="top:960px" data-g="1.3" data-fx="stamp">= 53,00 €</div>
   <div class="ex" style="top:1090px">PRIX D'EXEMPLE</div></div>
  <div class="scene" data-s="2" data-in="up">''' + hd(300, [('h1', 'UNE SEULE CASE', '2.1', 'font-size:76px'), ('it em', 'avant de payer', '2.0', 'font-size:66px')]) + receipt(540, g='2.0') + '''</div>
  <div class="scene" data-s="3" data-in="right"><div class="floor"></div>''' + hd(300, [('h1', 'CODE PROMO', '3.0', 'font-size:80px'), ('it em', 'tu tapes, tu appliques', '3.2', 'font-size:62px')]) + '''
   <div class="flab" style="top:600px" data-g="3.0" data-fx="fade">CODE PROMO</div>
   <div class="fldc" style="top:650px" data-g="3.0" data-fx="pop"><div class="f"><span data-g="3.1" data-fx="type">hzklink</span></div><div class="b" data-g="3.3" data-fx="stamp">APPLIQUER</div></div>
   <div class="ex" style="top:840px;font-size:32px;color:#4fd1a1" data-g="3.3" data-fx="fade">✓ CODE APPLIQUÉ</div></div>
  <div class="scene" data-s="4" data-in="pop"><div class="rays" style="top:420px"></div>
   <div class="big14 gold" style="top:420px" data-g="4.0" data-fx="stamp">-14 %</div>
   <div class="eq" style="top:700px;color:#4fd1a1" data-g="4.1" data-fx="pop">= -7,42 €</div>
   <div class="ex" style="top:880px" data-g="4.1" data-fx="fade">53,00 × 0,14 = 7,42 · PRIX D'EXEMPLE</div></div>
  <div class="scene" data-s="5" data-in="up">''' + receipt(300, code=True) + '''<div class="rays" style="top:860px"></div>
   <div class="old" style="top:880px" data-g="5.0" data-fx="pop">53,00 €</div>
   <div class="tot" style="top:990px" data-g="5.1" data-fx="stamp" data-slow="5.1"><div class="v gold">45,58 €</div></div>
   <div class="spark" style="left:170px;top:1000px" data-g="5.1" data-fx="pop">✦</div><div class="spark" style="left:870px;top:1060px" data-g="5.1" data-fx="pop">✦</div></div>
  <div class="scene" data-s="6" data-in="pop"><div class="floor"></div>''' + hd(300, [('h1', 'ENREGISTRE-LA', '6.0', 'font-size:76px'), ('it em', 'liens des articles en bio', '6.1', 'font-size:58px')]) + '''
   <div class="card3" style="top:540px" data-g="6.0" data-fx="stamp"><div class="lab">CODE PROMO</div><div class="code">hzklink</div><div class="sm">-14 % avec le code hzklink</div></div>
   <div class="ex" style="top:900px;font-size:30px;color:#dcf5ea" data-g="6.1" data-fx="fade">LIENS DES ARTICLES TENDANCE EN BIO</div>
   <div class="cond" style="top:980px">Prix d'exemple · -14 % avec le code promo hzklink<br>Offre soumise aux conditions en vigueur</div></div>
'''
