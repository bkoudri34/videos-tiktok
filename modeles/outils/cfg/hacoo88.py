import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
# Hacoo, 12/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style T « Tuto illustré »,
# accent bleu pétrole / jaune fluo. Fiche de réserve « Vidéo 4 » du brief du 11/12 : « Ta pote te demande le code ? Dis-le comme ça » :
# dire juste le nom -> elle tape n'importe quoi (champ flou + croix, aucune lettre lisible) -> en majuscules, deux lettres O, pas de zéro
# -> puis 8, 4, 6 -> la case code promo avant de valider, appliquer -> ligne « ✔ Code promo : -14 % » (le seul ralenti) -> carte de fin.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : Speko Manon (cartesia sonic-3.5), speed 1.08, une synthèse par réplique, aucune réplique refaite ; silences internes
# plafonnés à 0,14-0,16 s, atempo 1.12, -19 LUFS, recollées avec 0,2 s au début et 0,3 s entre elles (SPLITS).
NAME = 'hacoo88'
TITLE = 'Tuto dicter le code bleu pétrole'
CODE = '<u>HACOO846</u>'
LINES = [
 ("Sur l'appli Hacou, ta pote te demande le code promo Hacou, huit cent quarante-six ? Dis-le comme ça.", [("Ta pote te demande", "Sur l'appli Akou, ta pote te demande"), ("le <i>code promo</i>", "le code promo Akou,"), (CODE + "&nbsp;?", "huit cent quarante-six ?"), ("<em>Dis-le comme&nbsp;ça.</em>", None)]),
 ("Si tu dis juste le nom, elle tape n'importe quoi.", [("Si tu dis", None), ("<em>juste le nom,</em>", None), ("elle tape", None), ("<i>n'importe quoi.</i>", None)]),
 ("Dis plutôt : en majuscules, deux lettres O, pas de zéro.", [("Dis plutôt :", None), ("en <em>MAJUSCULES,</em>", None), ("deux lettres <em>O,</em>", None), ("<i>pas de zéro.</i>", None)]),
 ("Puis huit, quatre, six. Code promo Hacou, huit cent quarante-six.", [("Puis <em>8, 4, 6.</em>", "Puis huit, quatre, six."), ("<i>Code promo</i>", "Code promo Akou,"), (CODE + ".", "huit cent quarante-six.")]),
 ("Elle le met dans la case code promo, avant de valider, puis elle appuie sur appliquer.", [("Elle le met", None), ("dans la case <em>code&nbsp;promo,</em>", None), ("<em>avant</em> de valider,", None), ("puis elle appuie", None), ("sur <i>appliquer.</i>", None)]),
 ("Elle a moins quatorze pour cent sur sa commande, selon les conditions de l'appli.", [("Elle a <em>-14&nbsp;%</em>", "Elle a moins quatorze pour cent"), ("sur sa commande,", None), ("selon les conditions", None), ("de l'appli.", None)]),
 ("Envoie-lui cette vidéo. Et les liens des articles tendance sont en bio.", [("<em>Envoie-lui</em> cette vidéo.", None), ("Les liens tendance", "Et les liens des articles tendance"), ("sont <i>en bio.</i>", None)]),
]
SPLITS = [(0.2, 5.327), (5.627, 8.292), (8.592, 11.846), (12.146, 16.62), (16.92, 21.238), (21.538, 24.869), (25.169, 28.747)]
MINLEN = 1.8
GAP = 0.28
TAIL = 2.3

AC = '#1d6a8a'
CSS = '''
#bgtex{background:linear-gradient(rgba(29,106,138,.10) 2px,transparent 2px) 0 0/100% 64px,linear-gradient(90deg,rgba(29,106,138,.06) 2px,transparent 2px) 0 0/64px 100%,#f8fafa !important}
.ttl em{color:#1d6a8a}
.ttl mark{background:#e9ff3b}
#sub em{background:#e9ff3b}
#sub i{color:#1d6a8a}
#sub u{display:inline-block;text-decoration:none;background:#fff;border:6px solid #111;border-radius:14px;padding:0 16px 4px;font-family:'Archivo Black','Arial Black',sans-serif;font-weight:400;letter-spacing:4px;box-shadow:6px 6px 0 #1d6a8a}
.cc{position:absolute;left:0;width:1080px;text-align:center;z-index:3}
.cc .bx{display:inline-block;background:#fff;border:7px solid #111;border-radius:28px;padding:10px 40px 16px;box-shadow:10px 12px 0 #1d6a8a;white-space:nowrap}
.cc .k{font:900 34px Inter;letter-spacing:3px}
.cc .c{font:400 96px/1.1 'Archivo Black','Arial Black',sans-serif;letter-spacing:8px}
.cc.big .c{font-size:118px}
.quo{position:absolute;padding:18px 34px;border:6px solid #111;border-radius:34px;background:#fff;font:700 46px 'Comic Relief',cursive;white-space:nowrap;box-shadow:6px 8px 0 #1d6a8a}
.quo:after{content:'';position:absolute;bottom:-34px;right:80px;border:18px solid transparent;border-top:20px solid #111}
.blur{position:absolute;left:150px;width:780px;padding:30px 36px;background:#fff;border:6px solid #111;border-radius:30px;box-shadow:10px 12px 0 #1d6a8a}
.blur .k{font:900 30px Inter;letter-spacing:3px;color:#1d6a8a;margin-bottom:12px}
.blur .f{height:110px;border:5px solid #111;border-radius:18px;display:flex;align-items:center;gap:18px;padding:0 26px}
.blur .f span{display:block;height:46px;border-radius:12px;background:#8a8f96;filter:blur(7px)}
.err{position:absolute;left:0;width:1080px;text-align:center}
.err span{display:inline-block;padding:10px 36px;border:7px solid #111;border-radius:24px;background:#ffe1e1;color:#b3122a;font:900 58px Inter;white-space:nowrap;box-shadow:8px 10px 0 #111}
.oz{position:absolute;width:380px;height:440px;border:7px solid #111;border-radius:40px;background:#fff;text-align:center;box-shadow:10px 12px 0 #111}
.oz .g{font:400 280px/1.25 'Archivo Black','Arial Black',sans-serif}
.oz .z{font:700 280px/1.25 'DejaVu Sans Mono',monospace}
.oz .l{font:900 44px Inter}
.oz.ok{background:#f3ffd0}
.oz .mk{position:absolute;top:-40px;right:-30px;width:110px;height:110px;border-radius:50%;border:7px solid #111;font:900 64px/96px Inter}
.oz.ok .mk{background:#3bb54a;color:#fff}
.oz.no .mk{background:#e63946;color:#fff}
.dg{position:absolute;display:flex;gap:30px;left:0;width:1080px;justify-content:center}
.dg b{display:flex;width:170px;height:170px;align-items:center;justify-content:center;border:7px solid #111;border-radius:30px;background:#e9ff3b;font:400 120px 'Archivo Black','Arial Black',sans-serif;box-shadow:8px 10px 0 #1d6a8a}
.pap{position:absolute;left:150px;width:780px;padding:30px 40px;background:#fff;border:6px solid #111;border-radius:34px;box-shadow:10px 12px 0 #1d6a8a}
.pap .t{font:900 40px Inter;margin-bottom:16px}
.pap .r{height:56px;border-radius:14px;background:#e3ecef;margin-bottom:12px}
.pap .k{margin-top:16px;font:900 30px Inter;letter-spacing:3px;color:#1d6a8a}
.pap .fr{display:flex;gap:16px;margin-top:8px}
.pap .fr .field{flex:1;height:100px;font:400 56px 'Archivo Black','Arial Black',sans-serif;letter-spacing:4px}
.pap .ap{height:100px;padding:0 26px;border-radius:18px;background:#e9ff3b;color:#111;font:900 32px Inter;display:flex;align-items:center;border:5px solid #111}
.pap .pay{margin-top:18px;height:84px;border-radius:42px;background:#111;color:#fff;font:900 36px Inter;display:flex;align-items:center;justify-content:center}
.okl{position:absolute;left:0;width:1080px;text-align:center}
.okl span{display:inline-block;padding:10px 40px;border:7px solid #111;border-radius:26px;background:#d9f7dd;color:#166534;font:900 70px Inter;white-space:nowrap;box-shadow:8px 10px 0 #111}
.note.b{color:#1d6a8a}
.endw{top:330px !important;box-shadow:12px 14px 0 #1d6a8a !important}
.endw .c{font:400 120px/1.15 'Archivo Black','Arial Black',sans-serif !important;letter-spacing:6px;background:#e9ff3b !important}
'''

GIRL = '''<g class="ink"><circle cx="120" cy="80" r="56"/><path d="M66 70 Q70 14 120 22 Q172 16 176 74"/><path d="M172 54 Q222 70 206 150"/>
 <path d="M98 74 l0 6 M142 74 l0 6"/><path d="M104 108 Q120 118 136 108"/>
 <path d="M120 136 L120 330"/><path d="M120 330 L70 460 M120 330 L170 460"/><path d="M120 190 L200 270"/><path d="M120 190 L14 168"/></g>'''
GIRLHAPPY = GIRL.replace('M104 108 Q120 118 136 108', 'M96 102 Q120 132 144 102').replace('M120 190 L14 168', 'M120 190 L40 80')
PHONE = '''<g class="ink"><rect x="20" y="10" width="200" height="380" rx="34" style="fill:#fff"/><path d="M90 40 L150 40"/><rect x="45" y="80" width="150" height="40" rx="10" style="fill:#e3ecef;stroke-width:5"/>
 <rect x="45" y="140" width="150" height="40" rx="10" style="fill:#e3ecef;stroke-width:5"/><rect x="45" y="300" width="150" height="56" rx="28" style="fill:#111"/></g>'''
FINGER = '''<g class="ink"><path d="M40 260 L40 70 Q40 40 65 40 Q90 40 90 70 L90 150 Q90 130 112 130 Q134 130 134 152 L134 165 Q134 148 154 148 Q176 148 176 170 L176 240 Q176 300 120 310 L80 310 Q40 300 40 260 Z" style="fill:#fff"/></g>'''
XMARK = '<path class="dr" pathLength="1" d="M20 20 L180 180" data-g="{g}" data-fx="draw"/><path class="dr" pathLength="1" d="M180 20 L20 180" data-g="{g}" data-fx="draw"/>'


def code(top, g=None, fx='pop', cls=''):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="cc {cls}" style="top:{top}px"{a}><div class="bx"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div></div></div>'


def an(el, g, fx):
    return el.replace('class="abs "', f'class="abs" data-g="{g}" data-fx="{fx}"', 1)


BODY = '''
  <div class="scene" data-s="0">''' + title("Ta pote veut ton code ?<br><mark>Dis-le comme ça</mark>", 200, size=68) + code(440) + '''
   ''' + svg(110, 790, 240, 470, GUY, 'ink', '0 0 240 470') + '''
   ''' + an(svg(730, 790, 240, 470, GIRL, 'ink', '0 0 240 470'), '0.0', 'up') + '''
   <div class="quo" style="left:470px;top:680px;transform:rotate(3deg)" data-g="0.1" data-fx="pop">c'est quoi le code ?</div>
   <div class="note" style="left:330px;top:1130px;transform:rotate(-3deg);font-size:54px" data-g="0.3" data-fx="pop">dis-le bien ↓</div></div>
  <div class="scene" data-s="1" data-in="pop">''' + title('Juste le nom ?<br><em>Mauvaise idée</em>', 210, size=80) + '''
   <div class="blur" style="top:470px" data-g="1.0" data-fx="up"><div class="k">CODE PROMO</div><div class="f"><span style="width:150px"></span><span style="width:90px"></span><span style="width:200px"></span><span style="width:70px"></span></div></div>
   ''' + svg(440, 500, 200, 200, XMARK.format(g='1.3'), 'red', '0 0 200 200') + '''
   <div class="err" style="top:880px" data-g="1.3" data-fx="stamp"><span>✗ code introuvable</span></div>
   <div class="note" style="left:200px;top:1050px;transform:rotate(-3deg);font-size:58px" data-g="1.2" data-fx="pop">elle tape au hasard…</div></div>
  <div class="scene" data-s="2" data-in="right">''' + title('Deux lettres <em>O</em><br><mark>pas de zéro</mark>', 210, size=82) + '''
   <div class="oz ok" style="left:110px;top:520px;transform:rotate(-3deg)" data-g="2.2" data-fx="stamp"><div class="g">O</div><div class="l">la lettre O</div><div class="mk">✔</div></div>
   <div class="oz no" style="left:590px;top:540px;transform:rotate(3deg)" data-g="2.3" data-fx="stamp"><div class="z">0</div><div class="l">le chiffre 0</div><div class="mk">✗</div></div>
   <div class="note b" style="left:250px;top:1050px;transform:rotate(-2deg);font-size:60px" data-g="2.1" data-fx="pop">en MAJUSCULES ✔</div></div>
  <div class="scene" data-s="3" data-in="left">''' + title('Puis 8 · 4 · 6', 220, size=86) + '''
   <div class="dg" style="top:380px" data-g="3.0" data-fx="up"><b>8</b><b>4</b><b>6</b></div>
   ''' + code(680, '3.1', 'stamp', 'big') + '''
   <div class="note" style="left:150px;top:1010px;transform:rotate(-3deg);font-size:54px" data-g="3.2" data-fx="pop">✔ en majuscules, sans espace</div></div>
  <div class="scene" data-s="4" data-in="pop">''' + title('<em>Avant</em> de valider', 210, size=82) + '''
   <div class="pap" style="top:350px" data-g="4.0" data-fx="up"><div class="t">Ma commande</div><div class="r"></div><div class="r" style="width:70%"></div>
    <div class="k">CODE PROMO</div><div class="fr"><div class="field"><span data-g="4.1" data-fx="type">HACOO846</span></div><div class="ap">Appliquer</div></div>
    <div class="pay">Valider</div></div>
   ''' + circle(620, 590, 280, 170, '4.4') + '''
   ''' + an(svg(790, 690, 216, 350, FINGER, '', '0 0 216 350'), '4.4', 'up') + '''
   <div class="note" style="left:130px;top:1030px;transform:rotate(-3deg);font-size:56px" data-g="4.2" data-fx="pop">la case code promo ↑</div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="okl" style="top:260px" data-g="5.0" data-fx="stamp" data-slow="5.0"><span>✔ Code promo : -14 %</span></div>
   ''' + svg(150, 520, 240, 400, PHONE, 'ink', '0 0 240 400') + '''
   ''' + an(svg(640, 560, 240, 470, GIRLHAPPY, 'ink', '0 0 240 470'), '5.0', 'up') + '''
   <div class="note b" style="left:430px;top:470px;transform:rotate(4deg);font-size:60px" data-g="5.1" data-fx="pop">ça marche !</div>
   <div class="note" style="left:120px;top:1080px;transform:rotate(-2deg);font-size:48px" data-g="5.2" data-fx="pop">selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="endw" data-g="6.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="6.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Offre soumise aux conditions de l'appli</div></div>
   <div class="note" style="left:250px;top:1040px;transform:rotate(-3deg);font-size:60px" data-g="6.0" data-fx="pop">envoie-lui la vidéo ↗</div>
  </div>
'''
