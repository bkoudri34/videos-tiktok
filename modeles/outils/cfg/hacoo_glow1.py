import sys, os, json, pathlib
sys.path.insert(0, os.path.dirname(__file__))
# Vidéo Hacoo en plus du 05/12/2026 (demande de Badr) - format « storytime glow up » (format repéré chez @imzeno.ai : on reprend la
# mécanique, pas le personnage ni le texte) : notre personnage 3D « Jojo » (jogging, casque, boutons) dans sa chambre la nuit,
# il cherche « comment bien s'habiller », découvre son avatar bien habillé, puis 3 étapes : installer l'appli, taper hzklink dans
# la barre de recherche, mettre le code promo HACOO846 (-14 %). « Hacoo » seulement à l'oral, sauf dans le code. Pas de panier.
# Voix : Etienne (cartesia), vitesse 1.05.
OUT = pathlib.Path(__file__).resolve().parent.parent
NAME = 'hacoo_glow1'
TITLE = 'Jojo glow up style'
HEAD = '<script src="outils/vendor/three.min.js"></script>'
BASE = 'base_duo.css'
SFX = 'sfx_luxe_template.py'
ROOT = ':root{--bg:#1a1230}'
MINLEN = 1.2
GAP = 0.3
TAIL = 2.4
LINES = [
 ("Lui, c'est Jojo. Vingt-huit ans, et toujours le même jogging depuis trois ans.", [("Lui, c'est <i>Jojo</i>.", None), ("28 ans,", None), ("et toujours", None), ("le même <em>jogging</em>", None), ("depuis 3 ans.", None)]),
 ("Tous les soirs, il est seul devant son écran... et personne ne le remarque.", [("Tous les soirs,", None), ("<i>seul</i>", None), ("devant son écran...", None), ("et personne", None), ("ne le <em>remarque</em>.", None)]),
 ("Ce soir, il tape : comment bien s'habiller ?", [("Ce soir,", None), ("il tape :", None), ("<i>comment bien</i>", None), ("<i>s'habiller ?</i>", None)]),
 ("Et là, il découvre la version de lui qu'il veut devenir.", [("Et là,", None), ("il découvre", None), ("la <i>version de lui</i>", None), ("qu'il veut <em>devenir</em>.", None)]),
 ("Étape un : il installe l'appli Hacou.", [("<i>Étape 1</i> :", None), ("il installe", None), ("<em>l'appli</em>.", None)]),
 ("Étape deux : dans la barre de recherche, il tape H Z K link.", [("<i>Étape 2</i> :", None), ("dans la barre", None), ("de recherche,", None), ("il tape <em>hzklink</em>.", None)]),
 ("Étape trois : avant de payer, il met le code promo Hacou huit cent quarante-six. Moins quatorze pour cent.", [("<i>Étape 3</i> :", None), ("avant de payer,", None), ("il met le code promo", None), ("<em>HACOO846</em>.", None), ("<i>-14 %</i>.", None)]),
 ("Demain, c'est le jour un. Et toi, tu commencerais par quoi ?", [("Demain,", None), ("c'est le <i>jour 1</i>.", None), ("Et toi,", None), ("tu commencerais", None), ("par <em>quoi ?</em>", None)]),
]
SPLITS = [(0.2, 4.483), (4.783, 9.232), (9.532, 11.99), (12.29, 15.086), (15.386, 17.543), (17.843, 22.331), (22.631, 28.435), (28.735, 32.382)]
GLOW_LINES = [
 {'shot': 'close', 'J': 'sad', 'A': None},
 {'shot': 'desk', 'J': 'sad', 'A': None},
 {'shot': 'desk', 'J': 'think', 'A': None},
 {'shot': 'duo', 'J': 'shrug', 'A': 'hand'},
 {'shot': 'mid', 'J': 'talk', 'A': None},
 {'shot': 'mid', 'J': 'think', 'A': None},
 {'shot': 'mid', 'J': 'point', 'A': None},
 {'shot': 'duo', 'J': 'cool', 'A': 'wave'},
]
JS = 'const CAM=0.25;const GLOW=' + json.dumps({'lines': GLOW_LINES}) + ';\n' + (OUT / 'glow3d.js').read_text()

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
'''

ICON_BAG = '<svg width="110" height="110" viewBox="0 0 100 100"><path d="M22 34 H78 L72 88 H28 Z" fill="#fff"/><path d="M36 34 V26 Q36 14 50 14 Q64 14 64 26 V34" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>'
ICON_SHIRT = '<svg width="140" height="120" viewBox="0 0 140 120"><path d="M40 12 L58 4 Q70 18 82 4 L100 12 L128 38 L110 56 L100 46 L100 116 L40 116 L40 46 L30 56 L12 38 Z" fill="#fff" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M70 22 V112" stroke="#111" stroke-width="4"/><circle cx="70" cy="44" r="4" fill="#111"/><circle cx="70" cy="66" r="4" fill="#111"/><circle cx="70" cy="88" r="4" fill="#111"/></svg>'
ICON_COAT = '<svg width="140" height="120" viewBox="0 0 140 120"><path d="M42 8 L60 4 L70 24 L80 4 L98 8 L126 40 L110 58 L102 50 L104 118 L36 118 L38 50 L30 58 L14 40 Z" fill="#8b5e3c" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M70 24 L70 118" stroke="#111" stroke-width="4"/><path d="M50 70 H62 M78 70 H90" stroke="#111" stroke-width="5" stroke-linecap="round"/></svg>'
LOUPE = '<svg width="56" height="56" viewBox="0 0 50 50"><circle cx="21" cy="21" r="13" fill="none" stroke="#111" stroke-width="6"/><path d="M31 31 L44 44" stroke="#111" stroke-width="7" stroke-linecap="round"/></svg>'

BODY = '''  <div id="three"></div>
  <div class="scene" data-s="0"><div class="hook">Le même <em>jogging</em><br>depuis 3 ans</div><div class="chip" style="top:470px"><span>JOUR 0 · OBJECTIF : BIEN S'HABILLER</span></div></div>
  <div class="scene" data-s="1" data-in="pop"><div class="chip" style="top:240px" data-g="1.1" data-fx="pop"><span>23 H 47 · SEUL DANS SA CHAMBRE</span></div></div>
  <div class="scene" data-s="2" data-in="up"><div class="win" data-g="2.0" data-fx="up"><div class="bar"><i></i><i></i><i></i></div>
    <div class="q">''' + LOUPE + '''<span data-g="2.2" data-fx="type">comment bien s'habiller ?</span></div><div class="r"></div><div class="r s"></div><div class="r"></div></div></div>
  <div class="scene" data-s="3" data-in="pop"><div class="chip" style="top:240px" data-g="3.2" data-fx="pop"><span>SON AVATAR : JOJO, VERSION BIEN HABILLÉE</span></div></div>
  <div class="scene" data-s="4" data-in="up"><div class="scrim"></div><div class="step"><div class="n">1</div><div class="h">Installe l'appli</div></div>
    <div class="ph" data-g="4.0" data-fx="up"><div class="app">''' + ICON_BAG + '''</div><div class="lb">Appli shopping</div><div class="btn">INSTALLER</div><div class="ok" data-g="4.2" data-fx="stamp">✓ Installée</div></div></div>
  <div class="scene" data-s="5" data-in="right"><div class="scrim"></div><div class="step"><div class="n">2</div><div class="h">Barre de recherche</div></div>
    <div class="ph" data-g="5.0" data-fx="up"><div class="sb">''' + LOUPE + '''<span data-g="5.3" data-fx="type">hzklink</span></div>
    <div class="res" data-g="5.3" data-fx="pop"><div class="av"></div><div>hzklink<small>sélection d'articles</small></div></div></div></div>
  <div class="scene" data-s="6" data-in="right"><div class="scrim"></div><div class="step"><div class="n">3</div><div class="h">Code promo</div></div>
    <div class="ph" data-g="6.0" data-fx="up"><div class="lab">CODE PROMO</div><div class="f"><span data-g="6.3" data-fx="type">HACOO846</span></div><div class="ap">Appliquer</div><div class="ok" data-g="6.4" data-fx="stamp">✓ -14 % appliqué</div></div></div>
  <div class="scene" data-s="7" data-in="pop"><div class="choices" data-g="7.2" data-fx="up"><div class="choice a">''' + ICON_SHIRT + '''<div class="t">LA CHEMISE</div></div><div class="ou">OU</div><div class="choice b">''' + ICON_COAT + '''<div class="t">LE MANTEAU</div></div></div>
    <div class="endcode" data-g="7.0" data-fx="up"><span>CODE PROMO : HACOO846 · -14 %</span></div></div>
'''
