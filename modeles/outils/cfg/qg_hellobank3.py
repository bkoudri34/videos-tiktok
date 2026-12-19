import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo import *
# Vidéo QG du 19/12/2026 : Hello bank, scénario S9 « Cadeau de Noël » (5e). Style D (mannequins blancs 3D), décor « cuisine » (fond brun chaud).
# Yanis (P) n'a pas le budget pour le cadeau de Noël de son frère ; Camille (M) lui parle du parrainage Hello bank. Voix : Leo (xai) = Yanis, Manon (cartesia, speed 1.15) = Camille.
# Sources (lues le 19/12/2026) : https://www.hellobank.fr/fr/votre-offre-parrainage/ et https://www.hellobank.fr/fr/parrainage/reglement-parrainage/ : filleul 80 € (Hello Prime / Hello One), parrain 20 € par parrainage validé, avant le 11/01/2027 à 15 h. Montants à l'oral seulement.
NAME = 'qg_hellobank3'
TITLE = 'QG Hello bank S9 cadeau de Noel cuisine'
HEAD = THREE
LINES = [
 ("Parrainage Hello bank. Imagine : c'est bientôt Noël, et pour le cadeau de mon cousin, je n'ai pas le budget.", [("<em>Parrainage</em>", None), ("Hello bank.", None), ("<i>Imagine :</i>", None), ("c'est bientôt Noël,", None), ("pour le cadeau", None), ("de mon cousin,", None), ("pas le <em>budget</em>.", None)]),
 ("T'as vu le parrainage Hello bank ?", [("T'as vu", None), ("le <em>parrainage</em>", None), ("Hello bank&nbsp;?", None)]),
 ("Une prime de bienvenue de quatre-vingts euros, si tu remplis les conditions. Offre jusqu'au onze janvier.",
  [("Une <em>prime</em>", None), ("de bienvenue,", None), ("si tu remplis", None), ("les <em>conditions</em>.", None), ("Offre jusqu'au", None), ("<em>11 janvier</em>.", None)]),
 ("Une fois client, parraine tes amis : vingt euros par ami qui remplit les conditions.", [("Une fois <em>client</em>,", None), ("tu peux <em>parrainer</em>", None), ("tes amis,", None), ("sous <em>conditions</em>.", None)]),
 ("Tu veux ouvrir chez Hello bank ? Je peux te parrainer : écris-moi.", [("Tu veux ouvrir", None), ("chez Hello bank&nbsp;?", None), ("Je peux", None), ("te <em>parrainer</em> :", None), ("<em>écris-moi</em>.", None)]),
]
SPLITS = [(0.02, 6.06), (7.02, 8.49), (9.05, 14.69), (15.22, 19.46), (19.93, 22.85)]
MINLEN = 0.9
GAP = 0.14
TAIL = 1.2
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'wide'},
 {'who': 'M', 'M': 'talk', 'P': 'think', 'shot': 'M', 'lbl': False},
 {'who': 'M', 'M': 'point', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'hip', 'P': 'cool', 'shot': 'P', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'wide', 'lbl': False},
]
JS = duo_js(DUO_LINES, bg=0x4a3418)
ROOT = ':root{--bg:#4a3418}'

CSS = '''
#sub{left:60px;width:860px;font-size:86px}
.ment{position:absolute;left:150px;top:208px;width:760px;padding:10px 18px 12px;border-radius:18px;background:rgba(8,8,10,.85);border:2px solid rgba(255,255,255,.35);text-align:center;z-index:8;line-height:1.28}
.ment b{display:block;font:800 27px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 23px 'Inter',sans-serif;color:#ffd23f;white-space:nowrap}
.hook{top:300px;font-size:74px;left:70px;width:860px}
.ok{position:absolute;left:480px;top:560px;width:430px;padding:26px 0 24px;border-radius:34px;background:#fff;color:#111;text-align:center;box-shadow:0 16px 0 rgba(0,0,0,.35),0 30px 80px rgba(0,0,0,.55)}
.ok .t{font:900 30px 'Inter',sans-serif;letter-spacing:3px;color:#6b7280}
.ok .p{font:900 58px/1.1 'Inter','Arial Black',sans-serif;letter-spacing:-2px;color:#0f766e}
.ok .c{display:inline-block;width:110px;height:110px;border-radius:50%;background:#16a34a;color:#fff;font:900 76px/110px 'Inter',sans-serif;margin-top:6px}
.ok .x{margin-top:12px;font:800 25px 'Inter',sans-serif;color:#111;background:#ffd23f;display:inline-block;padding:6px 18px;border-radius:12px}
.cmp{position:absolute;top:300px;padding:22px 0 20px;border-radius:30px;background:#fff;color:#111;text-align:center;box-shadow:0 16px 0 rgba(0,0,0,.35),0 30px 80px rgba(0,0,0,.55)}
.cmp .t{font:900 34px 'Inter',sans-serif;letter-spacing:2px}
.cmp .p{font:900 120px 'Inter','Arial Black',sans-serif;letter-spacing:-3px;line-height:1.05}
.cmp .x{font:800 30px 'Inter',sans-serif;color:#4b5563}
.tl{position:absolute;left:90px;top:300px;width:820px;padding:20px 26px;border-radius:30px;background:#fff;color:#111;box-shadow:0 16px 0 rgba(0,0,0,.35),0 30px 80px rgba(0,0,0,.55)}
.tl .r{display:flex;align-items:center;gap:22px;padding:12px 0;border-bottom:3px dashed #e5e7eb}
.tl .r:last-child{border-bottom:0}
.tl .a{flex:0 0 90px;width:90px;height:90px;border-radius:50%;background:#e5322d;color:#fff;text-align:center;font:900 56px/90px 'Inter','Arial Black',sans-serif}
.tl .w{font:900 40px/1.2 'Inter',sans-serif;color:#111}
.tl .w b{display:block;font:800 28px 'Inter',sans-serif;color:#0f766e}
.tl .h{font:900 30px 'Inter',sans-serif;letter-spacing:2px;color:#6b7280;text-align:center;padding-bottom:6px}
.qbox{position:absolute;left:90px;top:300px;width:820px;padding:30px 30px 34px;border-radius:40px;background:#ffd23f;color:#111;text-align:center;box-shadow:0 16px 0 rgba(0,0,0,.35)}
.qbox .q{font:900 72px/1.08 'Inter','Arial Black',sans-serif;letter-spacing:-1px}
.qbox .c{margin-top:16px;display:inline-block;padding:10px 26px;border-radius:30px;background:#111;color:#fff;font:800 38px 'Inter',sans-serif}
.chat{position:absolute;left:90px;top:300px;width:820px;padding:26px 26px 22px;border-radius:40px;background:#fff;color:#111;box-shadow:0 22px 0 rgba(0,0,0,.35),0 40px 100px rgba(0,0,0,.6)}
.chat .hd{font:800 26px 'Inter',sans-serif;color:#6b7280;letter-spacing:2px;text-align:center;padding-bottom:12px;border-bottom:2px solid #eee}
.chat .m{margin:14px 0 0 auto;width:max-content;padding:14px 26px;border-radius:30px 30px 8px 30px;background:#2563eb;color:#fff;font:800 44px 'Inter',sans-serif}
.chat .y{margin:14px auto 0 0;width:max-content;padding:14px 26px;border-radius:30px 30px 30px 8px;background:#f1f1f1;color:#111;font:800 44px 'Inter',sans-serif}
.chat .pill{margin:16px auto 0;width:max-content;padding:8px 22px;border-radius:30px;background:#111;color:#ffd23f;font:800 30px 'Inter',sans-serif}
.chat .x{margin-top:14px;font:600 22px/1.35 'Inter',sans-serif;color:#6b7280}
'''

COND = ('<b>Offre soumise à conditions.</b> Parrainage Hello bank : offre jusqu\'au 11/01/2027, conditions lues le 19/12/2026 sur hellobank.fr. Histoire inventée, personnages dessinés. <b>Lien de parrainage : je touche une prime.</b>')
BODY = duo_body("CAMILLE", "YANIS") + '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0">
   <div class="hook" style="font-size:64px;top:300px">Parrainage <em>Hello bank</em></div>
   <div class="qbox" style="top:470px" data-g="0.0"><div class="q" style="font-size:62px">Un cousin, Noël…<br>et pas de budget ?</div><div class="c" style="font-size:30px">IMAGINE · HISTOIRE INVENTÉE</div></div>
  </div>
  <div class="scene" data-s="1" data-in="pop">
   <div class="tag" style="left:110px;top:340px;font-size:74px" data-g="1.0" data-fx="stamp">T'AS VU LE<br>PARRAINAGE ?</div>
  </div>
  <div class="scene" data-s="2" data-in="pop">
   <div class="tl"><div class="h">LE PRINCIPE</div>
    <div class="r" data-g="2.0" data-fx="left"><div class="a">1</div><div class="w">Offre de bienvenue<b>pour un 1er compte, sous conditions</b></div></div>
    <div class="r" data-g="2.4" data-fx="left"><div class="a">2</div><div class="w">Conditions<b>à lire sur le site officiel</b></div></div>
    <div class="r" data-g="2.7" data-fx="left"><div class="a">3</div><div class="w">Offre jusqu'au 11/01<b>à 15 h seulement</b></div></div>
   </div>
  </div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="cmp" style="left:140px;top:330px;width:800px" data-g="3.0" data-fx="pop"><div class="t">ET UNE FOIS CLIENT</div><div class="p" style="font-size:72px;line-height:1.15" data-g="3.1" data-fx="stamp">tu peux parrainer<br>tes amis</div><div class="x">par ami qui remplit les conditions</div></div>
  </div>
  <div class="scene" data-s="4" data-in="pop" style="z-index:7">
   <div class="chat" data-g="4.0" data-fx="up"><div class="hd">MESSAGE PRIVÉ</div>
    <div class="y" data-g="4.1" data-fx="left">Tu peux me parrainer ?</div>
    <div class="m" data-g="4.5" data-fx="right">Oui, écris-moi 🤝</div>
    <div class="x" style="font-size:38px;line-height:1.3;color:#222">''' + COND + '''</div></div>
  </div>
'''
