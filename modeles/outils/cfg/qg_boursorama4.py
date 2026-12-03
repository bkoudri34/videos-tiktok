import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
import json as _json, pathlib as _pl
# Vidéos QG, 03/12/2026 : BoursoBank, format F16 « Quand est-ce que je suis payé ? » (ta prime arrive quand ?).
# Style D2 « Duo dessiné » (personnages blancs au trait), variante « papier pêche à pois » : fond pêche à pois terracotta,
# sablier dessiné ; accessoires nouveaux (qg_duo2d.js, copie de duo2d.js) : le connaisseur (M) en bonnet bleu à pompon et nœud
# papillon orange, l'impatient (P) sans chignon, avec lunettes rondes et écharpe orange.
# Source : https://www.boursobank.com/bon-plan/parrainage-boursobank (consultée le 03/12/2026, « Détails des conditions ») :
#  filleul, prime maximale de 180 € (1re ouverture d'un compte individuel) = 20 € ouverture (au plus tard 2 mois après l'ouverture
#  effective) + jusqu'à 40 € selon le 1er versement (crédités dans les 7 jours suivant le versement, au plus tard 2 mois)
#  + jusqu'à 40 € pour 1 opération carte par mois pendant 3 mois (crédités dans les 7 jours suivant chaque condition, au plus tard
#  le mois suivant) + 80 € EasyMove (formulaire signé dans le mois, versés au plus tard 60 jours après la signature) ;
#  clôture dans les 24 mois : Boursorama peut reprendre les primes.
# Règles anti-bannissement : AUCUN montant, ni écrit ni dit (2e version, conseil du gardien), bandeau de mentions permanent,
# appel à l'action unique à la fin, puis question à commenter en dernier ; pas de virement ni de solde.
# Voix : l'impatient = Mathieu (inworld-tts-2, +6/+7 dB, atempo 1.0) ; connaisseur = Louis (smallest lightning_v3.1_pro,
# 1er test, atempo 0.86-0.92, -2/-3 dB) ; une synthèse par réplique, assemblées avec 0,6 s entre répliques.
NAME = 'qg_boursorama4'
TITLE = 'QG BoursoBank ta prime arrive quand'
LINES = [
 ("Parrainage BoursoBank : ma prime, elle arrive quand ?",
  [("<em>Parrainage BoursoBank</em>", None), ("ma prime,", None), ("elle arrive <i>quand&nbsp;?</i>", None)]),
 ("Elle arrive en quatre fois. Celle de l'ouverture : deux mois maximum.",
  [("Elle arrive", None), ("en <i>4 fois</i>.", None), ("Celle de l'<em>ouverture</em>&nbsp;:", None), ("<i>2 mois</i> maximum.", None)]),
 ("Et pour le premier versement ?",
  [("Et pour le 1er", None), ("<em>versement</em>&nbsp;?", None)]),
 ("Sous sept jours. Pareil après chaque mois de carte.",
  [("Sous <i>7 jours</i>.", None), ("Pareil après", None), ("chaque mois", None), ("de <em>carte</em>.", None)]),
 ("Et le transfert Easy Move ?",
  [("Et le transfert", None), ("<em>EasyMove</em>&nbsp;?", None)]),
 ("Soixante jours maximum après ta signature. Et ne ferme pas le compte avant deux ans.",
  [("<i>60 jours</i> maximum", None), ("après ta signature.", None), ("Et ne ferme pas", None), ("le compte", None), ("avant <em>2 ans</em>.", None)]),
 ("Et si tu veux que je te parraine, écris-moi en privé.",
  [("Et si tu veux", None), ("que je te parraine,", None), ("écris-moi", None), ("en <em>privé</em>.", None)]),
 ("Et toi, tu en es à quelle étape ? Dis-le en commentaire.",
  [("Et toi,", None), ("tu en es", None), ("à quelle <i>étape&nbsp;?</i>", None), ("Dis-le en", None), ("<em>commentaire</em>.", None)]),
]
SPLITS = [(0.0, 2.817), (3.417, 6.692), (7.292, 8.467), (9.067, 11.861), (12.461, 13.654), (14.254, 18.73), (19.33, 22.22), (22.82, 25.647)]
GAP = 0.16
MINLEN = 0.9
TAIL = 2.0
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P'},
 {'who': 'M', 'M': 'point', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'head', 'shot': 'P'},
 {'who': 'M', 'M': 'hip', 'P': 'shock', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'talk', 'shot': 'wide', 'lbl': False},
]
JS = ('const CAM=0.3;const DUO=' + _json.dumps({'lines': DUO_LINES, 'bun': False, 'hat': 'beanie', 'cap': '#3d7dd8', 'bow': '#f08a24',
      'glasses': True, 'scarf': '#f08a24'}) + ';\n' + (_pl.Path(__file__).resolve().parent.parent / 'qg_duo2d.js').read_text())

CSS = '''
html,body,#stage{background:#fbeee6}
#bgtex{background:radial-gradient(circle,rgba(196,98,62,.22) 3px,transparent 3.5px) 0 0/52px 52px,#fbeee6}
#vig{background:radial-gradient(120% 90% at 50% 45%,rgba(0,0,0,0) 60%,rgba(120,50,20,.14) 100%)}
#sub{-webkit-text-stroke:14px #fbeee6;top:1372px;font-size:78px}
#sub i{text-transform:none}
.ment{position:absolute;left:150px;top:206px;width:760px;padding:9px 16px 11px;border-radius:16px;background:#111;border:3px solid #111;text-align:center;z-index:9;line-height:1.25;box-shadow:5px 6px 0 rgba(0,0,0,.25)}
.ment b{display:block;font:800 26px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 23px 'Inter',sans-serif;color:#ffb35c;white-space:nowrap}
.hook{top:330px;left:70px;width:840px;font-size:86px}
.hook mark{display:inline-block;margin:6px 0;background:#ffd166}
.hook small{display:block;font:700 54px 'Comic Relief','Comic Sans MS',cursive;color:#d1495b;text-transform:none;margin-top:14px;transform:rotate(-2deg)}
.sand{position:absolute;left:465px;top:690px;width:150px;height:150px;font-size:96px;line-height:150px;text-align:center;border-radius:50%;background:#fff;border:6px solid #111;box-shadow:7px 8px 0 #111}
.pz{position:absolute;padding:10px 22px;border:5px solid #111;border-radius:18px;background:#fff;font:900 40px 'Inter',sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.pz b{display:inline-block;width:52px;height:52px;margin-right:12px;border-radius:50%;background:#f08a24;color:#fff;text-align:center;line-height:52px;font-size:34px}
.small{position:absolute;font:700 40px 'Comic Relief','Comic Sans MS',cursive;color:#d1495b;white-space:nowrap}
.tl{position:absolute;left:70px;top:320px;width:840px;padding:18px 24px 16px;border:6px solid #111;border-radius:28px;background:#fff;box-shadow:9px 11px 0 #111}
.tl .h{font:900 30px 'Inter',sans-serif;letter-spacing:2px;margin-bottom:6px}
.tl .r{display:flex;align-items:center;margin:8px 0;font:800 32px/1.2 'Inter',sans-serif;white-space:nowrap}
.tl .r .n{flex:0 0 46px;height:46px;border-radius:50%;background:#111;color:#fff;text-align:center;line-height:46px;font-size:28px;margin-right:14px}
.tl .r .w{flex:1}
.tl .r .d{padding:4px 14px;border-radius:12px;background:#ffd166;border:3px solid #111;font:900 30px 'Inter',sans-serif}
.tl .r.on .n{background:#f08a24}
.tl .src{margin-top:8px;font:600 21px 'Inter',sans-serif;color:#666}
.stamp{position:absolute;padding:8px 20px;border:5px solid #d1495b;border-radius:14px;color:#d1495b;background:rgba(255,255,255,.92);font:900 31px 'Inter',sans-serif;white-space:nowrap;transform:rotate(-3deg)}
.cmt{position:absolute;left:90px;top:340px;width:800px;padding:20px 26px;border:6px solid #111;border-radius:30px;background:#ffd166;box-shadow:9px 11px 0 #111;font:900 46px/1.2 'Inter',sans-serif;color:#111;text-align:center}
.chat{position:absolute;left:110px;top:330px;width:780px;padding:18px 22px 16px;border:6px solid #111;border-radius:34px;background:#fff;box-shadow:9px 11px 0 #111}
.chat .hd{font:800 24px 'Inter',sans-serif;color:#777;letter-spacing:2px;text-align:center;padding-bottom:8px;border-bottom:2px solid #eee}
.chat .m{margin:12px 0 0 auto;width:max-content;padding:10px 24px;border-radius:28px 28px 8px 28px;background:#f08a24;color:#fff;font:900 40px 'Inter',sans-serif}
.chat .y{margin:12px auto 0 0;width:max-content;padding:10px 24px;border-radius:28px 28px 28px 8px;background:#f1ece8;color:#111;font:800 38px 'Inter',sans-serif}
'''

TL_ROWS = [
 ('1', 'Ouverture du compte', 'max 2 mois'),
 ('2', '1er versement', 'sous 7 jours'),
 ('3', '1 paiement carte / mois × 3', 'sous 7 jours'),
 ('4', 'EasyMove signé', 'max 60 jours'),
]


def tl(scene, upto, on, g0):
    rows = ''
    for k, (n, w, d) in enumerate(TL_ROWS[:upto]):
        cls = 'r on' if n in on else 'r'
        fx = f' data-g="{scene}.{g0 + (1 if k >= upto - 1 else 0)}" data-fx="left"' if n in on else ''
        rows += f'<div class="{cls}"{fx}><div class="n">{n}</div><div class="w">{w}</div><div class="d">{d}</div></div>'
    return (f'<div class="tl" data-g="{scene}.0" data-fx="up"><div class="h">TA PRIME BOURSOBANK, EN 4 TEMPS</div>{rows}'
            '<div class="src">délais des conditions BoursoBank, lues le 03/12/2026</div></div>')


BODY = duo2d_body("LE CONNAISSEUR", "L'IMPATIENT") + '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0"><div class="hook">Parrainage<br><mark>BoursoBank</mark><small>ma prime arrive quand ?</small></div><div class="sand">⏳</div></div>
  <div class="scene" data-s="1" data-in="pop">
   <div class="pz" style="left:90px;top:330px" data-g="1.0" data-fx="pop"><b>1</b>ouverture</div>
   <div class="pz" style="left:430px;top:330px" data-g="1.0" data-fx="pop"><b>2</b>1er versement</div>
   <div class="pz" style="left:90px;top:440px" data-g="1.1" data-fx="pop"><b>3</b>carte × 3 mois</div>
   <div class="pz" style="left:500px;top:440px" data-g="1.1" data-fx="pop"><b>4</b>EasyMove</div>
   <div class="small" style="left:150px;top:550px;transform:rotate(-2deg)" data-g="1.1" data-fx="stamp">prime si conditions remplies</div>
  </div>
  <div class="scene" data-s="2" data-in="pop"><div class="tag" style="left:210px;top:330px;font-size:60px" data-g="2.0" data-fx="stamp">1er VERSEMENT ?</div></div>
  <div class="scene" data-s="3" data-in="pop">''' + tl(3, 3, ('2', '3'), 0) + '''</div>
  <div class="scene" data-s="4" data-in="pop"><div class="tag" style="left:150px;top:330px;font-size:58px" data-g="4.1" data-fx="stamp">ET EASYMOVE ?</div></div>
  <div class="scene" data-s="5" data-in="pop">''' + tl(5, 4, ('4',), 0) + '''
   <div class="stamp" style="left:90px;top:684px;text-align:center;line-height:1.2" data-g="5.2" data-fx="stamp">fermé avant 24 mois ?<br>la banque peut reprendre les primes</div></div>
  <div class="scene" data-s="7" data-in="pop" style="z-index:7">
   <div class="cmt" data-g="7.0" data-fx="up">💬 Tu en es à quelle étape ?<br><u>Dis-le en commentaire</u></div>
  </div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="chat" data-g="6.0" data-fx="up"><div class="hd">message privé</div>
    <div class="m">Je peux avoir ton lien ?</div>
    <div class="y" data-g="6.2" data-fx="pop">Bien sûr, écris-moi 🤝</div></div>
  </div>
'''
