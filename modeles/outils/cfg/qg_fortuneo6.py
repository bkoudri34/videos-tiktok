import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
import json as _json, pathlib as _pl
# Vidéo QG du 11/12/2026 : Fortuneo, format F14 « Pourquoi la banque te paie » (1er F14 depuis le 05/12).
# Style D2 « Duo dessiné » (personnages blancs au trait), variante « papier rose poudré à pois » : le connaisseur (M) en casquette
# turquoise + nœud papillon orange, la curieuse (P) avec chignon et lunettes (sans écharpe).
# Source : https://www.fortuneo.fr/parrainage (consultée le 11/12/2026) : Fosfo CB Mastercard, 90 € parrain / 90 € filleul, offre du
# 01/12/2026 au 31/12/2026, sous conditions (versement initial de 300 € dans les 6 jours, compte gardé 1 an, parrain : 10 filleuls/an).
# Montant dit à l'oral seulement (« jusqu'à », « si tu remplis les conditions »), AUCUN montant écrit. Aucun chiffre de coût de pub.
# Voix : M = Mathieu (inworld), P = Eve (xai, speed 1.1), une synthèse par réplique, atempo 1.03.
NAME = 'qg_fortuneo6'
TITLE = 'QG Fortuneo F14 pourquoi la banque te paie'
LINES = [
 ("Parrainage Fortuneo : pourquoi la banque te paie pour ouvrir un compte ?",
  [("<em>Parrainage Fortuneo</em> :", None), ("pourquoi la banque", None), ("<i>te paie</i>", None), ("pour ouvrir un compte&nbsp;?", None)]),
 ("Une arnaque ? Non. Elle paie très cher sa pub : télé, affiches, influenceurs.",
  [("Une <i>arnaque</i> ?", None), ("<em>Non.</em>", None), ("Elle paie très cher sa pub :", None), ("télé,", None), ("affiches,", None), ("influenceurs.", None)]),
 ("Avec le parrainage, elle te verse une partie de ce budget, à toi et à ton parrain, pour que tu restes client.",
  [("Avec le <em>parrainage</em>,", None), ("elle te verse", None), ("une partie de ce budget,", None), ("à <em>toi</em> et à ton parrain,", None), ("pour que tu restes client.", None)]),
 ("Fortuneo, jusqu'au trente et un décembre : jusqu'à 90 € avec la carte Fosfo, si tu remplis les conditions.",
  [("<em>Fortuneo</em>,", None), ("jusqu'au <em>31 décembre</em> :", None), ("une <em>prime</em> avec la carte Fosfo,", None), ("si tu remplis", None), ("les <em>conditions</em>.", None)]),
 ("Tu le savais ? Dis-le en commentaire.",
  [("Tu le savais&nbsp;?", None), ("Dis-le en", None), ("<em>commentaire</em>.", None)]),
 ("Si tu veux que je te parraine, écris-moi en message privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi", None), ("en <em>privé</em>.", None)]),
]
SPLITS = [(0.3, 3.626), (4.226, 9.05), (9.65, 15.136), (15.736, 22.095), (22.695, 24.572), (25.172, 27.983)]
GAP = 0.14
MINLEN = 0.9
TAIL = 0.9
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'talk', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'think', 'shot': 'M', 'lbl': False},
 {'who': 'M', 'M': 'point', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'hip', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'shock', 'shot': 'P', 'lbl': False},
 {'who': 'M', 'M': 'hip', 'P': 'idle', 'shot': 'wide', 'lbl': False},
]
JS = ('const CAM=0.3;const DUO=' + _json.dumps({'lines': DUO_LINES, 'bun': True, 'hat': 'cap', 'cap': '#17a2a4', 'bow': '#f08a24',
      'glasses': True, 'scarf': None}) + ';\n' + (_pl.Path(__file__).resolve().parent.parent / 'qg_duo2d.js').read_text())

CSS = '''
html,body,#stage{background:#fde9ee}
#bgtex{background:radial-gradient(circle,rgba(214,69,110,.20) 3px,transparent 3.5px) 0 0/52px 52px,#fde9ee}
#vig{background:radial-gradient(120% 90% at 50% 45%,rgba(0,0,0,0) 60%,rgba(120,20,50,.14) 100%)}
#sub{-webkit-text-stroke:14px #fde9ee;top:1372px;font-size:78px}
#sub i{text-transform:none}
.ment{position:absolute;left:150px;top:206px;width:760px;padding:9px 16px 11px;border-radius:16px;background:#111;border:3px solid #111;text-align:center;z-index:9;line-height:1.25;box-shadow:5px 6px 0 rgba(0,0,0,.25)}
.ment b{display:block;font:800 26px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 23px 'Inter',sans-serif;color:#ffd1dc;white-space:nowrap}
.hook{top:330px;left:70px;width:840px;font-size:86px}
.hook mark{display:inline-block;margin:6px 0;background:#ffe08a}
.hook small{display:block;font:700 54px 'Comic Relief','Comic Sans MS',cursive;color:#0f8b8d;text-transform:none;margin-top:14px;transform:rotate(-2deg)}
.sand{position:absolute;left:465px;top:690px;width:150px;height:150px;font-size:96px;line-height:150px;text-align:center;border-radius:50%;background:#fff;border:6px solid #111;box-shadow:7px 8px 0 #111}
.pz{position:absolute;padding:10px 22px;border:5px solid #111;border-radius:18px;background:#fff;font:900 40px 'Inter',sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.pz b{display:inline-block;width:52px;height:52px;margin-right:12px;border-radius:50%;background:#d6456e;color:#fff;text-align:center;line-height:52px;font-size:34px}
.small{position:absolute;font:700 40px 'Comic Relief','Comic Sans MS',cursive;color:#0f8b8d;white-space:nowrap}
.tl{position:absolute;left:70px;top:320px;width:840px;padding:18px 24px 16px;border:6px solid #111;border-radius:28px;background:#fff;box-shadow:9px 11px 0 #111}
.tl .h{font:900 30px 'Inter',sans-serif;letter-spacing:2px;margin-bottom:6px}
.tl .r{display:flex;align-items:center;margin:8px 0;font:800 32px/1.2 'Inter',sans-serif;white-space:nowrap}
.tl .r .n{flex:0 0 46px;height:46px;border-radius:50%;background:#111;color:#fff;text-align:center;line-height:46px;font-size:28px;margin-right:14px}
.tl .r .w{flex:1}
.tl .r .d{padding:4px 14px;border-radius:12px;background:#ffe08a;border:3px solid #111;font:900 30px 'Inter',sans-serif}
.tl .r.on .n{background:#d6456e}
.tl .src{margin-top:8px;font:600 21px 'Inter',sans-serif;color:#666}
.stamp{position:absolute;padding:8px 20px;border:5px solid #0f8b8d;border-radius:14px;color:#0f8b8d;background:rgba(255,255,255,.92);font:900 31px 'Inter',sans-serif;white-space:nowrap;transform:rotate(-3deg)}
.cmt{position:absolute;left:90px;top:340px;width:800px;padding:20px 26px;border:6px solid #111;border-radius:30px;background:#ffe08a;box-shadow:9px 11px 0 #111;font:900 46px/1.2 'Inter',sans-serif;color:#111;text-align:center}
.chat{position:absolute;left:110px;top:330px;width:780px;padding:18px 22px 16px;border:6px solid #111;border-radius:34px;background:#fff;box-shadow:9px 11px 0 #111}
.chat .hd{font:800 24px 'Inter',sans-serif;color:#777;letter-spacing:2px;text-align:center;padding-bottom:8px;border-bottom:2px solid #eee}
.chat .m{margin:12px 0 0 auto;width:max-content;padding:10px 24px;border-radius:28px 28px 8px 28px;background:#d6456e;color:#fff;font:900 40px 'Inter',sans-serif}
.chat .y{margin:12px auto 0 0;width:max-content;padding:10px 24px;border-radius:28px 28px 28px 8px;background:#f1ece8;color:#111;font:800 38px 'Inter',sans-serif}
'''


COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage Fortuneo : offre du 01/12 au 31/12/2026, conditions lues le 11/12/2026 sur fortuneo.fr ; '
        'prime si l\'ami remplit toutes les conditions. <b>Lien de parrainage : je touche une prime.</b>')

BODY = duo2d_body("LE CONNAISSEUR", "LA CURIEUSE") + '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0"><div class="hook" style="font-size:64px;top:312px">Parrainage<br><mark>Fortuneo</mark></div>
   <div class="cmt" style="top:610px;font-size:50px" data-g="0.1" data-fx="pop">POURQUOI LA BANQUE<br>TE PAIE ?</div></div>
  <div class="scene" data-s="1" data-in="pop">
   <div class="tag red" style="left:150px;top:330px;font-size:60px" data-g="1.0" data-fx="stamp">UNE ARNAQUE ? NON</div>
   <div class="pz" style="left:70px;top:450px" data-g="1.3" data-fx="pop"><b>1</b>📺 télé</div>
   <div class="pz" style="left:70px;top:560px" data-g="1.4" data-fx="pop"><b>2</b>🪧 affiches</div>
   <div class="pz" style="left:70px;top:670px" data-g="1.5" data-fx="pop"><b>3</b>📱 influenceurs</div>
   <div class="small" style="left:560px;top:520px;font-size:46px;transform:rotate(-4deg)" data-g="1.2" data-fx="fade">la pub<br>coûte cher</div></div>
  <div class="scene" data-s="2" data-in="pop">
   <div class="tl" style="top:330px"><div class="h">LE BUDGET PUB DEVIENT…</div>
    <div class="r on" data-g="2.0" data-fx="pop"><div class="n">1</div><div class="w">une prime de bienvenue</div></div>
    <div class="r" data-g="2.2" data-fx="pop"><div class="n">2</div><div class="w">pour le filleul</div></div>
    <div class="r" data-g="2.3" data-fx="pop"><div class="n">3</div><div class="w">et pour le parrain</div></div>
    <div class="src">et la banque espère que tu restes client</div></div>
   <div class="stamp" style="left:190px;top:700px" data-g="2.4" data-fx="stamp">GAGNANT-GAGNANT</div></div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="tl" style="top:320px"><div class="h">OFFRE FORTUNEO · CARTE FOSFO</div>
    <div class="r on" data-g="3.2" data-fx="pop"><div class="n">1</div><div class="w">ouvrir un compte avec la carte</div></div>
    <div class="r" data-g="3.3" data-fx="pop"><div class="n">2</div><div class="w">saisir le code parrain</div></div>
    <div class="r" data-g="3.4" data-fx="pop"><div class="n">3</div><div class="w">remplir les conditions</div></div>
    <div class="src">prime si conditions remplies · fortuneo.fr, 11/12/2026</div></div>
   <div class="stamp" style="left:150px;top:625px;font-size:38px" data-g="3.1" data-fx="stamp">⏳ OFFRE JUSQU'AU 31 DÉCEMBRE</div></div>
  <div class="scene" data-s="4" data-in="pop" style="z-index:7">
   <div class="cmt" data-g="4.0" data-fx="up">💬 Tu savais que la banque paie pour ça ?<br><u>Dis-le en commentaire</u></div></div>
  <div class="scene" data-s="5" data-in="pop" style="z-index:7">
   <div class="chat" style="top:300px" data-g="5.0" data-fx="up"><div class="hd">message privé</div>
    <div class="m">Tu peux me parrainer ?</div>
    <div class="y" data-g="5.2" data-fx="pop">Oui, écris-moi 🤝</div></div>
   <div class="small" style="left:60px;top:595px;width:860px;white-space:normal;font:600 28px/1.3 Inter;color:#333" data-g="5.1" data-fx="fade">''' + COND + '''</div></div>
'''
