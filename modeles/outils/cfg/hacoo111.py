import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
# Hacoo, 28/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style T « Tuto illustré »,
# accent bleu roi / doré sur fond blanc. Fiche « Vidéo 2 » du brief du 28/12 : « Ma résolution 2027 qui ne coûte rien » :
# une checklist dessinée de 3 cases : 1. le code AVANT Payer -> 2. Appliquer + la ligne « ✔ Code promo : -14 % » (le seul ralenti),
# pas de ligne = on ne paie pas encore -> 3. le code sous la main (post-it HACOO846, deux lettres O) -> -14 % selon les conditions -> fin.
# Sans sujet R. Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« code promo Hacou huit cent quarante-six … l'appli Hacou », dit dès 0,2 s).
# Voix : Speko Louis (smallest), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences internes plafonnés à 0,16 s, atempo 1.1, -19 LUFS, recollées avec 0,2 s au début et 0,3 s entre elles (SPLITS).
NAME = 'hacoo111'
TITLE = 'Tuto resolution 2027 bleu roi dore'
CODE = '<u>HACOO846</u>'
LINES = [
 ("Code promo Hacou, huit cent quarante-six : ma résolution deux mille vingt-sept sur l'appli Hacou.", [("<i>Code promo</i>", "Code promo Akou,"), (CODE + " :", "huit cent quarante-six :"), ("ma <em>résolution</em>", None), ("2027", "deux mille vingt-sept"), ("sur l'appli.", "sur l'appli Akou.")]),
 ("Un : ne plus jamais payer sans. Le code, je le mets avant de toucher Payer. Pas après.", [("Un : ne plus jamais", None), ("<em>payer sans.</em>", None), ("Le code, je le mets", None), ("<i>avant</i> de toucher Payer.", None), ("Pas après.", None)]),
 ("Deux : j'appuie sur appliquer, et je vérifie la ligne moins quatorze pour cent.", [("Deux : j'appuie", None), ("sur <i>appliquer,</i>", None), ("et je vérifie", None), ("la ligne <em>-14&nbsp;%</em>", "la ligne moins quatorze pour cent")]),
 ("Pas de ligne ? Je ne paie pas encore.", [("Pas de ligne ?", None), ("<em>Je ne paie pas</em>", None), ("encore.", None)]),
 ("Trois : le code toujours sous la main. Deux lettres O, puis huit, quatre, six. Code promo Hacou, huit cent quarante-six.", [("Trois : le code", None), ("<i>sous la main.</i>", "toujours sous la main."), ("<em>Deux lettres O,</em>", None), ("puis 8-4-6.", "puis huit, quatre, six."), ("Code promo", "Code promo Akou,"), (CODE + ".", "huit cent quarante-six.")]),
 ("Moins quatorze pour cent sur la commande, selon les conditions de l'appli. Les liens des articles tendance sont en bio.", [("<em>-14&nbsp;%</em>", "Moins quatorze pour cent"), ("sur la commande,", None), ("selon les conditions", None), ("de l'appli.", None), ("Les liens tendance", "Les liens des articles tendance"), ("sont <i>en bio.</i>", None)]),
 ("Enregistre-la : c'est la seule résolution facile à tenir.", [("<em>Enregistre-la :</em>", None), ("la seule résolution", "c'est la seule résolution"), ("<i>facile à tenir.</i>", None)]),
]
SPLITS = [(0.2, 4.063), (4.363, 7.907), (8.207, 11.31), (11.61, 12.91), (13.21, 19.335), (19.635, 24.242), (24.542, 26.994)]
MINLEN = 1.8
GAP = 0.28
TAIL = 2.4

AC = '#1f3fbf'
OR = '#d4a017'
CSS = '''
#bgtex{background:linear-gradient(rgba(31,63,191,.09) 2px,transparent 2px) 0 0/100% 64px,linear-gradient(90deg,rgba(31,63,191,.05) 2px,transparent 2px) 0 0/64px 100%,#fbfbf8 !important}
.ttl{color:#111}
.ttl em{color:#1f3fbf}
.ttl b{color:#d4a017;font-family:'Comic Relief','Comic Sans MS',cursive;font-size:1.25em;-webkit-text-stroke:3px #111;display:inline-block;transform:rotate(-5deg)}
.ttl mark{background:#ffe7a3}
#sub em{background:#ffe08a}
#sub i{color:#1f3fbf}
#sub u{display:inline-block;text-decoration:none;background:#fff;border:6px solid #111;border-radius:14px;padding:0 16px 4px;font-family:'Archivo Black','Arial Black',sans-serif;font-weight:400;letter-spacing:4px;box-shadow:6px 6px 0 #1f3fbf}
.note{color:#1f3fbf}
.note.g{color:#b8860b}
.cc{position:absolute;left:0;width:1080px;text-align:center;z-index:3}
.cc .bx{display:inline-block;background:#fff;border:7px solid #111;border-radius:28px;padding:10px 40px 16px;box-shadow:10px 12px 0 #d4a017;white-space:nowrap}
.cc .k{font:900 34px Inter;letter-spacing:3px}
.cc .c{font:400 96px/1.1 'Archivo Black','Arial Black',sans-serif;letter-spacing:8px}
.pap{position:absolute;left:150px;width:780px;padding:30px 40px;background:#fff;border:6px solid #111;border-radius:34px;box-shadow:10px 12px 0 #1f3fbf}
.pap .t{font:900 40px Inter;margin-bottom:16px}
.pap .r{height:46px;border-radius:14px;background:#e4e8f6;margin-bottom:12px}
.pap .k{margin-top:16px;font:900 30px Inter;letter-spacing:3px;color:#1f3fbf}
.pap .fr{display:flex;gap:16px;margin-top:8px}
.pap .fr .field{flex:1;height:100px;font:400 54px 'Archivo Black','Arial Black',sans-serif;letter-spacing:4px}
.pap .ap{height:100px;padding:0 26px;border-radius:18px;background:#dfe5fb;color:#111;font:900 32px Inter;display:flex;align-items:center;border:5px solid #111}
.pap .ap.dn{background:#1f3fbf;color:#fff;transform:translateY(6px);box-shadow:inset 0 6px 0 rgba(0,0,0,.25)}
.pap .pay{margin-top:18px;height:84px;border-radius:42px;background:#111;color:#fff;font:900 36px Inter;display:flex;align-items:center;justify-content:center}
.pap .ln2{margin-top:16px;height:84px;border-radius:18px;border:5px dashed #a9b4d8;display:flex;align-items:center;padding-left:24px;font:900 40px Inter;color:#b33}
.ck{position:absolute;left:170px;width:740px;background:#fff;border:6px solid #111;border-radius:30px;padding:26px 36px 20px;box-shadow:10px 12px 0 #d4a017}
.ck .h{font:700 52px 'Comic Relief','Comic Sans MS',cursive;color:#1f3fbf;margin-bottom:10px}
.ck .h b{color:#d4a017;-webkit-text-stroke:2px #111}
.ck .it{display:flex;align-items:center;gap:22px;margin:12px 0;font:800 40px Inter;white-space:nowrap}
.ck s{text-decoration:none;display:flex;flex:none;width:68px;height:68px;border:6px solid #111;border-radius:12px;align-items:center;justify-content:center;font:900 50px Inter;color:#fff;background:#fff}
.ck s.on{background:#1f3fbf}
.ck.sm{left:500px;width:440px;padding:16px 22px 10px;box-shadow:7px 8px 0 #d4a017}
.ck.sm .it{font-size:30px;gap:14px;margin:8px 0}
.ck.sm s{width:50px;height:50px;font-size:36px;border-width:5px}
.okl{position:absolute;left:0;width:1080px;text-align:center}
.okl span{display:inline-block;padding:10px 40px;border:7px solid #111;border-radius:26px;background:#dff5e1;color:#166534;font:900 70px Inter;white-space:nowrap;box-shadow:8px 10px 0 #111}
.nb{position:absolute;left:480px;top:66px;width:120px;height:120px;border-radius:50%;border:7px solid #111;background:#1f3fbf;color:#fff;font:900 76px/106px Inter;text-align:center;box-shadow:6px 8px 0 #d4a017;z-index:4}
.pit{position:absolute;left:150px;width:780px;padding:40px 30px 46px;background:#ffe27a;border:6px solid #111;transform:rotate(-3deg);box-shadow:10px 12px 0 rgba(0,0,0,.25);text-align:center}
.pit .k{font:900 40px Inter;letter-spacing:3px}
.pit .c{font:400 100px/1.1 'Archivo Black','Arial Black',sans-serif;letter-spacing:6px}
.pit:before{content:'';position:absolute;left:280px;top:-30px;width:160px;height:56px;background:rgba(200,215,255,.8);border:3px solid rgba(0,0,0,.2);transform:rotate(4deg)}
.cf{position:absolute;width:22px;height:22px;border:4px solid #111}
.endw{top:600px !important;box-shadow:12px 14px 0 #1f3fbf !important}
.endw .c{font:400 120px/1.15 'Archivo Black','Arial Black',sans-serif !important;letter-spacing:6px;background:#ffe08a !important}
'''

GUYHAPPY = GUY.replace('M100 108 Q120 120 140 108', 'M94 102 Q120 134 146 102').replace('M120 190 L230 170', 'M120 190 L210 80')
GUYHMM = GUY.replace('M100 108 Q120 120 140 108', 'M104 112 L136 106').replace('M120 190 L230 170', 'M120 190 L190 150 L150 112')
CROSS = '<path class="dr" pathLength="1" d="M10 10 L250 110" data-g="3.1" data-fx="draw"/><path class="dr" pathLength="1" d="M250 10 L10 110" data-g="3.1" data-fx="draw"/>'
ARR = 'M60 10 C 20 120, 40 200, 150 260 M150 260 L100 255 M150 260 L130 215'
ITEMS = ['Le code AVANT Payer', 'Je vérifie la ligne -14 %', 'Le code sous la main']


def code(top, g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="cc" style="top:{top}px"{a}><div class="bx"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div></div></div>'


def an(el, g, fx):
    return el.replace('class="abs "', f'class="abs" data-g="{g}" data-fx="{fx}"', 1)


def check(top, done, tick=None, sm=False, g=None):
    """Checklist « Résolutions 2027 » : done = cases déjà cochées, tick = (index, groupe) de la case qui se coche."""
    a = f' data-g="{g}" data-fx="up"' if g else ''
    h = '' if sm else '<div class="h">Résolutions <b>2027</b></div>'
    rows = ''
    for k, t in enumerate(ITEMS):
        if tick and tick[0] == k:
            box = f'<s class="on" data-g="{tick[1]}" data-fx="stamp">✔</s>'
        else:
            box = '<s class="on">✔</s>' if k < done else '<s></s>'
        rows += f'<div class="it">{box}<span>{t if not sm else ["Code avant Payer", "Ligne -14 %", "Code sous la main"][k]}</span></div>'
    return f'<div class="ck {"sm" if sm else ""}" style="top:{top}px"{a}>{h}{rows}</div>'


CONF = ''.join(f'<div class="cf" style="left:{x}px;top:{y}px;background:{c};transform:rotate({r}deg)" data-g="0.{g}" data-fx="pop"></div>'
               for x, y, c, r, g in [(120, 140, '#d4a017', 20, 1), (900, 170, '#1f3fbf', -15, 2), (960, 520, '#d4a017', 35, 3), (80, 600, '#1f3fbf', 10, 2), (520, 120, '#d4a017', -30, 4)])

BODY = '''
  <div class="scene" data-s="0">''' + CONF + title("Ma résolution <b>2027</b><br><mark>qui ne coûte rien</mark>", 200, size=74) + code(460) + '''
   ''' + check(740, 0, None, g='0.1').replace('style="top:740px"', 'style="top:740px;left:290px;width:640px"') + '''
   ''' + an(svg(10, 840, 240, 470, GUYHAPPY, 'ink', '0 0 240 470'), '0.0', 'up') + '''</div>
  <div class="scene" data-s="1" data-in="pop"><div class="nb">1</div>''' + title('Le code <em>avant</em> Payer', 220, size=82) + '''
   <div class="pap" style="top:400px" data-g="1.0" data-fx="up"><div class="k" style="margin-top:0">CODE PROMO</div>
    <div class="fr"><div class="field">HACOO846</div><div class="ap">Appliquer</div></div><div class="r" style="margin-top:16px;width:70%"></div><div class="pay">Payer</div></div>
   ''' + circle(150, 470, 560, 170, '1.3') + '''
   <div class="note" style="left:200px;top:810px;transform:rotate(-3deg);font-size:58px" data-g="1.3" data-fx="pop">d'abord ici ↑</div>
   ''' + check(960, 0, (0, '1.4'), sm=True) + '''
   <div class="note g" style="left:90px;top:1020px;transform:rotate(-4deg);font-size:60px" data-g="1.4" data-fx="pop">pas après !</div></div>
  <div class="scene" data-s="2" data-in="right"><div class="nb">2</div>''' + title('Appliquer,<br>puis <em>la ligne</em>', 200, size=80) + '''
   <div class="pap" style="top:440px" data-g="2.0" data-fx="up"><div class="k" style="margin-top:0">CODE PROMO</div>
    <div class="fr"><div class="field">HACOO846</div><div class="ap dn" data-g="2.1" data-fx="tick">Appliquer</div></div><div class="ln2"></div><div class="pay">Payer</div></div>
   ''' + arrow(30, 600, 200, 280, ARR, '2.2') + '''
   <div class="okl" style="top:900px;left:30px" data-g="2.3" data-fx="stamp" data-slow="2.3"><span style="font-size:56px">✔ Code promo : -14 %</span></div>
   ''' + check(1080, 1, (1, '2.3'), sm=True).replace('left:560px', 'left:310px') + '''</div>
  <div class="scene" data-s="3" data-in="left">''' + title('Pas de ligne ?<br><em>Je ne paie pas</em> encore', 200, size=76) + '''
   <div class="pap" style="top:500px" data-g="3.0" data-fx="up"><div class="k" style="margin-top:0">CODE PROMO</div>
    <div class="fr"><div class="field" style="color:#9aa"> </div><div class="ap">Appliquer</div></div><div class="ln2">pas de ligne…</div><div class="pay">Payer</div></div>
   ''' + svg(410, 810, 260, 120, CROSS, 'red') + '''
   ''' + an(svg(760, 990, 240, 300, HANDSTOP, 'ink', '0 0 260 300'), '3.2', 'pop') + '''
   <div class="note" style="left:150px;top:1080px;transform:rotate(-3deg);font-size:58px" data-g="3.2" data-fx="pop">pas encore !</div></div>
  <div class="scene" data-s="4" data-in="pop"><div class="nb">3</div>''' + title('Le code <em>sous la main</em>', 220, size=80) + '''
   <div class="pit" style="top:410px" data-g="4.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div></div>
   ''' + underline2(480, 640, 165, '4.2') + '''
   <div class="note" style="left:470px;top:760px;transform:rotate(-3deg);font-size:58px" data-g="4.2" data-fx="pop">deux lettres O</div>
   <div class="note g" style="left:520px;top:850px;transform:rotate(-2deg);font-size:58px" data-g="4.3" data-fx="pop">puis 8-4-6</div>
   ''' + check(1000, 2, (2, '4.4'), sm=True) + '''
   ''' + an(svg(80, 850, 240, 470, GUYHMM, 'ink', '0 0 240 470'), '4.1', 'up') + '''</div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="okl" style="top:260px" data-g="5.0" data-fx="stamp"><span>✔ Code promo : -14 %</span></div>
   ''' + an(svg(420, 480, 240, 470, GUYHAPPY, 'ink', '0 0 240 470'), '5.0', 'up') + '''
   <div class="note" style="left:300px;top:980px;transform:rotate(-2deg);font-size:58px" data-g="5.1" data-fx="pop">sur la commande</div>
   <div class="note g" style="left:120px;top:1080px;transform:rotate(-2deg);font-size:48px" data-g="5.2" data-fx="pop">selon les conditions de l'appli</div>
   <div class="note" style="left:180px;top:1170px;transform:rotate(-2deg);font-size:48px" data-g="5.4" data-fx="pop">liens tendance en bio ↗</div></div>
  <div class="scene" data-s="6" data-in="pop">
   ''' + check(170, 3, None, g='6.0') + '''
   <div class="endw" data-g="6.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="6.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Offre soumise aux conditions de l'appli</div></div>
   <div class="note" style="left:200px;top:1180px;transform:rotate(-3deg);font-size:58px" data-g="6.2" data-fx="pop">enregistre-la pour 2027 ↗</div>
  </div>
'''
