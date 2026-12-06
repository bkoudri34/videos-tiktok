import sys, os, json, pathlib
sys.path.insert(0, os.path.dirname(__file__))
# Série « Jojo, 7 jours pour bien s'habiller » (demande de Badr du 06/12/2026) - Jour 1/7 « Le grand tri » (plan : veille/serie-jojo.md).
# Jojo ouvre son armoire : que des joggings gris. Conseil : garder ce qui va avec tout, la règle des 3 basiques (t-shirt blanc,
# jean droit, baskets blanches) ; l'avatar les porte. Récap des 3 étapes (l'appli, hzklink, HACOO846) et question « jogging ou jean ».
# « Hacoo » seulement à l'oral, sauf dans le code. Pas de panier ni de prix. Voix : Etienne (cartesia), vitesse 1.05.
OUT = pathlib.Path(__file__).resolve().parent.parent
NAME = 'jojo_j1'
TITLE = 'Jojo jour 1'
HEAD = '<script src="outils/vendor/three.min.js"></script>'
BASE = 'base_duo.css'
SFX = 'sfx_luxe_template.py'
ROOT = ':root{--bg:#1a1230}'
MINLEN = 1.2
GAP = 0.18
TAIL = 0.75
LINES = [
 ("Jour un. Avant d'ouvrir l'appli Hacou, Jojo ouvre son armoire.", [("<i>Jour 1</i>.", None), ("Avant d'ouvrir", None), ("<em>l'appli</em>,", None), ("Jojo ouvre", None), ("son <i>armoire</i>.", None)]),
 ("Résultat : sept joggings gris. Tous pareils. Même le chat ne fait plus la différence.", [("Résultat :", None), ("<em>7 joggings</em>", None), ("<em>gris</em>.", None), ("Tous pareils.", None), ("Même le chat", None), ("ne fait plus", None), ("la <i>différence</i>.", None)]),
 ("Le conseil du jour : on ne garde pas tout. On garde ce qui va avec tout.", [("Le <i>conseil</i>", None), ("<i>du jour</i> :", None), ("on ne garde", None), ("pas tout.", None), ("On garde", None), ("ce qui va", None), ("<em>avec tout</em>.", None)]),
 ("La règle des trois basiques : un t-shirt blanc, un jean droit, et des baskets blanches.", [("La règle", None), ("des <em>3 basiques</em> :", None), ("un <i>t-shirt blanc</i>,", None), ("un <i>jean droit</i>,", None), ("et des <i>baskets</i>", None), ("<i>blanches</i>.", None)]),
 ("Ces trois pièces vont ensemble, et avec presque tout le reste.", [("Ces 3 pièces", None), ("vont <em>ensemble</em>,", None), ("et avec presque", None), ("<i>tout le reste</i>.", None)]),
 ("Alors Jojo ouvre l'appli Hacou, pour trouver ses trois basiques.", [("Alors Jojo", None), ("ouvre <em>l'appli</em>,", None), ("pour trouver", None), ("ses <i>3 basiques</i>.", None)]),
 ("Rappel : installe l'appli Hacou, tape H Z K link dans la recherche, et mets le code promo Hacou huit cent quarante-six. Moins quatorze pour cent.", [("<i>Rappel</i> :", None), ("installe <em>l'appli</em>,", None), ("tape <em>hzklink</em>", None), ("dans la recherche,", None), ("et mets", None), ("le code promo", None), ("<em>HACOO846</em>.", None), ("<i>-14 %</i>.", None)]),
 ("Et toi, tu garderais quoi : le jogging, ou le jean ?", [("Et toi,", None), ("tu garderais quoi :", None), ("le <em>jogging</em>,", None), ("ou le <i>jean</i> ?", None)]),
]
SPLITS = [(0.2, 4.159), (4.459, 8.967), (9.267, 12.948), (13.248, 18.145), (18.445, 21.791), (22.091, 25.8), (26.1, 34.557), (34.857, 37.689)]
GLOW_LINES = [
 {'shot': 'close', 'J': 'sad', 'A': None},
 {'shot': 'wide', 'J': 'shrug', 'A': None},
 {'shot': 'mid', 'J': 'think', 'A': None},
 {'shot': 'duo', 'J': 'talk', 'A': 'hand'},
 {'shot': 'avatar', 'J': 'think', 'A': 'cool'},
 {'shot': 'desk', 'J': 'talk', 'A': None},
 {'shot': 'mid', 'J': 'point', 'A': None},
 {'shot': 'duo', 'J': 'shrug', 'A': 'wave'},
]
# Jour 1 : Jojo en tenue par défaut (jogging, casque, boutons, cheveux en bataille) ; l'avatar porte les 3 basiques.
GLOW_J = {}
GLOW_A = {'suit': False, 'hood': False, 'top': 0xf2f2ee, 'bottom': 0x2f4b7c, 'shoe': 0xf4f4f4}
JS = 'const CAM=0.25;const GLOW=' + json.dumps({'lines': GLOW_LINES, 'J': GLOW_J, 'A': GLOW_A}) + ';\n' + (OUT / 'glow3d.js').read_text()

CSS = '''
#sub{top:1150px}
.hook{top:215px;font-size:78px}
.hook em{background:#7c3aed}
.chip{position:absolute;left:0;width:1080px;text-align:center}
.chip span{display:inline-block;padding:8px 26px;border-radius:30px;background:rgba(10,8,20,.75);border:3px solid rgba(255,255,255,.25);font:800 34px Inter,'Arial Black',sans-serif;letter-spacing:2px;color:#fff;white-space:nowrap}
.scrim{position:absolute;inset:0;background:rgba(14,8,28,.62)}
.win{position:absolute;left:90px;top:250px;width:900px;background:#f6f3ff;border-radius:30px;box-shadow:0 18px 0 rgba(0,0,0,.35),0 30px 80px rgba(0,0,0,.6);overflow:hidden;color:#111}
.win .bar{height:64px;background:#2a2140;display:flex;align-items:center;padding:0 24px;gap:14px}
.win .bar i{display:block;width:20px;height:20px;border-radius:50%;background:#ff5f57}
.win .bar i:nth-child(2){background:#febc2e}.win .bar i:nth-child(3){background:#28c840}
.win .q{margin:34px 34px 10px;height:110px;border:5px solid #2a2140;border-radius:60px;display:flex;align-items:center;padding:0 34px;gap:22px;font:800 50px Inter,'Arial Black',sans-serif;white-space:nowrap;background:#fff}
.win .r{margin:20px 34px;height:30px;border-radius:15px;background:#ddd6f3}
.win .r.s{width:60%}
.step{position:absolute;left:0;top:220px;width:1080px;text-align:center}
.step .n{display:inline-flex;align-items:center;justify-content:center;width:120px;height:120px;border-radius:50%;background:#ffd23f;color:#111;font:900 76px Inter,'Arial Black',sans-serif;box-shadow:0 10px 0 rgba(0,0,0,.35)}
.step .h{margin-top:18px;font:900 70px Inter,'Arial Black',sans-serif;text-transform:uppercase;color:#fff;-webkit-text-stroke:10px #000;paint-order:stroke fill}
.ph{position:absolute;left:250px;top:560px;width:580px;height:500px;border-radius:50px;background:#fff;border:10px solid #111;box-shadow:0 18px 0 rgba(0,0,0,.4);padding:36px 34px;color:#111;text-align:center}
.ph .app{width:170px;height:170px;margin:6px auto 0;border-radius:40px;background:linear-gradient(135deg,#ff7a59,#ff3d7f);display:flex;align-items:center;justify-content:center}
.ph .lb{margin-top:14px;font:800 36px Inter,'Arial Black',sans-serif}
.ph .btn{margin:26px auto 0;width:360px;padding:20px 0;border-radius:44px;background:#2563eb;color:#fff;font:900 42px Inter,'Arial Black',sans-serif}
.ph .ok{margin-top:18px;font:900 40px Inter,'Arial Black',sans-serif;color:#16a34a}
.ph .sb{height:110px;border:5px solid #111;border-radius:60px;display:flex;align-items:center;padding:0 30px;gap:20px;font:900 56px Inter,'Arial Black',sans-serif;white-space:nowrap;text-align:left}
.ph .res{margin-top:24px;display:flex;align-items:center;gap:20px;padding:18px 22px;border-radius:24px;background:#f1effa;text-align:left;font:800 38px Inter,'Arial Black',sans-serif}
.ph .res .av{width:80px;height:80px;border-radius:50%;background:linear-gradient(135deg,#7c3aed,#ff3d7f)}
.ph .res small{display:block;font:700 26px Inter,sans-serif;color:#6b7280}
.ph .lab{text-align:left;font:900 32px Inter,'Arial Black',sans-serif;letter-spacing:2px;color:#444}
.ph .f{margin-top:14px;height:120px;border:6px solid #111;border-radius:24px;display:flex;align-items:center;padding:0 26px;font:900 72px 'Arial Black',Inter,sans-serif;letter-spacing:2px;text-align:left}
.ph .ap{margin-top:20px;display:inline-block;padding:16px 40px;border-radius:40px;background:#111;color:#fff;font:900 38px Inter,'Arial Black',sans-serif}
.choices{position:absolute;left:0;top:210px;width:1080px;display:flex;justify-content:center;align-items:center;gap:26px}
.choice{width:330px;padding:26px 0 22px;border-radius:30px;background:#fff;color:#111;text-align:center;box-shadow:0 14px 0 rgba(0,0,0,.35);border:7px solid #111}
.choice .t{font:900 46px Inter,'Arial Black',sans-serif}
.choice.a{background:#c7f9cc}.choice.b{background:#ffd6e8}
.ou{width:96px;height:96px;border-radius:50%;background:#111;color:#fff;display:flex;align-items:center;justify-content:center;font:900 40px Inter,sans-serif;border:5px solid #fff}
.endcode{position:absolute;left:0;top:1440px;width:1080px;text-align:center}
.endcode span{display:inline-block;padding:12px 34px;border-radius:24px;background:#ffd23f;color:#111;border:6px solid #111;font:900 46px 'Arial Black',Inter,sans-serif;letter-spacing:1px;box-shadow:0 10px 0 rgba(0,0,0,.35);white-space:nowrap}

.day{position:absolute;left:0;top:190px;width:1080px;text-align:center}
.day span{display:inline-block;padding:10px 34px;border-radius:40px;background:#ffd23f;color:#111;border:6px solid #111;font:900 58px 'Arial Black',Inter,sans-serif;letter-spacing:2px;box-shadow:0 10px 0 rgba(0,0,0,.35)}
.hook.t{top:315px;font-size:96px}
.card{position:absolute;left:140px;top:230px;width:800px;padding:26px 30px 30px;border-radius:34px;background:#fff;color:#111;border:7px solid #111;box-shadow:0 16px 0 rgba(0,0,0,.35);text-align:center}
.card .tt{font:900 40px Inter,'Arial Black',sans-serif;letter-spacing:2px;color:#555}
.card .big{margin-top:8px;font:900 64px/1.08 Inter,'Arial Black',sans-serif;text-transform:uppercase}
.card .big em{font-style:normal;background:#7c3aed;color:#fff;padding:0 12px;border-radius:12px}
.rack{margin-top:14px;display:flex;justify-content:center;gap:6px}
.stamp{position:absolute;left:-26px;top:-26px;transform:rotate(-8deg);padding:6px 18px;border-radius:14px;background:#e5322d;color:#fff;font:900 32px Inter,'Arial Black',sans-serif;border:5px solid #111}
.basics{position:absolute;left:0;top:215px;width:1080px;display:flex;justify-content:center;gap:22px}
.bk{width:290px;padding:18px 0 16px;border-radius:28px;background:#fff;color:#111;border:7px solid #111;box-shadow:0 12px 0 rgba(0,0,0,.35);text-align:center}
.bk .t{margin-top:6px;font:900 34px/1.05 Inter,'Arial Black',sans-serif}
.recap{position:absolute;left:110px;top:230px;width:860px;padding:26px 30px 14px;border-radius:36px;background:#fff;color:#111;border:8px solid #111;box-shadow:0 18px 0 rgba(0,0,0,.4)}
.recap .tt{text-align:center;font:900 44px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#7c3aed;margin-bottom:6px}
.recap .row{display:flex;align-items:center;gap:26px;padding:16px 0;border-top:4px solid #eee}
.recap .n{flex:none;width:96px;height:96px;border-radius:50%;background:#ffd23f;border:5px solid #111;display:flex;align-items:center;justify-content:center;font:900 58px Inter,'Arial Black',sans-serif}
.recap .x{font:900 46px/1.1 Inter,'Arial Black',sans-serif}
.recap .x b{font-family:'Arial Black',Inter,sans-serif;background:#111;color:#fff;padding:0 12px;border-radius:10px}
.recap .x small{display:block;font:800 30px Inter,sans-serif;color:#6b7280}
'''

ICON_BAG = '<svg width="110" height="110" viewBox="0 0 100 100"><path d="M22 34 H78 L72 88 H28 Z" fill="#fff"/><path d="M36 34 V26 Q36 14 50 14 Q64 14 64 26 V34" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>'
ICON_SHIRT = '<svg width="140" height="120" viewBox="0 0 140 120"><path d="M40 12 L58 4 Q70 18 82 4 L100 12 L128 38 L110 56 L100 46 L100 116 L40 116 L40 46 L30 56 L12 38 Z" fill="#fff" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M70 22 V112" stroke="#111" stroke-width="4"/><circle cx="70" cy="44" r="4" fill="#111"/><circle cx="70" cy="66" r="4" fill="#111"/><circle cx="70" cy="88" r="4" fill="#111"/></svg>'
ICON_COAT = '<svg width="140" height="120" viewBox="0 0 140 120"><path d="M42 8 L60 4 L70 24 L80 4 L98 8 L126 40 L110 58 L102 50 L104 118 L36 118 L38 50 L30 58 L14 40 Z" fill="#8b5e3c" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M70 24 L70 118" stroke="#111" stroke-width="4"/><path d="M50 70 H62 M78 70 H90" stroke="#111" stroke-width="5" stroke-linecap="round"/></svg>'
LOUPE = '<svg width="56" height="56" viewBox="0 0 50 50"><circle cx="21" cy="21" r="13" fill="none" stroke="#111" stroke-width="6"/><path d="M31 31 L44 44" stroke="#111" stroke-width="7" stroke-linecap="round"/></svg>'

PANTS = '<svg width="120" height="120" viewBox="0 0 60 100"><path d="M10 4 H50 L54 96 H36 L30 36 L24 96 H6 Z" fill="#8c8f98" stroke="#111" stroke-width="4" stroke-linejoin="round"/><path d="M8 88 H24 M36 88 H52" stroke="#111" stroke-width="4"/></svg>'
TEE = '<svg width="150" height="130" viewBox="0 0 140 120"><path d="M42 10 L58 4 Q70 16 82 4 L98 10 L128 36 L110 54 L100 46 L100 116 L40 116 L40 46 L30 54 L12 36 Z" fill="#fff" stroke="#111" stroke-width="6" stroke-linejoin="round"/></svg>'
JEAN = '<svg width="120" height="120" viewBox="0 0 60 100"><path d="M10 4 H50 L54 96 H36 L30 36 L24 96 H6 Z" fill="#2f4b7c" stroke="#111" stroke-width="4" stroke-linejoin="round"/><path d="M10 12 H50 M18 12 Q18 24 10 26 M42 12 Q42 24 50 26" stroke="#f2c14e" stroke-width="2.5" fill="none"/></svg>'
SNEAK = '<svg width="170" height="130" viewBox="0 0 160 110"><path d="M14 52 Q16 30 40 30 L62 30 Q70 50 96 56 L138 66 Q152 70 150 86 L150 92 H12 Z" fill="#fff" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M12 82 H150" stroke="#111" stroke-width="5"/><path d="M58 40 L66 50 M66 36 L74 46" stroke="#111" stroke-width="4" stroke-linecap="round"/></svg>'

BODY = '''  <div id="three"></div>
  <div class="scene" data-s="0"><div class="day"><span>JOUR 1 / 7</span></div><div class="hook t">Le grand <em>tri</em></div><div class="chip" style="top:440px"><span>OBJECTIF : BIEN S'HABILLER</span></div></div>
  <div class="scene" data-s="1" data-in="pop"><div class="card" style="top:185px;padding:14px 30px 20px" data-g="1.0" data-fx="up"><div class="tt">SON ARMOIRE</div>
    <div class="rack">''' + PANTS * 7 + '''</div><div class="big" style="font-size:46px;margin-top:6px"><em>7 joggings gris</em></div><div class="stamp" data-g="1.3" data-fx="stamp">TOUS PAREILS</div></div></div>
  <div class="scene" data-s="2" data-in="up"><div class="card" style="top:640px" data-g="2.0" data-fx="up"><div class="tt">CONSEIL DU JOUR</div><div class="big">On garde ce qui va<br><em>avec tout</em></div></div></div>
  <div class="scene" data-s="3" data-in="pop"><div class="chip" style="top:215px"><span>LA RÈGLE DES 3 BASIQUES</span></div><div class="basics" style="top:300px">
    <div class="bk" data-g="3.2" data-fx="pop">''' + TEE + '''<div class="t">T-SHIRT<br>BLANC</div></div>
    <div class="bk" data-g="3.3" data-fx="pop">''' + JEAN + '''<div class="t">JEAN<br>DROIT</div></div>
    <div class="bk" data-g="3.4" data-fx="pop">''' + SNEAK + '''<div class="t">BASKETS<br>BLANCHES</div></div></div></div>
  <div class="scene" data-s="4" data-in="pop"><div class="chip" style="top:240px" data-g="4.1" data-fx="pop"><span>ÇA VA AVEC (PRESQUE) TOUT ✓</span></div></div>
  <div class="scene" data-s="5" data-in="up"><div class="win" style="top:650px" data-g="5.1" data-fx="up"><div class="bar"><i></i><i></i><i></i></div>
    <div class="q">''' + LOUPE + '''<span data-g="5.2" data-fx="type">t-shirt blanc</span></div><div class="r"></div><div class="r s"></div><div class="r"></div></div>
    <div class="chip" style="top:200px"><span>APPLI SHOPPING</span></div></div>
  <div class="scene" data-s="6" data-in="right"><div class="scrim"></div><div class="recap" data-g="6.0" data-fx="up"><div class="tt">EN 3 ÉTAPES</div>
    <div class="row" data-g="6.1" data-fx="pop"><div class="n">1</div><div class="x">Installe l'appli</div></div>
    <div class="row" data-g="6.2" data-fx="pop"><div class="n">2</div><div class="x">Tape <b>hzklink</b><small>dans la barre de recherche</small></div></div>
    <div class="row" data-g="6.5" data-fx="pop"><div class="n">3</div><div class="x">Code promo <b>HACOO846</b><small>-14 % selon les conditions de l'appli</small></div></div></div></div>
  <div class="scene" data-s="7" data-in="pop"><div class="choices" data-g="7.1" data-fx="up"><div class="choice a">''' + PANTS.replace('width="64" height="104"','width="100" height="130"') + '''<div class="t">LE JOGGING</div></div><div class="ou">OU</div><div class="choice b">''' + JEAN.replace('width="120" height="120"','width="100" height="130"') + '''<div class="t">LE JEAN</div></div></div>
    <div class="endcode" data-g="7.0" data-fx="up"><span>CODE PROMO : HACOO846 · -14 %</span></div></div>
'''
