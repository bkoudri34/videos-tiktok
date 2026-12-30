import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
import json as _json, pathlib as _pl
# Style D2, décor plateau de quiz (papier rose abricot). Léa (P, voix Clémence) anime le quiz, Sam (M) réagit. S2 Hello bank, sources hellobank.fr/fr/conditions-reglementations/FGDR et page parrainage (30/12/2026).
NAME = 'qg_hellobank8'
TITLE = 'QG Hello bank S2 vrai ou faux plateau quiz'
LINES = [
 ("Parrainage Hello bank : une banque en ligne, c'est moins sûr ? Vrai ou faux ?", [("<em>Parrainage</em>", None), ("Hello bank :", None), ("banque en ligne,", None), ("moins <em>sûre</em> ?", None), ("Vrai ou faux&nbsp;?", None)]),
 ("Faux ! Hello bank est une marque de BNP Paribas.", [("<em>FAUX</em> !", None), ("Hello bank,", None), ("une marque de", None), ("BNP Paribas.", None)]),
 ("Elle adhère au F.G.D.R., le fonds qui protège les dépôts.", [("Elle <em>adhère</em>", None), ("au FGDR,", None), ("le fonds qui", None), ("protège les <em>dépôts</em>.", None)]),
 ("Ton réflexe : vérifie toujours que ta banque y adhère.", [("Ton <em>réflexe</em> :", None), ("vérifie toujours", None), ("que ta banque", None), ("y <em>adhère</em>.", None)]),
 ("Si tu veux ouvrir chez Hello bank, je peux te parrainer : écris-moi.", [("Si tu veux ouvrir", None), ("chez Hello bank,", None), ("je peux te <em>parrainer</em> :", None), ("<em>écris-moi</em>.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer : vingt euros par parrainage validé.", [("Une fois <em>client</em>,", None), ("toi aussi", None), ("tu pourras <em>parrainer</em>", None), ("par parrainage", None), ("<em>validé</em>.", None)]),
]
SPLITS = [(0.02, 4.3), (4.45, 7.6), (7.75, 10.6), (11.0, 13.9), (14.1, 17.2), (17.6, 21.8)]
GAP = 0.14
MINLEN = 0.9
TAIL = 0.6
DUO_LINES = [
 {'who': 'P', 'M': 'think', 'P': 'point', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'shock', 'P': 'talk', 'shot': 'P', 'lbl': False},
 {'who': 'P', 'M': 'think', 'P': 'talk', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'hip', 'shot': 'M', 'lbl': False},
 {'who': 'P', 'M': 'think', 'P': 'point', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'shock', 'P': 'talk', 'shot': 'P', 'lbl': False},
]
JS = ('const CAM=0.3;const DUO=' + _json.dumps({'lines': DUO_LINES, 'bun': False, 'hat': 'cap', 'cap': '#c2410c', 'bow': '#7c3aed',
      'glasses': True, 'scarf': '#2563eb'}) + ';\n' + (_pl.Path(__file__).resolve().parent.parent / 'qg_duo2d.js').read_text())

CSS = '''
html,body,#stage{background:#fde2d3}
#bgtex{background:radial-gradient(circle,rgba(190,80,40,.16) 3px,transparent 3.5px) 0 0/52px 52px,#fde2d3}
#vig{background:radial-gradient(120% 90% at 50% 45%,rgba(0,0,0,0) 60%,rgba(120,40,10,.18) 100%)}
#sub{-webkit-text-stroke:14px #fde2d3;top:1372px;font-size:78px}
#sub i{text-transform:none}
.ment{position:absolute;left:150px;top:206px;width:760px;padding:9px 16px 11px;border-radius:16px;background:#111;border:3px solid #111;text-align:center;z-index:9;line-height:1.25;box-shadow:5px 6px 0 rgba(0,0,0,.25)}
.ment b{display:block;font:800 26px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 23px 'Inter',sans-serif;color:#ffe6d8;white-space:nowrap}
.hook{top:330px;left:70px;width:840px;font-size:86px}
.hook mark{display:inline-block;margin:6px 0;background:#ffd9a0}
.hook small{display:block;font:700 54px 'Comic Relief','Comic Sans MS',cursive;color:#1d7a4b;text-transform:none;margin-top:14px;transform:rotate(-2deg)}
.sand{position:absolute;left:465px;top:690px;width:150px;height:150px;font-size:96px;line-height:150px;text-align:center;border-radius:50%;background:#fff;border:6px solid #111;box-shadow:7px 8px 0 #111}
.pz{position:absolute;padding:10px 22px;border:5px solid #111;border-radius:18px;background:#fff;font:900 40px 'Inter',sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.pz b{display:inline-block;width:52px;height:52px;margin-right:12px;border-radius:50%;background:#7c3aed;color:#fff;text-align:center;line-height:52px;font-size:34px}
.small{position:absolute;font:700 40px 'Comic Relief','Comic Sans MS',cursive;color:#1d7a4b;white-space:nowrap}
.tl{position:absolute;left:70px;top:320px;width:840px;padding:18px 24px 16px;border:6px solid #111;border-radius:28px;background:#fff;box-shadow:9px 11px 0 #111}
.tl .h{font:900 30px 'Inter',sans-serif;letter-spacing:2px;margin-bottom:6px}
.tl .r{display:flex;align-items:center;margin:8px 0;font:800 32px/1.2 'Inter',sans-serif;white-space:nowrap}
.tl .r .n{flex:0 0 46px;height:46px;border-radius:50%;background:#111;color:#fff;text-align:center;line-height:46px;font-size:28px;margin-right:14px}
.tl .r .w{flex:1}
.tl .r .d{padding:4px 14px;border-radius:12px;background:#ffd9a0;border:3px solid #111;font:900 30px 'Inter',sans-serif}
.tl .r.on .n{background:#7c3aed}
.tl .src{margin-top:8px;font:600 21px 'Inter',sans-serif;color:#666}
.stamp{position:absolute;padding:8px 20px;border:5px solid #1d7a4b;border-radius:14px;color:#1d7a4b;background:rgba(255,255,255,.92);font:900 31px 'Inter',sans-serif;white-space:nowrap;transform:rotate(-3deg)}
.cmt{position:absolute;left:90px;top:340px;width:800px;padding:20px 26px;border:6px solid #111;border-radius:30px;background:#ffd9a0;box-shadow:9px 11px 0 #111;font:900 46px/1.2 'Inter',sans-serif;color:#111;text-align:center}
.chat{position:absolute;left:110px;top:330px;width:780px;padding:18px 22px 16px;border:6px solid #111;border-radius:34px;background:#fff;box-shadow:9px 11px 0 #111}
.chat .hd{font:800 24px 'Inter',sans-serif;color:#777;letter-spacing:2px;text-align:center;padding-bottom:8px;border-bottom:2px solid #eee}
.chat .m{margin:12px 0 0 auto;width:max-content;padding:10px 24px;border-radius:28px 28px 8px 28px;background:#7c3aed;color:#fff;font:900 40px 'Inter',sans-serif}
.chat .y{margin:12px auto 0 0;width:max-content;padding:10px 24px;border-radius:28px 28px 28px 8px;background:#f1ece8;color:#111;font:800 38px 'Inter',sans-serif}
'''

COND = ('Offre avant le 11/01/2027 à 15 h · conditions lues le 30/12/2026 sur hellobank.fr · exemple dessiné')

BODY = duo2d_body("SAM", "LÉA") + '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0"><div class="hook" style="font-size:62px;top:300px">Parrainage<br><mark>Hello bank</mark></div>
   <div class="cmt" style="top:540px;font-size:54px">🎤 QUIZ<br>Banque en ligne :<br>moins sûre ?</div>
   <div class="pz" style="left:120px;top:960px" data-g="0.4" data-fx="pop"><b>✓</b>VRAI</div>
   <div class="pz" style="left:600px;top:960px" data-g="0.4" data-fx="pop"><b>✗</b>FAUX</div></div>
  <div class="scene" data-s="1" data-in="pop">
   <div class="stamp" style="left:220px;top:360px;font-size:90px;padding:14px 40px" data-g="1.0" data-fx="stamp">FAUX !</div>
   <div class="tl" style="top:560px"><div class="h">LA MARQUE</div>
    <div class="r on" data-g="1.1" data-fx="pop"><div class="n">1</div><div class="w">Hello bank = marque de BNP Paribas</div></div>
    <div class="src">hellobank.fr · lu le 30/12/2026</div></div></div>
  <div class="scene" data-s="2" data-in="pop">
   <div class="tl" style="top:340px"><div class="h">LA PROTECTION DES DÉPÔTS</div>
    <div class="r on" data-g="2.0" data-fx="pop"><div class="n">1</div><div class="w">adhère au FGDR</div></div>
    <div class="r" data-g="2.1" data-fx="pop"><div class="n">2</div><div class="w">le fonds qui protège les dépôts</div></div>
    <div class="src">hellobank.fr · lu le 30/12/2026</div></div>
   <div class="stamp" style="left:200px;top:700px;font-size:44px" data-g="2.3" data-fx="stamp">✓ ADHÉRENTE AU FGDR</div></div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="cmt" style="top:340px;font-size:54px" data-g="3.0" data-fx="pop">🔎 TON RÉFLEXE<br>Vérifie que ta banque<br>adhère au FGDR</div></div>
  <div class="scene" data-s="4" data-in="pop" style="z-index:7">
   <div class="chat" style="top:330px"><div class="hd">message privé</div>
    <div class="m" data-g="4.0" data-fx="pop">Tu peux me parrainer ?</div>
    <div class="y" data-g="4.2" data-fx="pop">Oui, écris-moi 🤝</div></div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="tl" style="top:340px"><div class="h">ET UNE FOIS CLIENT</div>
    <div class="r on" data-g="5.0" data-fx="pop"><div class="n">1</div><div class="w">toi aussi, tu pourras parrainer</div></div>
    <div class="r" data-g="5.2" data-fx="pop"><div class="n">2</div><div class="w">par parrainage validé</div></div>
    <div class="src">hellobank.fr · lu le 30/12/2026</div></div>
   <div class="small" style="left:60px;top:1560px;width:960px;white-space:normal;font:700 34px/1.3 Inter;color:#111;text-align:center" data-g="5.3" data-fx="fade">''' + COND + '''</div></div>
'''
