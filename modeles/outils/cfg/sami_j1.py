import sys, os, json, pathlib
sys.path.insert(0, os.path.dirname(__file__))
# Série « Sami, J-7 avant la soirée » (demande de Badr du 12/12/2026, code HACOO847) - Épisode 1/7 « L'invitation » (J-7, plan : veille/serie-sami.md).
# Le message d'Inès arrive (anniv samedi), l'armoire de Sami : que des sweats trop grands. Règle : une tenue = un haut + un bas + des chaussures
# qui vont ensemble. Il note ce qui manque, son reflet (le Sami de samedi soir) montre l'objectif, il ouvre l'appli. Récap des 3 étapes, question « sweat en soirée ? ».
# « Hacoo » seulement à l'oral, sauf dans le code HACOO847. Pas de panier ni de prix. Voix : Marc (azure fr-FR-Marc:MAI-Voice-2.1, vitesse 1.08, + atempo 1.1).
OUT = pathlib.Path(__file__).resolve().parent.parent
NAME = 'sami_j1'
TITLE = 'Sami épisode 1'
HEAD = '<script src="outils/vendor/three.min.js"></script>'
BASE = 'base_duo.css'
SFX = 'sfx_luxe_template.py'
ROOT = ':root{--bg:#1a1230}'
MINLEN = 1.2
GAP = 0.18
TAIL = 0.7
LINES = [
 ("J moins sept. Sami a sept jours pour se trouver une tenue, grâce à l'appli Hacou.", [("<i>J-7</i>.", None), ("Sami a <em>7 jours</em>", None), ("pour se trouver", None), ("une <i>tenue</i>,", None), ("grâce à <em>l'appli</em>.", None)]),
 ("Tout commence par un message d'Inès : anniv samedi, tu viens ?", [("Tout commence par", None), ("un <i>message</i> d'Inès :", None), ("« anniv <em>samedi</em>,", None), ("tu viens ? »", None)]),
 ("Sami ouvre son armoire. Que des sweats trop grands. Rien pour une soirée.", [("Sami ouvre", None), ("son <i>armoire</i>.", None), ("Que des <em>sweats</em>", None), ("trop grands.", None), ("Rien pour", None), ("une <i>soirée</i>.", None)]),
 ("La règle du jour : une tenue, c'est un haut, un bas, et des chaussures qui vont ensemble.", [("La <i>règle</i> du jour :", None), ("une tenue, c'est", None), ("un <em>haut</em>, un <em>bas</em>,", None), ("et des <em>chaussures</em>", None), ("qui vont <i>ensemble</i>.", None)]),
 ("Sami note ce qui lui manque. Et dans le miroir, il voit déjà l'objectif : le Sami de samedi soir.", [("Sami note", None), ("ce qui lui <i>manque</i>.", None), ("Et dans le <em>miroir</em>,", None), ("il voit déjà", None), ("l'<i>objectif</i> :", None), ("le Sami de", None), ("<em>samedi soir</em>.", None)]),
 ("Alors il ouvre l'appli Hacou, et la chasse commence.", [("Alors il ouvre", None), ("<em>l'appli</em>,", None), ("et la <i>chasse</i>", None), ("commence.", None)]),
 ("Pour toi aussi : l'appli Hacou, les meilleurs liens du moment dans mon canal en bio, et moins quatorze pour cent avec le code promo Hacou huit cent quarante-sept.", [("Pour toi aussi :", None), ("<em>l'appli</em>,", None), ("les meilleurs <i>liens</i>", None), ("du moment", None), ("dans mon <i>canal</i>", None), ("en <em>bio</em>,", None), ("et <i>-14 %</i> avec", None), ("le code promo", None), ("<em>HACOO847</em>.", None)]),
 ("Et toi, tu irais en sweat à une soirée ? Oui ou non, dis-le en commentaire !", [("Et toi, tu irais", None), ("en <i>sweat</i>", None), ("à une <i>soirée</i> ?", None), ("<em>Oui</em> ou <em>non</em>,", None), ("dis-le en commentaire !", None)]),
]
SPLITS = [(0.2, 5.01), (5.31, 8.338), (8.638, 13.774), (14.074, 18.333), (18.633, 24.19), (24.49, 26.704), (27.004, 34.16), (34.46, 37.794)]
GLOW_LINES = [
 {'shot': 'close', 'J': 'talk', 'A': None},
 {'shot': 'close', 'J': 'hand', 'A': None},
 {'shot': 'mid', 'J': 'sad', 'A': None},
 {'shot': 'close', 'J': 'point', 'A': None},
 {'shot': 'duo', 'J': 'think', 'A': 'cool'},
 {'shot': 'close', 'J': 'talk', 'A': None},
 {'shot': 'wide', 'J': 'hand', 'A': None},
 {'shot': 'close', 'J': 'wave', 'A': None},
]
# Look de base de Sami (sweat rouge à capuche trop grand, jogging anthracite, cheveux noirs en bataille, pas de casque).
GLOW_J = {'skin': 0xc08a62, 'hair': 0x141014, 'top': 0xb23a3a, 'bottom': 0x34353c, 'shoe': 0xf0f0f0, 'thin': 0.4, 'acne': False, 'stubble': False, 'headset': False, 'messy': True, 'sad': True}
# Reflet = « le Sami de samedi soir » (surchemise marine sur t-shirt blanc, pantalon foncé, baskets blanches).
GLOW_A = {'skin': 0xc08a62, 'hair': 0x141014, 'suit': False, 'hood': False, 'overshirt': True, 'top': 0x2a3550, 'tee': 0xf2f2ee, 'bottom': 0x1d1f26, 'shoe': 0xf0f0f0, 'messy': False, 'sad': False}
JS = 'const CAM=0.25;const GLOW=' + json.dumps({'lines': GLOW_LINES, 'J': GLOW_J, 'A': GLOW_A}) + ';\n' + (OUT / 'glow3d.js').read_text()

CSS = '''
#sub{top:1150px}
.hook{top:215px;font-size:78px}
.hook em{background:#ff6b5a}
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
.ph .res .av{width:80px;height:80px;border-radius:50%;background:linear-gradient(135deg,#ff6b5a,#ff3d7f)}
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
.card .big em{font-style:normal;background:#ff6b5a;color:#fff;padding:0 12px;border-radius:12px}
.rack{margin-top:14px;display:flex;justify-content:center;gap:6px}
.stamp{position:absolute;left:-26px;top:-26px;transform:rotate(-8deg);padding:6px 18px;border-radius:14px;background:#e5322d;color:#fff;font:900 32px Inter,'Arial Black',sans-serif;border:5px solid #111}
.basics{position:absolute;left:0;top:215px;width:1080px;display:flex;justify-content:center;gap:22px}
.bk{width:290px;padding:18px 0 16px;border-radius:28px;background:#fff;color:#111;border:7px solid #111;box-shadow:0 12px 0 rgba(0,0,0,.35);text-align:center}
.bk .t{margin-top:6px;font:900 34px/1.05 Inter,'Arial Black',sans-serif}
.recap{position:absolute;left:110px;top:230px;width:860px;padding:26px 30px 14px;border-radius:36px;background:#fff;color:#111;border:8px solid #111;box-shadow:0 18px 0 rgba(0,0,0,.4)}
.recap .tt{text-align:center;font:900 44px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#ff6b5a;margin-bottom:6px}
.recap .row{display:flex;align-items:center;gap:26px;padding:16px 0;border-top:4px solid #eee}
.recap .n{flex:none;width:96px;height:96px;border-radius:50%;background:#ffd23f;border:5px solid #111;display:flex;align-items:center;justify-content:center;font:900 58px Inter,'Arial Black',sans-serif}
.recap .x{font:900 46px/1.1 Inter,'Arial Black',sans-serif}
.recap .x b{font-family:'Arial Black',Inter,sans-serif;background:#111;color:#fff;padding:0 12px;border-radius:10px}
.recap .x small{display:block;font:800 30px Inter,sans-serif;color:#6b7280}

.sizes{margin-top:10px;display:flex;justify-content:center;align-items:flex-end;gap:26px}
.sizes div{text-align:center;font:900 44px 'Arial Black',Inter,sans-serif}
.flat{position:absolute;left:170px;top:170px;width:740px;padding:18px 20px 10px;border-radius:34px;background:#fff;border:7px solid #111;box-shadow:0 16px 0 rgba(0,0,0,.35);text-align:center;color:#111}
.flat .tt{font:900 36px Inter,'Arial Black',sans-serif;letter-spacing:2px;color:#555}
.guide{position:absolute;left:150px;top:200px;width:780px;border-radius:30px;background:#fff;border:7px solid #111;box-shadow:0 16px 0 rgba(0,0,0,.35);overflow:hidden;color:#111}
.guide .tt{padding:14px 0;text-align:center;font:900 38px Inter,'Arial Black',sans-serif;letter-spacing:2px;background:#2a2140;color:#fff}
.guide table{width:100%;border-collapse:collapse;font:800 38px Inter,'Arial Black',sans-serif;text-align:center}
.guide td,.guide th{padding:12px 6px;border-top:4px solid #eee}
.guide th{font:900 34px Inter,'Arial Black',sans-serif;color:#6b7280}
.guide tr.on td{background:#ffd23f}
.mes{position:absolute;left:190px;top:200px;width:700px;padding:22px 34px 18px;border-radius:44px;background:#fff;border:10px solid #111;box-shadow:0 16px 0 rgba(0,0,0,.4);color:#111}
.mes .tt{text-align:center;font:900 36px Inter,'Arial Black',sans-serif;letter-spacing:2px;color:#ff6b5a;margin-bottom:6px}
.mes .l{display:flex;justify-content:space-between;padding:10px 6px;border-top:4px solid #eee;font:900 44px Inter,'Arial Black',sans-serif}
.mes .l b{background:#111;color:#fff;padding:0 14px;border-radius:10px}
.sw{display:flex;justify-content:center;gap:18px;margin-top:14px}
.sw div{text-align:center;font:900 30px Inter,'Arial Black',sans-serif;color:#111}
.sw i{display:block;width:150px;height:150px;border-radius:26px;border:6px solid #111;margin:0 auto 8px;box-shadow:0 8px 0 rgba(0,0,0,.25)}
.sw.sm i{width:96px;height:96px;border-radius:20px}
.mline{margin:18px 10px 0;display:flex;justify-content:space-between;align-items:center;padding:18px 26px;border-radius:22px;background:#dcfce7;border:5px solid #16a34a;font:900 50px Inter,'Arial Black',sans-serif}
.mline b{color:#16a34a}
.oz{margin-top:22px;font:800 40px Inter,'Arial Black',sans-serif;color:#333}
.oz span{display:block;margin-bottom:10px;color:#e5322d;font-weight:900}
.oz b{display:inline-block;min-width:70px;padding:2px 14px;border-radius:14px;background:#111;color:#fff;font:900 54px 'Arial Black',sans-serif;margin:0 6px}
.oz b.z{margin-left:30px}
.recap.cmp{top:140px;padding:16px 30px 6px}
.recap.cmp .tt{font-size:38px;margin-bottom:2px}
.recap.cmp .row{padding:9px 0;gap:22px}
.recap.cmp .n{width:78px;height:78px;font-size:46px}
.recap.cmp .x{font-size:40px}
.recap.cmp .x small{font-size:26px}
.sw .plus{font:900 90px Inter,'Arial Black',sans-serif;color:#111;align-self:center;margin:0 4px}
.box{position:absolute;left:0;top:560px;width:1080px;text-align:center}
.chk{text-align:left;margin-top:6px}
.chk div{display:flex;align-items:center;gap:20px;padding:12px 6px;border-top:4px solid #eee;font:900 46px/1.1 Inter,'Arial Black',sans-serif}
.chk b{flex:none;width:70px;height:70px;border-radius:50%;background:#16a34a;color:#fff;display:flex;align-items:center;justify-content:center;font:900 42px Inter,'Arial Black',sans-serif;border:4px solid #111}
.vs{display:flex;justify-content:center;gap:30px;margin-top:10px;font:900 40px Inter,'Arial Black',sans-serif}
.vs span{padding:6px 18px;border-radius:14px}
.vs .no{background:#fee2e2;color:#b91c1c;text-decoration:line-through}
.vs .yes{background:#dcfce7;color:#15803d}

.day.cd span{background:#ff6b5a;color:#fff;font-size:120px;padding:4px 44px;border-width:8px}
.ep{position:absolute;left:0;top:360px;width:1080px;text-align:center}
.ep span{display:inline-block;padding:6px 24px;border-radius:30px;background:rgba(10,8,20,.8);border:3px solid #ff6b5a;font:900 36px Inter,'Arial Black',sans-serif;letter-spacing:3px;color:#fff}
.msg{position:absolute;left:250px;top:150px;width:580px;padding:22px 26px 26px;border-radius:44px;background:#fff;border:10px solid #111;box-shadow:0 16px 0 rgba(0,0,0,.4);color:#111}
.msg .who{display:flex;align-items:center;gap:16px;font:900 40px Inter,'Arial Black',sans-serif;padding-bottom:12px;border-bottom:4px solid #eee}
.msg .who i{width:64px;height:64px;border-radius:50%;background:#ff6b5a;color:#fff;display:flex;align-items:center;justify-content:center;font:900 34px Inter,sans-serif;font-style:normal}
.msg .who small{font:700 26px Inter,sans-serif;color:#6b7280;margin-left:auto}
.msg .sbub{margin-top:18px;display:block;width:fit-content;white-space:nowrap;padding:18px 26px;border-radius:30px 30px 30px 8px;background:#f1f1f4;font:800 44px/1.15 Inter,'Arial Black',sans-serif}
.msg .sbub.me{margin-left:auto;margin-top:14px;background:#ff6b5a;color:#fff;border-radius:30px 30px 8px 30px;font-size:38px}
.msg:after{content:"";display:block;clear:both}
.hoods{display:flex;justify-content:center;gap:4px;margin-top:8px}
.eq{display:flex;justify-content:center;align-items:center;gap:6px;margin-top:6px}
.eq div{text-align:center;font:900 30px Inter,'Arial Black',sans-serif}
.eq .plus{font:900 64px Inter,'Arial Black',sans-serif}
.lst{text-align:left;margin-top:4px}
.lst div{display:flex;align-items:center;gap:18px;padding:10px 6px;border-top:4px solid #eee;font:900 40px/1.1 Inter,'Arial Black',sans-serif}
.lst b{flex:none;width:58px;height:58px;border-radius:14px;border:5px solid #111;display:flex;align-items:center;justify-content:center;font:900 36px Inter,sans-serif;color:#e5322d}
.lst b.ok{color:#16a34a}
.mir{position:absolute;left:600px;top:1330px;padding:8px 20px;border-radius:20px;background:#ffd23f;color:#111;border:5px solid #111;font:900 32px/1.1 Inter,'Arial Black',sans-serif;text-align:center;transform:rotate(4deg);box-shadow:0 8px 0 rgba(0,0,0,.35)}
.ph2{position:absolute;left:300px;top:150px;width:480px;padding:26px 30px 30px;border-radius:50px;background:#fff;border:10px solid #111;box-shadow:0 18px 0 rgba(0,0,0,.4);text-align:center;color:#111}
.ph2 .app{width:150px;height:150px;margin:0 auto;border-radius:36px;background:linear-gradient(135deg,#ff6b5a,#ff3d7f);display:flex;align-items:center;justify-content:center}
.ph2 .lb{margin-top:12px;font:800 36px Inter,'Arial Black',sans-serif}
.ph2 .btn{margin:20px auto 0;width:300px;padding:16px 0;border-radius:44px;background:#111;color:#fff;font:900 40px Inter,'Arial Black',sans-serif}
'''

ICON_BAG = '<svg width="110" height="110" viewBox="0 0 100 100"><path d="M22 34 H78 L72 88 H28 Z" fill="#fff"/><path d="M36 34 V26 Q36 14 50 14 Q64 14 64 26 V34" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>'
ICON_SHIRT = '<svg width="140" height="120" viewBox="0 0 140 120"><path d="M40 12 L58 4 Q70 18 82 4 L100 12 L128 38 L110 56 L100 46 L100 116 L40 116 L40 46 L30 56 L12 38 Z" fill="#fff" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M70 22 V112" stroke="#111" stroke-width="4"/><circle cx="70" cy="44" r="4" fill="#111"/><circle cx="70" cy="66" r="4" fill="#111"/><circle cx="70" cy="88" r="4" fill="#111"/></svg>'
ICON_COAT = '<svg width="140" height="120" viewBox="0 0 140 120"><path d="M42 8 L60 4 L70 24 L80 4 L98 8 L126 40 L110 58 L102 50 L104 118 L36 118 L38 50 L30 58 L14 40 Z" fill="#8b5e3c" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M70 24 L70 118" stroke="#111" stroke-width="4"/><path d="M50 70 H62 M78 70 H90" stroke="#111" stroke-width="5" stroke-linecap="round"/></svg>'
LOUPE = '<svg width="56" height="56" viewBox="0 0 50 50"><circle cx="21" cy="21" r="13" fill="none" stroke="#111" stroke-width="6"/><path d="M31 31 L44 44" stroke="#111" stroke-width="7" stroke-linecap="round"/></svg>'
PANTS = '<svg width="120" height="120" viewBox="0 0 60 100"><path d="M10 4 H50 L54 96 H36 L30 36 L24 96 H6 Z" fill="#8c8f98" stroke="#111" stroke-width="4" stroke-linejoin="round"/><path d="M8 88 H24 M36 88 H52" stroke="#111" stroke-width="4"/></svg>'
TEE = '<svg width="150" height="130" viewBox="0 0 140 120"><path d="M42 10 L58 4 Q70 16 82 4 L98 10 L128 36 L110 54 L100 46 L100 116 L40 116 L40 46 L30 54 L12 36 Z" fill="#fff" stroke="#111" stroke-width="6" stroke-linejoin="round"/></svg>'
JEAN = '<svg width="120" height="120" viewBox="0 0 60 100"><path d="M10 4 H50 L54 96 H36 L30 36 L24 96 H6 Z" fill="#2f4b7c" stroke="#111" stroke-width="4" stroke-linejoin="round"/><path d="M10 12 H50 M18 12 Q18 24 10 26 M42 12 Q42 24 50 26" stroke="#f2c14e" stroke-width="2.5" fill="none"/></svg>'
SNEAK = '<svg width="170" height="130" viewBox="0 0 160 110"><path d="M14 52 Q16 30 40 30 L62 30 Q70 50 96 56 L138 66 Q152 70 150 86 L150 92 H12 Z" fill="#fff" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M12 82 H150" stroke="#111" stroke-width="5"/><path d="M58 40 L66 50 M66 36 L74 46" stroke="#111" stroke-width="4" stroke-linecap="round"/></svg>'
TEE_S = lambda w, h: TEE.replace('width="150" height="130"', 'width="%d" height="%d"' % (w, h))
FLAT = '''<svg width="420" height="248" viewBox="0 0 280 165"><path d="M85 22 L112 12 Q140 30 168 12 L195 22 L250 62 L222 92 L200 74 L200 158 L80 158 L80 74 L58 92 L30 62 Z" fill="#f2f2ee" stroke="#111" stroke-width="5" stroke-linejoin="round"/>
<g stroke="#e5322d" stroke-width="4" fill="#e5322d"><path d="M86 30 L194 30"/><path d="M84 30 l9 -5 v10 z M196 30 l-9 -5 v10 z"/></g>
<g stroke="#2563eb" stroke-width="4" fill="#2563eb"><path d="M84 82 L196 82"/><path d="M82 82 l9 -5 v10 z M198 82 l-9 -5 v10 z"/></g>
<g stroke="#16a34a" stroke-width="4" fill="#16a34a"><path d="M232 18 L232 158"/><path d="M232 16 l-5 9 h10 z M232 160 l-5 -9 h10 z"/></g>
<g font-family="Arial Black,Inter,sans-serif" font-weight="900" font-size="15"><circle cx="140" cy="44" r="11" fill="#e5322d"/><text x="140" y="49" fill="#fff" text-anchor="middle">1</text><circle cx="140" cy="100" r="11" fill="#2563eb"/><text x="140" y="105" fill="#fff" text-anchor="middle">2</text><circle cx="258" cy="120" r="11" fill="#16a34a"/><text x="258" y="125" fill="#fff" text-anchor="middle">3</text></g></svg>'''
BOX = '<svg width="230" height="200" viewBox="0 0 120 104"><path d="M10 30 L60 10 L110 30 L110 84 L60 100 L10 84 Z" fill="#c8945a" stroke="#111" stroke-width="5" stroke-linejoin="round"/><path d="M10 30 L60 48 L110 30 M60 48 V100" fill="none" stroke="#111" stroke-width="5" stroke-linejoin="round"/><path d="M35 20 L85 39" stroke="#f2e3c6" stroke-width="10"/></svg>'
OVER = ICON_SHIRT.replace('fill="#fff"', 'fill="#5b6b4a"', 1)
HOOD = '<svg width="150" height="130" viewBox="0 0 140 120"><path d="M36 16 Q70 -8 104 16 L130 44 L112 60 L104 52 L106 118 L34 118 L36 52 L28 60 L10 44 Z" fill="#b23a3a" stroke="#111" stroke-width="6" stroke-linejoin="round"/><path d="M52 14 Q70 34 88 14" fill="none" stroke="#111" stroke-width="5"/><rect x="50" y="78" width="40" height="22" rx="6" fill="#962f2f" stroke="#111" stroke-width="4"/><path d="M62 28 V48 M78 28 V48" stroke="#ddd" stroke-width="4" stroke-linecap="round"/></svg>'
SNEAK_S = SNEAK.replace('width="170" height="130"', 'width="150" height="115"')
PANTS_D = PANTS.replace('#8c8f98', '#1d1f26')
BODY = '''  <div id="three"></div>
  <div class="scene" data-s="0"><div class="day cd" style="top:150px"><span>J-7</span></div><div class="ep" style="top:340px"><span>ÉPISODE 1 / 7</span></div><div class="hook t" style="top:420px;font-size:88px"><em>L'invitation</em></div></div>
  <div class="scene" data-s="1" data-in="pop"><div class="msg" data-g="1.0" data-fx="up"><div class="who"><i>I</i>Inès<small>maintenant</small></div><div class="sbub">Anniv samedi,<br>tu viens ? 🎉</div><div class="sbub me">Grave ! 😅</div></div></div>
  <div class="scene" data-s="2" data-in="right"><div class="card" style="top:150px" data-g="2.0" data-fx="up"><div class="tt">L'ARMOIRE DE SAMI</div><div class="hoods"><span data-g="2.1" data-fx="pop">''' + HOOD + '''</span><span data-g="2.2" data-fx="pop">''' + HOOD + '''</span><span data-g="2.3" data-fx="pop">''' + HOOD + '''</span></div><div class="big" style="font-size:50px">Que des <em>sweats</em><br>trop grands</div>
    <div class="stamp" style="left:auto;right:-26px;top:-40px;transform:rotate(8deg)" data-g="2.4" data-fx="stamp">RIEN POUR SAMEDI</div></div></div>
  <div class="scene" data-s="3" data-in="pop"><div class="card" style="top:150px" data-g="3.0" data-fx="up"><div class="tt">LA RÈGLE DU JOUR</div><div class="big" style="font-size:52px">1 <em>tenue</em> =</div>
    <div class="eq"><div data-g="3.2" data-fx="pop">''' + TEE_S(120, 104) + '''<br>HAUT</div><span class="plus">+</span><div data-g="3.2" data-fx="pop">''' + PANTS_D + '''<br>BAS</div><span class="plus">+</span><div data-g="3.3" data-fx="pop">''' + SNEAK_S + '''<br>CHAUSSURES</div></div>
    <div class="vs" data-g="3.4" data-fx="stamp"><span class="yes">✓ qui vont ensemble</span></div></div></div>
  <div class="scene" data-s="4" data-in="right"><div class="card" style="top:120px;left:200px;width:680px;padding:16px 26px 14px" data-g="4.0" data-fx="up"><div class="tt">CE QUI MANQUE</div><div class="lst">
    <div data-g="4.1" data-fx="pop"><b>✗</b>Un haut plus net</div><div data-g="4.2" data-fx="pop"><b>✗</b>Un bas plus habillé</div><div data-g="4.3" data-fx="pop"><b class="ok">✓</b>Des baskets blanches</div></div></div>
    <div class="mir" data-g="4.5" data-fx="stamp">LE SAMI DE<br>SAMEDI SOIR ✨</div></div>
  <div class="scene" data-s="5" data-in="pop"><div class="ph2" data-g="5.0" data-fx="up"><div class="app">''' + ICON_BAG + '''</div><div class="lb">Appli shopping</div><div class="btn" data-g="5.2" data-fx="stamp">OUVRIR</div></div></div>
  <div class="scene" data-s="6" data-in="right"><div class="scrim" style="background:rgba(14,8,28,.35)"></div><div class="recap cmp" data-g="6.0" data-fx="up"><div class="tt">EN 3 ÉTAPES</div>
    <div class="row" data-g="6.1" data-fx="pop"><div class="n">1</div><div class="x">Installe l'appli</div></div>
    <div class="row" data-g="6.2" data-fx="pop"><div class="n">2</div><div class="x">Les liens du moment<small>dans mon canal, en bio</small></div></div>
    <div class="row" data-g="6.7" data-fx="pop"><div class="n">3</div><div class="x">Code promo <b>HACOO847</b><small>-14 % selon les conditions de l'appli</small></div></div></div></div>
  <div class="scene" data-s="7" data-in="pop"><div class="chip" style="top:150px"><span>EN SWEAT À UNE SOIRÉE ?</span></div><div class="choices" data-g="7.1" data-fx="up"><div class="choice a"><div class="t" style="font-size:60px">OUI</div><div class="t" style="font-size:30px;color:#444">confort avant tout</div></div><div class="ou">OU</div><div class="choice b"><div class="t" style="font-size:60px">NON</div><div class="t" style="font-size:30px;color:#444">on fait un effort</div></div></div>
    <div class="endcode" data-g="7.0" data-fx="up"><span>CODE PROMO : HACOO847 · -14 %</span></div></div>
'''
