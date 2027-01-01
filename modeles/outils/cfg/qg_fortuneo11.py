import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_explainer import *
import qg_explainer as _qe
import qg_monabanq11 as _M
# Vidéo QG du 01/01/2027 : Fortuneo, S4 « Pourquoi la banque récompense le bouche-à-oreille », style X variante « caisse de supermarché » (fond brun-jaune), mascotte « Caissier » (verte, casquette).
# Anti-ban (version 12/12) : aucun montant écrit, un seul montant dit à l'oral (prime parrain « jusqu'à cent trente euros », phrase de fin), « prime » jamais dit avant la fin.
# Voix : Clémence (gradium). Source : https://www.fortuneo.fr/parrainage lue le 01/01/2027 (parrain 100 € Fosfo / 130 € Gold, offre du 01.01.2027 au 31.01.2027).
NAME = 'qg_fortuneo11'
TITLE = 'QG Fortuneo S4 caisse'
GAP = 0.12
TAIL = 0.8
MINLEN = 1.2
ROOT = ':root{--bg:#231606}'
LINES = [
 ("Parrainage Fortuneo : pourquoi une banque aime le bouche-à-oreille ?",
  [("<em>Parrainage Fortuneo</em> :", None), ("pourquoi une banque", None), ("aime le", None), ("bouche-à-oreille ?", None)]),
 ("Comme un supermarché, elle veut des clients.",
  [("Comme un", None), ("<em>supermarché</em>,", None), ("elle veut", None), ("des <em>clients</em>.", None)]),
 ("La pub coûte cher. Alors elle récompense ceux qui t'invitent.",
  [("La <em>pub</em>", None), ("coûte cher.", None), ("Alors elle", None), ("<em>récompense</em>", None), ("ceux qui t'invitent.", None)]),
 ("Et elle espère que tu restes.",
  [("Et elle espère", None), ("que tu <em>restes</em>.", None)]),
 ("Si tu veux ouvrir chez Fortuneo, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>Fortuneo</em>,", None), ("je peux te parrainer :", None), ("<em>écris-moi</em>.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer tes amis : Fortuneo verse jusqu'à cent trente euros par ami qui remplit les conditions.",
  [("Et une fois client,", None), ("toi aussi", None), ("tu pourras parrainer", None), ("tes amis :", None), ("Fortuneo verse", None), ("jusqu'à…", "jusqu'à cent trente euros"), ("par ami qui remplit", None), ("les <em>conditions</em>.", None)]),
]
SPLITS = [(0.0, 3.15), (3.55, 5.7), (6.25, 9.65), (9.85, 11.05), (11.55, 14.5), (15.15, 21.95)]

CSS = _M.CSS
for a, b in [('#071c1a', '#231606'), ('#10403a', '#4a2e0c'), ('#4fd1b5', '#ffb400'), ('#a8f0dc', '#ffe08a'),
             ('79,209,181', '255,180,0'), ('150,235,215', '255,220,150'), ('5,20,18', '28,17,5'),
             ('#1f8f7a', '#b36b00'), ('#bfdcd5', '#e9d9b8'), ('#6a9a90', '#9a7a44'), ('#0d2a27', '#2e1d08')]:
    CSS = CSS.replace(a, b)


def caissier(*a, **k):
    m = _qe.mascot(*a, **k, name='CAISSE')
    for x, y in (('#fff0b3', '#e3f7d4'), ('#e3bf4c', '#7ccf5b'), ('#9c7716', '#3b7a28'), ('#8a6a12', '#2c5e1d')):
        m = m.replace(x, y)
    cap = ('<path d="M70 44 Q150 -30 230 44 Z" style="fill:#d23b2a;stroke:#7a1d12;stroke-width:6"/>'
           '<rect x="56" y="38" width="188" height="20" rx="10" style="fill:#f4efe4;stroke:#7a1d12;stroke-width:5"/>')
    i = m.rindex('</g></svg>')
    return m[:i] + cap + m[i:]


def svgico(inner, x, y, size, g=None, fx='pop', rot=0):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    r = f';rotate:{rot}deg' if rot else ''
    return f'<svg class="ico" style="left:{x}px;top:{y}px{r}" width="{size}" height="{size}" viewBox="0 0 200 200"{a}>{inner}</svg>'


CART = ('<path d="M10 40 L44 40 L70 140 L160 140" style="fill:none;stroke:#f4efe4;stroke-width:12;stroke-linecap:round;stroke-linejoin:round"/>'
        '<path d="M52 62 L184 62 L166 118 L70 118 Z" style="fill:#ffb400;stroke:#f4efe4;stroke-width:8;stroke-linejoin:round"/>'
        '<path d="M86 62 L92 118 M118 62 L120 118 M150 62 L146 118" style="stroke:#231606;stroke-width:6"/>'
        '<circle cx="84" cy="168" r="14" style="fill:#f4efe4"/><circle cx="148" cy="168" r="14" style="fill:#f4efe4"/>')
TILL = ('<rect x="20" y="96" width="160" height="76" rx="12" style="fill:#f4efe4"/>'
        '<rect x="40" y="30" width="96" height="58" rx="8" style="fill:#231606;stroke:#f4efe4;stroke-width:8"/>'
        '<path d="M56 60 L72 74 L112 42" style="fill:none;stroke:#7ccf5b;stroke-width:10;stroke-linecap:round;stroke-linejoin:round"/>'
        '<rect x="34" y="118" width="132" height="14" rx="7" style="fill:#ffb400"/><rect x="34" y="142" width="60" height="14" rx="7" style="fill:#4a2e0c"/>')

CSS += '.cond{font-size:34px !important;line-height:1.3 !important;width:840px !important}\n'
COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage Fortuneo, conditions lues le 01/01/2027 sur fortuneo.fr : '
        'primes soumises à conditions et à la carte choisie par le filleul ; offre du 01/01/2027 au 31/01/2027. <b>Lien de parrainage : je touche une prime.</b>')
MENT = '<div class="ment">Lien de parrainage : je touche une prime · Offre soumise à conditions</div><div class="kw">parrainage Fortuneo</div>'
PILL = 'background:#ffb400;color:#231606'

BODY = MENT + '''
  <div class="scene" data-s="0">''' + xtitle('Pourquoi une banque', 'aime le bouche-à-oreille ?', 330, g_line='0.1', s1=86, s2=64, uw=800) + \
    caissier(330, 650, 1.05, 'open', 'up', 'jump', 'up') + '''
   <div class="pill" style="left:200px;top:1070px;%s" data-g="0.2" data-fx="stamp">la vraie raison</div></div>
  <div class="scene" data-s="1" data-in="right">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="1.0" data-fx="up">comme un supermarché</div>''' % PILL + \
    svgico(CART, 60, 540, 400, '1.1', 'pop', -5) + svgico(TILL, 500, 560, 380, '1.2', 'pop', 5) + \
    caissier(330, 1040, 0.75, 'smile', 'hip', 'idle', 'up', '1.3', 'pop') + '''</div>
  <div class="scene" data-s="2" data-in="up">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="2.0" data-fx="up">la pub coûte cher</div>''' + \
    icon('tv', 80, 560, 330, '2.0', 'pop', -6) + icon('pub', 520, 590, 310, '2.1', 'pop', 6) + '''
   <div class="pill" style="left:110px;top:940px;font-size:48px;%s" data-g="2.3" data-fx="stamp">elle récompense</div>''' % PILL + \
    icon('client', 330, 1040, 200, '2.4', 'pop', 0) + '''</div>
  <div class="scene" data-s="3" data-in="right">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="3.0" data-fx="up">elle espère que tu restes</div>''' + \
    icon('bank', 90, 560, 330, '3.0', 'pop', -4) + icon('client', 540, 560, 330, '3.1', 'pop', 4) + \
    caissier(340, 1020, 0.75, 'smile', 'point', 'idle', '', '3.1', 'pop') + '''</div>
  <div class="scene" data-s="4" data-in="up">
   <div class="chat" style="top:340px;height:700px"><div class="hd"><div class="av"></div><div><div class="nm">@htm.invest</div><div class="st">parrainage Fortuneo</div></div></div>
    <div class="msg me" style="top:180px" data-g="4.0" data-fx="pop">Je veux un compte<span class="tm">lu ✓✓</span></div>
    <div class="dots" style="top:350px" data-g="4.1" data-fx="pop"><i></i><i></i><i></i></div>
    <div class="msg you" style="top:350px" data-g="4.2" data-fx="pop">Je peux te parrainer 🤝</div></div>
   <div class="cond" style="top:1080px;color:#e9d9b8">''' + COND + '''</div></div>
  <div class="scene" data-s="5" data-in="up">
   <div class="lab" style="left:0;width:930px;top:350px;font:400 66px/1 Anton;text-transform:uppercase" data-g="5.1" data-fx="up">une fois client</div>
   <div class="link" style="top:600px" data-g="5.2" data-fx="pop">Parrainer<small>dans ton espace client</small></div>''' + \
    caissier(340, 880, 0.75, 'smile', 'point', 'jump', 'up', '5.4', 'pop') + '''
   <div class="cond" style="top:1120px;color:#e9d9b8">''' + COND + '''</div></div>
'''
