import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from luxe import *
# Vidéo QG du 27/12/2026 : S7 Monabanq « peut-on parrainer sans être client ? » (V3 nuit & or, variante améthyste, copie de qg_duel4.py).
# Sources monabanq.com/fr/parrainage.html lue le 27/12/2026 : parrain = client majeur résidant en France ; filleul = ni client, ni ancien client ; parrain « jusqu'à 50 € ».
# Voix : Clémence (gradium), un bloc de 6 répliques.
NAME = 'qg_monabanq14'
TITLE = 'QG Monabanq S7 parrainer sans etre client'
ROOT = ':root{--bg:#07060a}'
JS = 'const CAM=0.45, PUSH=0.012;' + '''
function extra(t){document.querySelectorAll('.flo').forEach((e,i)=>{e.style.translate=`0 ${Math.sin(t*3+i*1.7)*9}px`});}
'''
GAP = 0.28
TAIL = 1.3
MINLEN = 1.5
LINES = [
 ("Parrainage Monabanq : peut-on parrainer sans être client ?",
  [("<em>Parrainage Monabanq</em> :", None), ("peut-on parrainer", None), ("sans être <i>client</i> ?", None)]),
 ("Imagine : un pote demande. Réponse courte : non.",
  [("<em>Imagine</em> : un pote demande.", None), ("Réponse courte :", None), ("<i>non</i>.", None)]),
 ("Le parrain doit déjà avoir son compte.",
  [("Le <em>parrain</em>", None), ("doit déjà avoir", None), ("son <em>compte</em>.", None)]),
 ("Et le filleul, jamais client avant.",
  [("Et le <em>filleul</em> :", None), ("<i>jamais client</i> avant.", None)]),
 ("Si tu veux ouvrir chez Monabanq, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>Monabanq</em>,", None), ("je peux te parrainer :", None), ("<em>écris-moi</em>.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer tes amis : Monabanq verse jusqu'à 50 euros par ami qui remplit les conditions.",
  [("", None), ("", None), ("", None)]),
]
SPLITS = [(0.0, 2.755), (3.379, 6.147), (6.48, 8.529), (8.78, 10.632), (10.861, 14.032), (14.542, 21.128)]

A = '#b98cff'  # accent améthyste

CSS = '''
#bgtex{background:radial-gradient(ellipse 70% 45% at 50% 52%,rgba(120,80,190,.28),transparent 70%),radial-gradient(circle,rgba(217,162,76,.10) 2px,transparent 2.5px) 0 0/36px 36px,#09070d !important}
#sub{display:block;position:absolute;left:110px;top:1400px;width:780px;padding:14px 26px;border-radius:44px;background:rgba(14,11,20,.88);border:2px solid rgba(217,162,76,.55);
 text-align:center;font:800 50px/1.15 Inter;color:#f4efe6;z-index:7}
#sub:empty{display:none}
#sub em{font-style:normal;color:#f3c766}
#sub i{font-style:normal;color:#c9a6ff}
.ment{position:absolute;left:110px;top:196px;width:780px;padding:10px 16px 12px;border:2px solid rgba(217,162,76,.75);border-radius:18px;background:rgba(10,8,14,.92);text-align:center;z-index:9}
.ment b{display:block;font:800 27px Inter;color:#f4efe6;white-space:nowrap}
.ment span{display:block;font:700 23px Inter;color:#f3c766;white-space:nowrap}
.hd{left:80px;width:840px}
.am{color:#c9a6ff;text-shadow:0 0 20px rgba(185,140,255,.55)}
.vs{position:absolute;left:400px;top:700px;width:200px;height:200px;border-radius:50%;border:6px solid #e0ac55;display:flex;align-items:center;justify-content:center;font:900 84px 'DejaVu Serif',serif;
 color:#f3c766;background:radial-gradient(circle,#2a1f10,#0c0a08);box-shadow:0 0 60px rgba(240,180,80,.45)}
.bk{position:absolute;top:640px;width:300px;height:320px;border-radius:40px;border:3px solid rgba(217,162,76,.7);background:rgba(28,22,36,.75);text-align:center;padding-top:40px}
.bk .n{font:900 42px Inter;color:#f4efe6;letter-spacing:2px;margin-top:22px;white-space:nowrap}
.ico{stroke:#f3c766;stroke-width:7;fill:none;stroke-linecap:round;stroke-linejoin:round}
.ic{position:absolute;width:250px;height:250px}
.lab{position:absolute;font:800 38px Inter;color:#e9e4da;white-space:nowrap;text-align:center}
.stp{position:absolute;padding:12px 30px;border:7px solid #c9a6ff;color:#c9a6ff;font:900 60px Inter;letter-spacing:2px;transform:rotate(-7deg);border-radius:16px;background:rgba(14,11,20,.85);white-space:nowrap}
.xbar{position:absolute;height:14px;border-radius:7px;background:#e0453a;transform-origin:0 50%;box-shadow:0 0 18px rgba(224,69,58,.6)}
.who{position:absolute;width:150px;height:200px}
.card{position:absolute;left:110px;width:780px;height:180px;border-radius:30px;border:3px solid rgba(217,162,76,.7);background:rgba(28,22,36,.8);display:flex;align-items:center;gap:30px;padding:0 34px}
.card .bd{flex:none;width:96px;height:96px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 58px Inter}
.card .bd.ok{background:#1f9d6b;color:#fff;box-shadow:0 0 26px rgba(95,227,168,.5)}
.card .bd.no{background:#5a1d1a;color:#ff8a80;border:4px solid #e0453a}
.card b{display:block;font:900 46px Inter;color:#f4efe6;white-space:nowrap}
.card span{display:block;font:600 32px Inter;color:#cfc6b6;margin-top:6px;white-space:nowrap}
.mo{position:absolute;left:130px;top:760px;width:740px;display:grid;grid-template-columns:repeat(6,1fr);gap:22px}
.mo i{display:block;height:100px;border-radius:50%;border:3px solid rgba(217,162,76,.45);background:rgba(28,22,36,.7)}
.mo i.on{background:rgba(185,140,255,.12);border:5px solid #c9a6ff;box-shadow:0 0 22px rgba(185,140,255,.45)}
.ch2{position:absolute;left:110px;width:720px}
.bb{max-width:560px;padding:22px 30px;border-radius:34px;font:700 40px/1.2 Inter;margin-bottom:22px}
.bb.me{margin-left:auto;background:linear-gradient(180deg,#f6d27a,#d9a24c);color:#1a1408;border-bottom-right-radius:8px}
.bb.you{background:#2a2433;color:#f4efe6;border-bottom-left-radius:8px}
.cond{left:110px;width:780px;font-size:29px;color:#d6cfc2}
'''


def ico(kind, x, y, g, s=250):
    P = {
        'bank': '<path d="M30 92 L125 34 L220 92 Z"/><path d="M40 100 L210 100"/><path d="M62 112 L62 190 M104 112 L104 190 M146 112 L146 190 M188 112 L188 190"/><path d="M30 204 L220 204"/>',
        'tv': '<rect x="20" y="60" width="210" height="140" rx="18"/><path d="M95 26 L125 60 L155 26"/><path d="M70 200 L58 230 M180 200 L192 230"/><path d="M62 150 l30 -30 l30 30 l30 -30 l30 30"/>',
        'pub': '<rect x="35" y="20" width="180" height="170" rx="8"/><path d="M125 190 L125 232 M80 232 L170 232"/><text x="125" y="128" text-anchor="middle" style="font:900 66px Inter;fill:#f3c766;stroke:none">PUB</text>',
        'phone': '<rect x="70" y="16" width="110" height="214" rx="22"/><circle cx="125" cy="86" r="26"/><path d="M90 160 Q125 120 160 160"/><path d="M112 196 L138 196"/>',
        'person': '<circle cx="125" cy="70" r="44"/><path d="M50 230 Q50 130 125 130 Q200 130 200 230"/>',
    }[kind]
    return (f'<svg class="ic flo" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px" viewBox="0 0 250 250" data-g="{g}" data-fx="pop"><g class="ico">{P}</g></svg>')


def hd(top, items):
    out = []
    for cls, txt, g, st in items:
        a = f' data-g="{g}" data-fx="tw"' if g else ''
        s = f' style="{st}"' if st else ''
        out.append(f'<div class="{cls}"{s}{a}>{txt}</div>')
    return f'<div class="hd" style="top:{top}px">' + ''.join(out) + '</div>'


BODY = '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0">''' + hd(320, [('h1', 'PARRAINAGE', None, 'font-size:70px'), ('h1 gold', 'MONABANQ', None, 'font-size:92px'), ('h1 am', 'SANS ÊTRE CLIENT ?', None, 'font-size:62px')]) + ico('person', 375, 700, '0.0', 250) + '''
   <div class="stp" style="left:330px;top:1010px" data-g="0.2" data-fx="stamp">POSSIBLE ?</div></div>
  <div class="scene" data-s="1" data-in="right">''' + hd(320, [('h1', 'UN POTE DEMANDE', '1.0', 'font-size:66px')]) + '''
   <div class="ch2" style="top:470px"><div class="bb you" data-g="1.0" data-fx="left">Je peux parrainer sans être client ?</div>
    <div class="bb me" data-g="1.1" data-fx="right">Réponse courte…</div></div>
   <div class="stp" style="left:360px;top:900px;font-size:90px" data-g="1.2" data-fx="stamp">NON</div></div>
  <div class="scene" data-s="2" data-in="up">''' + hd(330, [('h1', 'LE PARRAIN', '2.0', 'font-size:84px'), ('it gold', 'déjà client Monabanq', '2.1', 'font-size:60px')]) + '''
   <div class="card" style="top:680px" data-g="2.0" data-fx="left"><div class="bd ok">✓</div><div><b>DÉJÀ UN COMPTE</b><span>compte courant ou livret</span></div></div>
   <div class="card" style="top:900px" data-g="2.2" data-fx="left"><div class="bd ok">✓</div><div><b>MAJEUR</b><span>et résidant en France</span></div></div>
   <div class="lab" style="left:110px;width:780px;top:1130px;font-size:32px;color:#cfc6b6;white-space:normal" data-g="2.2" data-fx="up">d'après le site officiel de Monabanq</div></div>
  <div class="scene" data-s="3" data-in="right">''' + hd(330, [('h1', 'LE FILLEUL', '3.0', 'font-size:84px'), ('it gold', 'nouveau chez Monabanq', '3.1', 'font-size:58px')]) + '''
   <div class="card" style="top:680px" data-g="3.0" data-fx="right"><div class="bd ok">✓</div><div><b>JAMAIS CLIENT</b><span>ni ancien client</span></div></div>
   <div class="card" style="top:900px" data-g="3.1" data-fx="right"><div class="bd no">✗</div><div><b>DÉJÀ CLIENT</b><span>parrainage impossible</span></div></div></div>
  <div class="scene" data-s="4" data-in="pop">''' + hd(320, [('h1 s', 'TU VEUX UN PARRAIN ?', '4.0', 'font-size:64px')]) + '''
   <div class="ch2" style="top:460px"><div class="bb you" data-g="4.1" data-fx="left">Tu peux me parrainer ?</div>
    <div class="bb me" data-g="4.3" data-fx="right">Oui, écris-moi</div></div>
   <div class="pill" style="top:800px;left:110px;width:780px" data-g="4.3" data-fx="up"><div class="pin">@</div><div><b>@htm.invest</b><span>Monabanq : je t'explique</span></div></div></div>
  <div class="scene" data-s="5" data-in="pop">''' + hd(330, [('h1 gold', 'MONABANQ', '5.0', 'font-size:92px'), ('it', 'on en parle en privé', '5.1', 'font-size:56px')]) + ico('phone', 375, 640, '5.0', 250) + '''
   <div class="lab" style="left:110px;width:780px;top:960px;white-space:normal" data-g="5.1" data-fx="up">conditions sur le site officiel</div>
   <div class="cond" style="top:1130px" data-g="5.2" data-fx="up">Offre soumise aux conditions en vigueur · parrain : client Monabanq majeur résidant en France · filleul : jamais client Monabanq · Lien de parrainage : je touche une prime.</div></div>
'''
