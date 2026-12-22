import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
# Hacoo, 22/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style T « Tuto illustré »,
# accent rouge tomate / bleu ciel sur fond blanc. Fiche de réserve « Vidéo 3 » du brief du 21/12 : « Code appliqué ? Il te reste une étape » :
# bouton Appliquer -> 1. le coupon à cocher SI proposé + Confirmer -> 2. la ligne « ✔ Code promo : -14 % » sous la case (le seul ralenti)
# -> 3. pas de ligne ? on ne paie pas encore (croix sur Payer) -> retour à la case HACOO846 (deux lettres O) -> -14 % selon les conditions -> fin.
# Sans sujet R. Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six », dit dès 0,2 s).
# Voix : Speko Hélène (inworld), speed 1.08, une synthèse par réplique, aucune réplique refaite ;
# silences internes plafonnés à 0,16 s, atempo 1.08, -19 LUFS, recollées avec 0,2 s au début et 0,3 s entre elles (SPLITS).
NAME = 'hacoo102'
TITLE = 'Tuto etape oubliee rouge tomate'
CODE = '<u>HACOO846</u>'
LINES = [
 ("Sur l'appli Hacou, tu as appliqué le code promo Hacou, huit cent quarante-six ? Il te reste une étape.", [("Sur l'appli,", "Sur l'appli Akou,"), ("tu as <em>appliqué</em>", None), ("le <i>code promo</i>", "le code promo Akou,"), (CODE + " ?", "huit cent quarante-six ?"), ("Il te reste", None), ("<em>une étape.</em>", None)]),
 ("Si un coupon t'est proposé, coche-le, et confirme.", [("<em>Si</em> un coupon", None), ("t'est proposé,", None), ("<i>coche-le,</i>", None), ("et confirme.", None)]),
 ("Ensuite, regarde sous la case : la ligne moins quatorze pour cent doit apparaître.", [("Ensuite, regarde", None), ("sous la case :", None), ("la ligne <em>-14&nbsp;%</em>", "la ligne moins quatorze pour cent"), ("doit <i>apparaître.</i>", None)]),
 ("Pas de ligne ? Ne paie pas encore.", [("Pas de ligne ?", None), ("<em>Ne paie pas</em>", None), ("encore.", None)]),
 ("Reviens à la case : code promo Hacou, huit cent quarante-six. Deux lettres O, et appliquer.", [("Reviens à la case :", None), ("<i>code promo</i>", "code promo Akou,"), (CODE + ".", "huit cent quarante-six."), ("<em>Deux lettres O,</em>", None), ("et appliquer.", None)]),
 ("Tu as moins quatorze pour cent sur ta commande, selon les conditions de l'appli.", [("Tu as <em>-14&nbsp;%</em>", "Tu as moins quatorze pour cent"), ("sur ta commande,", None), ("selon les conditions", None), ("de l'appli.", None)]),
 ("Les liens des articles tendance sont en bio. Enregistre la vidéo pour ne plus sauter l'étape.", [("Les liens tendance", "Les liens des articles tendance"), ("sont <i>en bio.</i>", None), ("<em>Enregistre</em> la vidéo", None), ("pour ne plus sauter", None), ("l'étape.", None)]),
]
SPLITS = [(0.2, 4.834), (5.134, 7.603), (7.903, 11.688), (11.988, 13.62), (13.92, 18.422), (18.722, 21.705), (22.005, 25.868)]
MINLEN = 1.8
GAP = 0.28
TAIL = 2.2

AC = '#2f86c9'
OR = '#e8452c'
CSS = '''
#bgtex{background:linear-gradient(rgba(47,134,201,.10) 2px,transparent 2px) 0 0/100% 64px,linear-gradient(90deg,rgba(47,134,201,.06) 2px,transparent 2px) 0 0/64px 100%,#fbfbf8 !important}
.ttl em{color:#e8452c}
.ttl mark{background:#cfe8fa}
#sub em{background:#ffc2b5}
#sub i{color:#1f6fae}
#sub u{display:inline-block;text-decoration:none;background:#fff;border:6px solid #111;border-radius:14px;padding:0 16px 4px;font-family:'Archivo Black','Arial Black',sans-serif;font-weight:400;letter-spacing:4px;box-shadow:6px 6px 0 #2f86c9}
.cc{position:absolute;left:0;width:1080px;text-align:center;z-index:3}
.cc .bx{display:inline-block;background:#fff;border:7px solid #111;border-radius:28px;padding:10px 40px 16px;box-shadow:10px 12px 0 #2f86c9;white-space:nowrap}
.cc .k{font:900 34px Inter;letter-spacing:3px}
.cc .c{font:400 96px/1.1 'Archivo Black','Arial Black',sans-serif;letter-spacing:8px}
.cc.big .c{font-size:120px}
.pap{position:absolute;left:150px;width:780px;padding:30px 40px;background:#fff;border:6px solid #111;border-radius:34px;box-shadow:10px 12px 0 #2f86c9}
.pap .t{font:900 40px Inter;margin-bottom:16px}
.pap .r{height:50px;border-radius:14px;background:#e3edf5;margin-bottom:12px}
.pap .k{margin-top:16px;font:900 30px Inter;letter-spacing:3px;color:#1f6fae}
.pap .fr{display:flex;gap:16px;margin-top:8px}
.pap .fr .field{flex:1;height:100px;font:400 56px 'Archivo Black','Arial Black',sans-serif;letter-spacing:4px}
.pap .ap{height:100px;padding:0 26px;border-radius:18px;background:#cfe8fa;color:#111;font:900 32px Inter;display:flex;align-items:center;border:5px solid #111}
.pap .ap.dn{background:#2f86c9;color:#fff;transform:translateY(6px);box-shadow:inset 0 6px 0 rgba(0,0,0,.25)}
.pap .pay{margin-top:18px;height:84px;border-radius:42px;background:#111;color:#fff;font:900 36px Inter;display:flex;align-items:center;justify-content:center}
.pap .ln2{margin-top:16px;height:84px;border-radius:18px;border:5px dashed #9bb7cc;display:flex;align-items:center;padding-left:24px;font:900 44px Inter;color:#166534}
.cp{display:flex;align-items:center;gap:24px;margin:18px 0;padding:18px 22px;border:5px solid #111;border-radius:22px;background:#f2f8fd;font:800 44px Inter}
.cp s{text-decoration:none;display:flex;width:72px;height:72px;border:6px solid #111;border-radius:14px;align-items:center;justify-content:center;font:900 50px Inter;color:#fff;background:#fff;flex:none}
.cp s.on{background:#e8452c}
.okl{position:absolute;left:0;width:1080px;text-align:center}
.okl span{display:inline-block;padding:10px 40px;border:7px solid #111;border-radius:26px;background:#d9f7dd;color:#166534;font:900 70px Inter;white-space:nowrap;box-shadow:8px 10px 0 #111}
.nb{position:absolute;left:480px;top:66px;width:120px;height:120px;border-radius:50%;border:7px solid #111;background:#e8452c;color:#fff;font:900 76px/106px Inter;text-align:center;box-shadow:6px 8px 0 #2f86c9;z-index:4}
.note.b{color:#1f6fae}
.qm{position:absolute;font:900 230px/1 Inter;color:#e8452c;-webkit-text-stroke:6px #111}
.oo{position:absolute;font:900 44px Inter;color:#e8452c}
.endw{top:330px !important;box-shadow:12px 14px 0 #2f86c9 !important}
.endw .c{font:400 120px/1.15 'Archivo Black','Arial Black',sans-serif !important;letter-spacing:6px;background:#cfe8fa !important}
'''

GUYHAPPY = GUY.replace('M100 108 Q120 120 140 108', 'M94 102 Q120 134 146 102').replace('M120 190 L230 170', 'M120 190 L210 80')
GUYHMM = GUY.replace('M100 108 Q120 120 140 108', 'M104 112 L136 106').replace('M120 190 L230 170', 'M120 190 L190 150 L150 112')
CROSS = '<path class="dr" pathLength="1" d="M10 10 L250 110" data-g="3.1" data-fx="draw"/><path class="dr" pathLength="1" d="M250 10 L10 110" data-g="3.1" data-fx="draw"/>'
ARR = 'M60 10 C 20 120, 40 200, 150 260 M150 260 L100 255 M150 260 L130 215'


def code(top, g=None, fx='pop', cls=''):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="cc {cls}" style="top:{top}px"{a}><div class="bx"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div></div></div>'


def an(el, g, fx):
    return el.replace('class="abs "', f'class="abs" data-g="{g}" data-fx="{fx}"', 1)


BODY = '''
  <div class="scene" data-s="0">''' + title("Code appliqué ?<br><mark>Il te reste une étape</mark>", 200, size=72) + code(440) + '''
   <div class="pap" style="top:720px;left:380px;width:560px;padding:24px 30px" data-g="0.1" data-fx="up"><div class="k" style="margin-top:0">CODE PROMO</div>
    <div class="fr"><div class="field" style="font-size:40px;height:90px">HACOO846</div><div class="ap dn" style="height:90px;font-size:28px">Appliquer</div></div><div class="r" style="margin-top:16px;width:70%"></div></div>
   ''' + an(svg(110, 760, 240, 470, GUYHAPPY, 'ink', '0 0 240 470'), '0.0', 'up') + '''
   <div class="qm" style="left:760px;top:1010px" data-g="0.4" data-fx="pop">?</div>
   <div class="note" style="left:420px;top:1080px;transform:rotate(-4deg);font-size:62px" data-g="0.4" data-fx="pop">fini ?</div></div>
  <div class="scene" data-s="1" data-in="pop"><div class="nb">1</div>''' + title('Le <em>coupon</em> à cocher', 220, size=80) + '''
   <div class="pap" style="top:420px" data-g="1.0" data-fx="up"><div class="t">Coupon proposé</div>
    <div class="cp"><s class="on" data-g="1.2" data-fx="stamp">✔</s><span>Utiliser le coupon</span></div>
    <div class="r" style="width:60%"></div><div class="pay" data-g="1.3" data-fx="tick">Confirmer</div></div>
   ''' + circle(150, 500, 210, 150, '1.2') + '''
   <div class="note b" style="left:200px;top:1000px;transform:rotate(-3deg);font-size:58px" data-g="1.0" data-fx="pop">seulement s'il s'affiche</div></div>
  <div class="scene" data-s="2" data-in="right"><div class="nb">2</div>''' + title('Regarde <em>la ligne</em>', 220, size=84) + '''
   <div class="pap" style="top:400px" data-g="2.0" data-fx="up"><div class="k" style="margin-top:0">CODE PROMO</div>
    <div class="fr"><div class="field">HACOO846</div><div class="ap dn">Appliquer</div></div><div class="ln2"></div><div class="pay">Payer</div></div>
   ''' + arrow(40, 560, 200, 280, ARR, '2.1') + '''
   <div class="okl" style="top:880px;left:30px" data-g="2.2" data-fx="stamp" data-slow="2.2"><span style="font-size:56px">✔ Code promo : -14 %</span></div>
   <div class="note" style="left:230px;top:1100px;transform:rotate(-2deg);font-size:56px" data-g="2.3" data-fx="pop">sous la case ↑</div></div>
  <div class="scene" data-s="3" data-in="left"><div class="nb">3</div>''' + title('Pas de ligne ?<br><em>Ne paie pas</em> encore', 200, size=76) + '''
   <div class="pap" style="top:520px" data-g="3.0" data-fx="up"><div class="k" style="margin-top:0">CODE PROMO</div>
    <div class="fr"><div class="field" style="color:#9aa"> </div><div class="ap">Appliquer</div></div><div class="ln2" style="color:#b33;border-color:#e8452c">pas de ligne…</div><div class="pay">Payer</div></div>
   ''' + svg(410, 830, 260, 120, CROSS, 'red') + '''
   ''' + an(svg(760, 1010, 240, 300, HANDSTOP, 'ink', '0 0 260 300'), '3.2', 'pop') + '''
   <div class="note b" style="left:150px;top:1090px;transform:rotate(-3deg);font-size:58px" data-g="3.2" data-fx="pop">pas encore !</div></div>
  <div class="scene" data-s="4" data-in="pop">''' + title('Reviens <em>à la case</em>', 210, size=82) + '''
   ''' + code(400, '4.1', 'pop', 'big') + '''
   <div class="oo" style="left:300px;top:690px" data-g="4.3" data-fx="pop"></div>
   ''' + underline2(445, 640, 230, '4.3') + '''
   <div class="note" style="left:320px;top:720px;transform:rotate(-3deg);font-size:58px" data-g="4.3" data-fx="pop">deux lettres O</div>
   <div class="pap" style="top:860px;left:340px;width:560px;padding:24px 30px" data-g="4.4" data-fx="up"><div class="fr" style="margin-top:0"><div class="ap dn" style="flex:1;justify-content:center;font-size:40px">Appliquer</div></div></div>
   ''' + an(svg(50, 820, 240, 470, GUYHMM, 'ink', '0 0 240 470'), '4.0', 'up') + '''</div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="okl" style="top:260px" data-g="5.0" data-fx="stamp"><span>✔ Code promo : -14 %</span></div>
   ''' + an(svg(420, 500, 240, 470, GUYHAPPY, 'ink', '0 0 240 470'), '5.0', 'up') + '''
   <div class="note b" style="left:300px;top:1000px;transform:rotate(-2deg);font-size:58px" data-g="5.1" data-fx="pop">sur ta commande</div>
   <div class="note" style="left:120px;top:1110px;transform:rotate(-2deg);font-size:48px" data-g="5.2" data-fx="pop">selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="endw" data-g="6.0" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="6.1" data-fx="pop">liens des articles tendance en bio</div><div class="x">Offre soumise aux conditions de l'appli</div></div>
   <div class="note" style="left:150px;top:1040px;transform:rotate(-3deg);font-size:58px" data-g="6.2" data-fx="pop">enregistre la vidéo ↗</div>
  </div>
'''
