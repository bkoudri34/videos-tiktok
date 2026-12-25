import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo import *
# Vidéo QG du 25/12/2026 : Fortuneo, scénario S4 « Pourquoi la banque s'en occupe », style D (mannequins blancs 3D), décor parc (fond vert sapin). Voix : Clémence (gradium) seule.
# Sources (lues le 25/12/2026) : https://www.fortuneo.fr/parrainage : parrain 90 € (Fosfo) / 150 € (Gold), offre du 01/12 au 31/12/2026. Montant dit à l'oral seulement, dans la phrase de fin.
NAME = 'qg_fortuneo9'
TITLE = 'QG Fortuneo S4 pourquoi une banque parraine parc'
HEAD = THREE
LINES = [
 ("Le parrainage Fortuneo : pourquoi une banque s'en occupe ?", [("Le <em>parrainage</em>", None), ("Fortuneo&nbsp;:", None), ("pourquoi une banque", None), ("s'en occupe&nbsp;?", None)]),
 ("Se faire connaître coûte cher : pub, affiches, partout.", [("Se faire connaître", None), ("coûte <em>cher</em>&nbsp;:", None), ("pub, affiches,", None), ("partout.", None)]),
 ("Le parrainage, c'est sa façon de remercier ceux qui la recommandent.", [("Le <em>parrainage</em>,", None), ("sa façon", None), ("de <em>remercier</em>", None), ("ceux qui", None), ("la recommandent.", None)]),
 ("Et elle espère que tu restes.", [("Et elle espère", None), ("que tu <em>restes</em>.", None)]),
 ("Si tu veux ouvrir chez Fortuneo, je peux te parrainer : écris-moi.", [("Si tu veux ouvrir", None), ("chez Fortuneo,", None), ("je peux", None), ("te <em>parrainer</em>&nbsp;:", None), ("<em>écris-moi</em>.", None)]),
 ("Une fois client, toi aussi tu pourras parrainer tes amis : jusqu'à cent cinquante euros par ami qui remplit les conditions.", [("Une fois <em>client</em>,", None), ("toi aussi", None), ("tu pourras parrainer", None), ("tes amis,", None), ("par ami qui", None), ("remplit les <em>conditions</em>.", None)]),
]
MINLEN = 0.9
GAP = 0.14
TAIL = 1.2
DUO_LINES = [
 {'who': 'M', 'M': 'talk', 'P': 'think', 'shot': 'wide'},
 {'who': 'M', 'M': 'point', 'P': 'shock', 'shot': 'M', 'lbl': False},
 {'who': 'M', 'M': 'hip', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'cool', 'shot': 'P', 'lbl': False},
 {'who': 'M', 'M': 'point', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'M', 'M': 'cool', 'P': 'head', 'shot': 'wide', 'lbl': False},
]
JS = duo_js(DUO_LINES, bg=0x14392a)
ROOT = ':root{--bg:#14392a}'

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

COND = ('<b>Offre soumise à conditions.</b> Offre jusqu\'au 31/12/2026. Personnages en 3D. <b>Lien de parrainage : je touche une prime.</b>')
BODY = duo_body("LÉA", "NOAH") + '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0">
   <div class="hook" style="font-size:64px;top:300px">Parrainage <em>Fortuneo</em></div>
   <div class="qbox" style="top:470px"><div class="q" style="font-size:66px">Pourquoi une banque<br>s'en occupe ?</div></div>
  </div>
  <div class="scene" data-s="1" data-in="pop">
   <div class="tag" style="left:110px;top:340px;font-size:78px" data-g="1.0" data-fx="stamp">SE FAIRE<br>CONNAÎTRE<br>COÛTE CHER</div>
   <div class="tag" style="left:150px;top:700px;font-size:56px" data-g="1.2" data-fx="pop">PUB · AFFICHES</div>
  </div>
  <div class="scene" data-s="2" data-in="pop">
   <div class="tl"><div class="h">LE PARRAINAGE, C'EST…</div>
    <div class="r" data-g="2.0" data-fx="left"><div class="a">1</div><div class="w">Un merci<b>à ceux qui recommandent</b></div></div>
   </div>
  </div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="ok" style="left:150px;top:380px;width:780px" data-g="3.0" data-fx="pop"><div class="t">ELLE ESPÈRE QUE</div><div class="p" style="font-size:80px">tu restes</div><div class="c">✓</div></div>
  </div>
  <div class="scene" data-s="4" data-in="pop" style="z-index:7">
   <div class="chat" data-g="4.0" data-fx="up"><div class="hd">MESSAGE PRIVÉ</div>
    <div class="y" data-g="4.1" data-fx="left">Tu peux me parrainer ?</div>
    <div class="m" data-g="4.3" data-fx="right">Oui, écris-moi 🤝</div></div>
  </div>
  <div class="scene" data-s="5" data-in="pop" style="z-index:7">
   <div class="cmp" style="left:110px;top:330px;width:860px" data-g="5.0" data-fx="pop"><div class="t">ET UNE FOIS CLIENT</div><div class="p" style="font-size:72px;line-height:1.15" data-g="5.1" data-fx="stamp">toi aussi,<br>tu peux parrainer</div><div class="x">par ami qui remplit les conditions</div>
    <div class="x" style="font-size:38px;line-height:1.3;color:#222;padding:10px 24px 0">''' + COND + '''</div></div>
  </div>
'''
