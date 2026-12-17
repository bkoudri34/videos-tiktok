import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
import json as _json, pathlib as _pl
# Vidéo QG du 17/12/2026 : Fortuneo, scénario S7 « Réponse à une question » (Imagine : on peut être parrainé quand on est déjà client ?). Style D2, décor « salle d'attente » (papier lilas, chaises).
# Mathieu (M, casquette violette, chignon non) pose la question ; Eve (P, chignon + casquette, écharpe verte) répond d'après la FAQ officielle.
# Sources : https://www.fortuneo.fr/faq/quelles-conditions-dois-je-respecter-pour-beneficier-de-l-offre-de-parrainage (17/12/2026 : filleul jamais client) ; https://www.fortuneo.fr/parrainage et /parrainage/cartes-bancaires (17/12/2026 : prime parrain 90 € Fosfo / 150 € Gold). Montant à l'oral seul, une fois.
NAME = 'qg_fortuneo7'
TITLE = 'QG Fortuneo S7 deja client salle attente'
LINES = [
 ("Parrainage Fortuneo : tu es déjà client. Tu peux être parrainé ?", [("<em>Parrainage</em>", None), ("Fortuneo&nbsp;:", None), ("déjà <em>client</em>&nbsp;?", None), ("Parrainé&nbsp;?", None)]),
 ("Non. Le filleul ne doit jamais avoir eu de compte Fortuneo.", [("Non.", None), ("Le <em>filleul</em> ne doit", None), ("<em>jamais</em> avoir eu", None), ("de compte Fortuneo.", None)]),
 ("Vérifie avant : un compte existant, et c'est exclu.", [("<em>Vérifie</em> avant&nbsp;:", None), ("un compte existant,", None), ("c'est <em>exclu</em>.", None)]),
 ("Si tu veux ouvrir chez Fortuneo, je peux te parrainer : écris-moi.", [("Tu veux ouvrir", None), ("chez Fortuneo&nbsp;?", None), ("Je peux", None), ("te <em>parrainer</em> :", None), ("<em>écris-moi</em>.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer tes amis : jusqu'à cent cinquante euros par ami qui remplit les conditions.", [("Et une fois <em>client</em>,", None), ("toi aussi,", None), ("tu parraines", None), ("tes amis,", None), ("s'ils remplissent", None), ("les <em>conditions</em>.", None)]),
]
GAP = 0.14
MINLEN = 0.9
TAIL = 0.6
DUO_LINES = [
 {'who': 'M', 'M': 'shrug', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'shock', 'P': 'point', 'shot': 'P', 'lbl': False},
 {'who': 'P', 'M': 'think', 'P': 'talk', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'hip', 'shot': 'M', 'lbl': False},
 {'who': 'P', 'M': 'think', 'P': 'point', 'shot': 'wide', 'lbl': False},
]
JS = ('const CAM=0.3;const DUO=' + _json.dumps({'lines': DUO_LINES, 'bun': True, 'hat': 'cap', 'cap': '#e8742a', 'bow': '#2563eb',
      'glasses': True, 'scarf': '#f2c200'}) + ';\n' + (_pl.Path(__file__).resolve().parent.parent / 'qg_duo2d.js').read_text())

CSS = '''
html,body,#stage{background:#e9e3f5}
#bgtex{background:radial-gradient(circle,rgba(80,60,140,.15) 3px,transparent 3.5px) 0 0/52px 52px,#e9e3f5}
#vig{background:radial-gradient(120% 90% at 50% 45%,rgba(0,0,0,0) 60%,rgba(50,30,90,.16) 100%)}
#sub{-webkit-text-stroke:14px #e9e3f5;top:1372px;font-size:78px}
#sub i{text-transform:none}
.ment{position:absolute;left:150px;top:206px;width:760px;padding:9px 16px 11px;border-radius:16px;background:#111;border:3px solid #111;text-align:center;z-index:9;line-height:1.25;box-shadow:5px 6px 0 rgba(0,0,0,.25)}
.ment b{display:block;font:800 26px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 23px 'Inter',sans-serif;color:#e4daff;white-space:nowrap}
.hook{top:330px;left:70px;width:840px;font-size:86px}
.hook mark{display:inline-block;margin:6px 0;background:#ffe08a}
.hook small{display:block;font:700 54px 'Comic Relief','Comic Sans MS',cursive;color:#1d7a4b;text-transform:none;margin-top:14px;transform:rotate(-2deg)}
.sand{position:absolute;left:465px;top:690px;width:150px;height:150px;font-size:96px;line-height:150px;text-align:center;border-radius:50%;background:#fff;border:6px solid #111;box-shadow:7px 8px 0 #111}
.pz{position:absolute;padding:10px 22px;border:5px solid #111;border-radius:18px;background:#fff;font:900 40px 'Inter',sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.pz b{display:inline-block;width:52px;height:52px;margin-right:12px;border-radius:50%;background:#c0392b;color:#fff;text-align:center;line-height:52px;font-size:34px}
.small{position:absolute;font:700 40px 'Comic Relief','Comic Sans MS',cursive;color:#1d7a4b;white-space:nowrap}
.tl{position:absolute;left:70px;top:320px;width:840px;padding:18px 24px 16px;border:6px solid #111;border-radius:28px;background:#fff;box-shadow:9px 11px 0 #111}
.tl .h{font:900 30px 'Inter',sans-serif;letter-spacing:2px;margin-bottom:6px}
.tl .r{display:flex;align-items:center;margin:8px 0;font:800 32px/1.2 'Inter',sans-serif;white-space:nowrap}
.tl .r .n{flex:0 0 46px;height:46px;border-radius:50%;background:#111;color:#fff;text-align:center;line-height:46px;font-size:28px;margin-right:14px}
.tl .r .w{flex:1}
.tl .r .d{padding:4px 14px;border-radius:12px;background:#ffe08a;border:3px solid #111;font:900 30px 'Inter',sans-serif}
.tl .r.on .n{background:#c0392b}
.tl .src{margin-top:8px;font:600 21px 'Inter',sans-serif;color:#666}
.stamp{position:absolute;padding:8px 20px;border:5px solid #1d7a4b;border-radius:14px;color:#1d7a4b;background:rgba(255,255,255,.92);font:900 31px 'Inter',sans-serif;white-space:nowrap;transform:rotate(-3deg)}
.cmt{position:absolute;left:90px;top:340px;width:800px;padding:20px 26px;border:6px solid #111;border-radius:30px;background:#ffe08a;box-shadow:9px 11px 0 #111;font:900 46px/1.2 'Inter',sans-serif;color:#111;text-align:center}
.chat{position:absolute;left:110px;top:330px;width:780px;padding:18px 22px 16px;border:6px solid #111;border-radius:34px;background:#fff;box-shadow:9px 11px 0 #111}
.chat .hd{font:800 24px 'Inter',sans-serif;color:#777;letter-spacing:2px;text-align:center;padding-bottom:8px;border-bottom:2px solid #eee}
.chat .m{margin:12px 0 0 auto;width:max-content;padding:10px 24px;border-radius:28px 28px 8px 28px;background:#c0392b;color:#fff;font:900 40px 'Inter',sans-serif}
.chat .y{margin:12px auto 0 0;width:max-content;padding:10px 24px;border-radius:28px 28px 28px 8px;background:#f1ece8;color:#111;font:800 38px 'Inter',sans-serif}
'''

COND = ('<b>Offre soumise à conditions.</b> Parrainage Fortuneo : conditions lues le 17/12/2026 sur fortuneo.fr. '
        'Histoire inventée, personnages dessinés. <b>Lien de parrainage : je touche une prime.</b>')

BODY = duo2d_body("MATHIEU", "EVE") + '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0"><div class="hook" style="font-size:64px;top:312px">Parrainage<br><mark>Fortuneo</mark></div>
   <div class="cmt" style="top:560px;font-size:46px" data-g="0.0" data-fx="pop">🪑 SALLE D'ATTENTE<br>DÉJÀ CLIENT ?</div>
   <div class="stamp" style="left:250px;top:478px;font-size:30px" data-g="0.1" data-fx="stamp">IMAGINE · HISTOIRE INVENTÉE</div></div>
  <div class="scene" data-s="1" data-in="pop">
   <div class="chat" style="top:330px"><div class="hd">QUESTION DE MATHIEU</div>
    <div class="m" data-g="1.0" data-fx="pop">Déjà client</div>
    <div class="m" data-g="1.1" data-fx="pop">et parrainé ?</div>
    <div class="y" data-g="1.2" data-fx="pop">Non 🚫</div></div></div>
  <div class="scene" data-s="2" data-in="pop">
   <div class="tl" style="top:320px"><div class="h">AVANT D'OUVRIR</div>
    <div class="r on" data-g="2.0" data-fx="pop"><div class="n">1</div><div class="w">jamais eu de compte Fortuneo</div></div>
    <div class="r" data-g="2.4" data-fx="pop"><div class="n">2</div><div class="w">jamais eu de contrat Fortuneo</div></div>
    <div class="r" data-g="2.9" data-fx="pop"><div class="n">3</div><div class="w">sinon : exclu du parrainage</div></div>
    <div class="src">fortuneo.fr · FAQ lue le 17/12/2026</div></div></div>
  <div class="scene" data-s="3" data-in="pop" style="z-index:7">
   <div class="chat" style="top:300px" data-g="3.0" data-fx="up"><div class="hd">message privé</div>
    <div class="m">Tu peux me parrainer ?</div>
    <div class="y" data-g="3.3" data-fx="pop">Oui, écris-moi 🤝</div></div></div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="tl" style="top:320px"><div class="h">ET UNE FOIS CLIENT</div>
    <div class="r on" data-g="4.0" data-fx="pop"><div class="n">1</div><div class="w">tu peux parrainer tes amis</div></div>
    <div class="r" data-g="4.2" data-fx="pop"><div class="n">2</div><div class="w">un ami qui ouvre chez Fortuneo</div></div>
    <div class="r" data-g="4.4" data-fx="pop"><div class="n">3</div><div class="w">s'ils remplissent les conditions</div></div>
    <div class="src">source : fortuneo.fr · lu le 17/12/2026</div></div>
   <div class="small" style="left:60px;top:600px;width:860px;white-space:normal;font:600 30px/1.3 Inter;color:#222" data-g="4.5" data-fx="fade">''' + COND + '''</div></div>
'''
