import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
import json as _json, pathlib as _pl
# Vidéo QG du 14/12/2026 : BoursoBank, scénario S9 « Cadeau de Noël » (modèle de Badr du 12/12). Style D2, décor « café » (papier latte, tasses).
# Sacha (M, sans chapeau, nœud papillon bleu) n'a pas le budget pour le cadeau de Noël de son père ; Lola (P, lunettes + écharpe orange) lui parle du parrainage.
# Voix : Leo (xai) pour Sacha, Isabelle (speechify) pour Lola.
# Sources : https://www.boursobank.com/bon-plan/parrainage-boursobank (14/12/2026 : « jusqu'à 300 € », offre du 11/12 15 h au 15/12/2026 14 h) ; prime parrain 150 € : appli de Badr (12/12). Montants à l'oral seulement.
NAME = 'qg_boursorama10'
TITLE = 'QG BoursoBank S9 cadeau de Noel cafe'
LINES = [
 ("Parrainage BoursoBank. Imagine : Noël approche, et je n'ai pas le budget pour le cadeau de mon père.", [("<em>Parrainage</em>", None), ("BoursoBank.", None), ("<i>Imagine :</i>", None), ("Noël approche,", None), ("pas le <em>budget</em>", None), ("pour le cadeau", None), ("de mon père.", None)]),
 ("T'as vu le parrainage BoursoBank ?", [("T'as vu", None), ("le <em>parrainage</em>", None), ("BoursoBank&nbsp;?", None)]),
 ("Jusqu'à trois cents euros de prime de bienvenue, versée par étapes, si tu remplis les conditions. Offre jusqu'au quinze décembre, quatorze heures.",
  [("Une <em>prime</em> de bienvenue,", None), ("versée <em>par étapes</em>,", None), ("si tu remplis", None), ("les <em>conditions</em>.", None), ("Offre jusqu'au", None), ("<em>15 décembre</em>,", None), ("14 h.", None)]),
 ("Et une fois client, tu parraines tes amis : cent cinquante euros par ami qui remplit les conditions.",
  [("Et une fois <em>client</em>,", None), ("tu <em>parraines</em>", None), ("tes amis,", None), ("par ami qui", None), ("remplit les <em>conditions</em>.", None)]),
 ("Tu veux ouvrir chez BoursoBank ? Je peux te parrainer : écris-moi.",
  [("Tu veux ouvrir", None), ("chez BoursoBank&nbsp;?", None), ("Je peux", None), ("te <em>parrainer</em> :", None), ("<em>écris-moi</em>.", None)]),
]
SPLITS = [(0.02, 5.66), (6.51, 7.89), (8.27, 15.25), (15.76, 19.88), (20.61, 23.24)]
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
JS = ('const CAM=0.3;const DUO=' + _json.dumps({'lines': DUO_LINES, 'bun': False, 'hat': 'none', 'cap': '#c0392b', 'bow': '#2563eb',
      'glasses': True, 'scarf': '#e8742a'}) + ';\n' + (_pl.Path(__file__).resolve().parent.parent / 'qg_duo2d.js').read_text())

CSS = '''
html,body,#stage{background:#f3e6d3}
#bgtex{background:radial-gradient(circle,rgba(120,80,40,.16) 3px,transparent 3.5px) 0 0/52px 52px,#f3e6d3}
#vig{background:radial-gradient(120% 90% at 50% 45%,rgba(0,0,0,0) 60%,rgba(90,50,20,.16) 100%)}
#sub{-webkit-text-stroke:14px #f3e6d3;top:1372px;font-size:78px}
#sub i{text-transform:none}
.ment{position:absolute;left:150px;top:206px;width:760px;padding:9px 16px 11px;border-radius:16px;background:#111;border:3px solid #111;text-align:center;z-index:9;line-height:1.25;box-shadow:5px 6px 0 rgba(0,0,0,.25)}
.ment b{display:block;font:800 26px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 23px 'Inter',sans-serif;color:#ffe3c4;white-space:nowrap}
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

COND = ('<b>Offre soumise à conditions.</b> Parrainage BoursoBank : offre du 11/12 au 15/12/2026, 14 h, conditions lues le 14/12/2026 sur boursobank.com. '
        'Histoire inventée, personnages dessinés. <b>Lien de parrainage : je touche une prime.</b>')

BODY = duo2d_body("SACHA", "LOLA") + '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0"><div class="hook" style="font-size:64px;top:312px">Parrainage<br><mark>BoursoBank</mark></div>
   <div class="cmt" style="top:560px;font-size:46px" data-g="0.0" data-fx="pop">☕ AU CAFÉ<br>PAS LE BUDGET ?</div>
   <div class="stamp" style="left:250px;top:478px;font-size:30px" data-g="0.1" data-fx="stamp">IMAGINE · HISTOIRE INVENTÉE</div></div>
  <div class="scene" data-s="1" data-in="pop">
   <div class="chat" style="top:330px"><div class="hd">LOLA ☕</div>
    <div class="m" data-g="1.0" data-fx="pop">T'as vu</div>
    <div class="m" data-g="1.1" data-fx="pop">le parrainage</div>
    <div class="m" data-g="1.2" data-fx="pop">BoursoBank ?</div></div></div>
  <div class="scene" data-s="2" data-in="pop">
   <div class="tl" style="top:320px"><div class="h">LE PRINCIPE</div>
    <div class="r on" data-g="2.0" data-fx="pop"><div class="n">1</div><div class="w">prime de bienvenue, 1er compte</div></div>
    <div class="r" data-g="2.4" data-fx="pop"><div class="n">2</div><div class="w">versée par étapes, sur plusieurs semaines</div></div>
    <div class="r" data-g="2.9" data-fx="pop"><div class="n">3</div><div class="w">si tu remplis les conditions</div></div>
    <div class="src">boursobank.com · lu le 14/12/2026</div></div>
   <div class="stamp" style="left:150px;top:600px;font-size:38px" data-g="3.6" data-fx="stamp">⏳ JUSQU'AU 15 DÉCEMBRE · 14 H</div></div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="tl" style="top:320px"><div class="h">ET UNE FOIS CLIENT</div>
    <div class="r on" data-g="3.0" data-fx="pop"><div class="n">1</div><div class="w">tu peux parrainer tes amis</div></div>
    <div class="r" data-g="3.5" data-fx="pop"><div class="n">2</div><div class="w">une récompense par ami</div></div>
    <div class="r" data-g="4.0" data-fx="pop"><div class="n">3</div><div class="w">s'il remplit les conditions</div></div>
    <div class="src">source : appli BoursoBank, lue le 12/12/2026</div></div></div>
  <div class="scene" data-s="4" data-in="pop" style="z-index:7">
   <div class="chat" style="top:300px" data-g="4.0" data-fx="up"><div class="hd">message privé</div>
    <div class="m">Tu peux me parrainer ?</div>
    <div class="y" data-g="4.3" data-fx="pop">Oui, écris-moi 🤝</div></div>
   <div class="small" style="left:60px;top:570px;width:860px;white-space:normal;font:600 34px/1.3 Inter;color:#222" data-g="4.1" data-fx="fade">''' + COND + '''</div></div>
'''
