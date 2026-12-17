import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
# Hacoo, 17/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style T « Tuto illustré »,
# accent bleu nuit / orange brûlé. Fiche de réserve « Vidéo 3 » du brief du 16/12, sujet R (prévention) : « Zéro retour à faire : lis ça avant » :
# avant de commander -> 1. les avis avec photos -> 2. la description (matière, détails) -> 3. les conditions de retour dans l'appli
# (cases sans chiffre) -> au moment de valider, la case code promo HACOO846 -> ligne « ✔ Code promo : -14 % » (le seul ralenti) -> carte de fin.
# Sans « compte bloqué », sans témoignage, sans délai ni chiffre de conditions, rien sur la taille ou la coupe (série Sami).
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six », dit dès 0,2 s).
# Voix : Speko Manon (cartesia), speed 1.08, une synthèse par réplique, réplique 6 refaite une fois (fin « l'appli » mal reconnue) ;
# silences internes plafonnés à 0,16 s, atempo 1.12, -19 LUFS, recollées avec 0,2 s au début et 0,32 s entre elles (SPLITS).
NAME = 'hacoo95'
TITLE = 'Tuto zero retour bleu nuit'
CODE = '<u>HACOO846</u>'
LINES = [
 ("Code promo Hacou, huit cent quarante-six, sur l'appli Hacou : le meilleur retour, c'est celui que tu n'as pas à faire.", [("<i>Code promo</i>", "Code promo Akou,"), (CODE + ",", "huit cent quarante-six,"), ("sur l'appli :", "sur l'appli Akou :"), ("le meilleur <em>retour,</em>", None), ("c'est celui", None), ("que tu n'as <em>pas à faire.</em>", None)]),
 ("Avant de commander, regarde les avis avec photos.", [("<em>Avant</em> de commander,", None), ("regarde les avis", None), ("<i>avec photos.</i>", None)]),
 ("Lis la description : la matière, les détails.", [("Lis la <em>description :</em>", None), ("la matière,", None), ("<i>les détails.</i>", None)]),
 ("Et les conditions de retour, dans l'appli, avant d'acheter.", [("Et les <em>conditions</em>", None), ("de retour,", None), ("dans l'appli,", None), ("<i>avant d'acheter.</i>", None)]),
 ("Au moment de valider : code promo Hacou, huit cent quarante-six, dans la case code promo.", [("Au moment", None), ("de <em>valider :</em>", None), ("<i>code promo</i>", "code promo Akou,"), (CODE + ",", "huit cent quarante-six,"), ("dans la case <em>code&nbsp;promo.</em>", None)]),
 ("Tu as moins quatorze pour cent, selon les conditions de l'appli.", [("Tu as <em>-14&nbsp;%,</em>", "Tu as moins quatorze pour cent,"), ("selon les conditions", None), ("de l'appli.", None)]),
 ("Les liens des articles tendance sont en bio. Enregistre la vidéo avant ta prochaine commande.", [("Les liens tendance", "Les liens des articles tendance"), ("sont <i>en bio.</i>", None), ("<em>Enregistre</em> la vidéo", None), ("avant ta prochaine", None), ("commande.", None)]),
]
SPLITS = [(0.2, 6.074), (6.394, 8.96), (9.28, 11.997), (12.317, 15.335), (15.655, 20.495), (20.815, 23.608), (23.928, 28.468)]
MINLEN = 1.8
GAP = 0.28
TAIL = 2.2

AC = '#1b2a6b'
OR = '#e0662a'
CSS = '''
#bgtex{background:linear-gradient(rgba(27,42,107,.09) 2px,transparent 2px) 0 0/100% 64px,linear-gradient(90deg,rgba(27,42,107,.05) 2px,transparent 2px) 0 0/64px 100%,#f9f8f4 !important}
.ttl em{color:#e0662a}
.ttl mark{background:#ffd3b8}
#sub em{background:#ffc49e}
#sub i{color:#1b2a6b}
#sub u{display:inline-block;text-decoration:none;background:#fff;border:6px solid #111;border-radius:14px;padding:0 16px 4px;font-family:'Archivo Black','Arial Black',sans-serif;font-weight:400;letter-spacing:4px;box-shadow:6px 6px 0 #1b2a6b}
.cc{position:absolute;left:0;width:1080px;text-align:center;z-index:3}
.cc .bx{display:inline-block;background:#fff;border:7px solid #111;border-radius:28px;padding:10px 40px 16px;box-shadow:10px 12px 0 #1b2a6b;white-space:nowrap}
.cc .k{font:900 34px Inter;letter-spacing:3px}
.cc .c{font:400 96px/1.1 'Archivo Black','Arial Black',sans-serif;letter-spacing:8px}
.card{position:absolute;left:170px;width:740px;padding:28px 36px;background:#fff;border:6px solid #111;border-radius:34px;box-shadow:10px 12px 0 #1b2a6b}
.card .t{font:900 40px Inter;margin-bottom:16px;color:#1b2a6b}
.card .r{height:44px;border-radius:12px;background:#e6e8f0;margin-bottom:12px}
.card .img{height:200px;border:5px solid #111;border-radius:20px;background:#eef0f6;margin-bottom:18px;display:flex;align-items:center;justify-content:center}
.card .st{font:400 54px 'DejaVu Sans',sans-serif;color:#e0662a;letter-spacing:6px}
.card .ph{display:flex;gap:18px;margin-top:14px}
.card .ph b{width:150px;height:150px;border:5px solid #111;border-radius:18px;background:#ffe7d8;display:flex;align-items:center;justify-content:center}
.card .lb{display:flex;align-items:center;gap:22px;margin:16px 0;font:800 46px Inter}
.card .lb s{text-decoration:none;display:flex;width:62px;height:62px;border:6px solid #111;border-radius:14px;align-items:center;justify-content:center;font:900 44px Inter;color:#fff;background:#fff}
.card .lb s.on{background:#e0662a}
.card .lb .ln{flex:1;height:30px;border-radius:10px;background:#e6e8f0}
.pap{position:absolute;left:150px;width:780px;padding:30px 40px;background:#fff;border:6px solid #111;border-radius:34px;box-shadow:10px 12px 0 #1b2a6b}
.pap .t{font:900 40px Inter;margin-bottom:16px}
.pap .r{height:56px;border-radius:14px;background:#e6e8f0;margin-bottom:12px}
.pap .k{margin-top:16px;font:900 30px Inter;letter-spacing:3px;color:#1b2a6b}
.pap .fr{display:flex;gap:16px;margin-top:8px}
.pap .fr .field{flex:1;height:100px;font:400 56px 'Archivo Black','Arial Black',sans-serif;letter-spacing:4px}
.pap .ap{height:100px;padding:0 26px;border-radius:18px;background:#ffc49e;color:#111;font:900 32px Inter;display:flex;align-items:center;border:5px solid #111}
.pap .pay{margin-top:18px;height:84px;border-radius:42px;background:#111;color:#fff;font:900 36px Inter;display:flex;align-items:center;justify-content:center}
.okl{position:absolute;left:0;width:1080px;text-align:center}
.okl span{display:inline-block;padding:10px 40px;border:7px solid #111;border-radius:26px;background:#d9f7dd;color:#166534;font:900 70px Inter;white-space:nowrap;box-shadow:8px 10px 0 #111}
.nb{position:absolute;left:480px;top:66px;width:120px;height:120px;border-radius:50%;border:7px solid #111;background:#e0662a;color:#fff;font:900 76px/106px Inter;text-align:center;box-shadow:6px 8px 0 #1b2a6b;z-index:4}
.note.b{color:#1b2a6b}
.endw{top:330px !important;box-shadow:12px 14px 0 #1b2a6b !important}
.endw .c{font:400 120px/1.15 'Archivo Black','Arial Black',sans-serif !important;letter-spacing:6px;background:#ffc49e !important}
'''

GUYHAPPY = GUY.replace('M100 108 Q120 120 140 108', 'M94 102 Q120 134 146 102').replace('M120 190 L230 170', 'M120 190 L210 80')
LOUPE = '''<g class="ink"><circle cx="80" cy="80" r="62" style="fill:rgba(255,255,255,.6)"/><path d="M126 126 L200 200" style="stroke-width:18"/></g>'''
PIC = '<svg width="110" height="90" viewBox="0 0 110 90"><g class="ink"><path d="M6 84 L40 40 L64 66 L80 50 L104 84 Z" style="fill:#fff"/><circle cx="82" cy="20" r="12"/></g></svg>'
ITEM = '<svg width="200" height="170" viewBox="0 0 200 170"><g class="ink"><path d="M60 10 L20 40 L36 70 L56 60 L56 160 L144 160 L144 60 L164 70 L180 40 L140 10 Q100 40 60 10 Z" style="fill:#fff"/></g></svg>'
FINGER = '''<g class="ink"><path d="M40 260 L40 70 Q40 40 65 40 Q90 40 90 70 L90 150 Q90 130 112 130 Q134 130 134 152 L134 165 Q134 148 154 148 Q176 148 176 170 L176 240 Q176 300 120 310 L80 310 Q40 300 40 260 Z" style="fill:#fff"/></g>'''


def code(top, g=None, fx='pop', cls=''):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="cc {cls}" style="top:{top}px"{a}><div class="bx"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div></div></div>'


def an(el, g, fx):
    return el.replace('class="abs "', f'class="abs" data-g="{g}" data-fx="{fx}"', 1)


BODY = '''
  <div class="scene" data-s="0">''' + title("Zéro retour à faire :<br><mark>lis ça avant</mark>", 200, size=72) + code(440) + '''
   <div class="card" style="top:720px;left:400px;width:520px;padding:22px 30px" data-g="0.3" data-fx="up"><div class="img">''' + ITEM + '''</div><div class="r"></div><div class="r" style="width:60%"></div></div>
   ''' + an(svg(110, 760, 240, 470, GUY, 'ink', '0 0 240 470'), '0.0', 'up') + '''
   <div class="note" style="left:370px;top:1150px;transform:rotate(-3deg);font-size:50px" data-g="0.4" data-fx="pop">AVANT de commander ↑</div></div>
  <div class="scene" data-s="1" data-in="pop"><div class="nb">1</div>''' + title('Les avis<br><em>avec photos</em>', 200, size=84) + '''
   <div class="card" style="top:470px" data-g="1.0" data-fx="up"><div class="t">Avis</div><div class="st">★★★★★</div><div class="r" style="width:85%"></div><div class="r" style="width:55%"></div>
    <div class="ph"><b>''' + PIC + '''</b><b>''' + PIC + '''</b><b>''' + PIC + '''</b></div></div>
   ''' + an(svg(640, 760, 220, 220, LOUPE, 'ink', '0 0 220 220'), '1.2', 'pop') + '''
   <div class="note b" style="left:210px;top:1070px;transform:rotate(-3deg);font-size:58px" data-g="1.2" data-fx="pop">regarde les photos ✔</div></div>
  <div class="scene" data-s="2" data-in="right"><div class="nb">2</div>''' + title('La <em>description</em>', 220, size=84) + '''
   <div class="card" style="top:430px" data-g="2.0" data-fx="up"><div class="t">Description</div>
    <div class="lb">Matière <span class="ln"></span></div><div class="lb">Détails <span class="ln"></span></div><div class="r" style="width:80%"></div><div class="r" style="width:50%"></div></div>
   ''' + circle(180, 505, 270, 115, '2.1') + '''
   ''' + circle(180, 600, 270, 115, '2.2', 3) + '''
   <div class="note" style="left:300px;top:1000px;transform:rotate(-3deg);font-size:60px" data-g="2.1" data-fx="pop">lis tout ↑</div></div>
  <div class="scene" data-s="3" data-in="left"><div class="nb">3</div>''' + title('Les conditions<br>de <em>retour</em>', 200, size=80) + '''
   <div class="card" style="top:470px" data-g="3.0" data-fx="up"><div class="t">Conditions de retour</div>
    <div class="lb"><s class="on" data-g="3.1" data-fx="stamp">✔</s><span class="ln"></span></div>
    <div class="lb"><s class="on" data-g="3.2" data-fx="stamp">✔</s><span class="ln" style="flex:.7"></span></div>
    <div class="lb"><s class="on" data-g="3.3" data-fx="stamp">✔</s><span class="ln" style="flex:.85"></span></div></div>
   <div class="note b" style="left:150px;top:1010px;transform:rotate(-2deg);font-size:56px" data-g="3.2" data-fx="pop">dans l'appli, avant d'acheter</div></div>
  <div class="scene" data-s="4" data-in="pop">''' + title('<em>Avant</em> de valider', 210, size=82) + '''
   <div class="pap" style="top:350px" data-g="4.0" data-fx="up"><div class="t">Ma commande</div><div class="r"></div><div class="r" style="width:70%"></div>
    <div class="k">CODE PROMO</div><div class="fr"><div class="field"><span data-g="4.3" data-fx="type">HACOO846</span></div><div class="ap">Appliquer</div></div>
    <div class="pay">Valider</div></div>
   ''' + circle(160, 590, 500, 170, '4.4') + '''
   ''' + an(svg(790, 690, 216, 350, FINGER, '', '0 0 216 350'), '4.4', 'up') + '''
   <div class="note" style="left:130px;top:1030px;transform:rotate(-3deg);font-size:56px" data-g="4.2" data-fx="pop">la case code promo ↑</div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="okl" style="top:260px" data-g="5.0" data-fx="stamp" data-slow="5.0"><span>✔ Code promo : -14 %</span></div>
   ''' + an(svg(420, 500, 240, 470, GUYHAPPY, 'ink', '0 0 240 470'), '5.0', 'up') + '''
   <div class="note b" style="left:660px;top:520px;transform:rotate(4deg);font-size:60px" data-g="5.1" data-fx="pop">zéro retour !</div>
   <div class="note" style="left:120px;top:1080px;transform:rotate(-2deg);font-size:48px" data-g="5.1" data-fx="pop">selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="endw" data-g="6.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="6.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Offre soumise aux conditions de l'appli</div></div>
   <div class="note" style="left:170px;top:1040px;transform:rotate(-3deg);font-size:58px" data-g="6.2" data-fx="pop">enregistre la vidéo ↗</div>
  </div>
'''
