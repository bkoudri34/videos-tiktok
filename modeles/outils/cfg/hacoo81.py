import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
from hacoo_items import icon
# Hacoo, 07/12/2026, vidéo du soir (compte affiliation, tâche de 16:30, publication programmée à 21:00) - style T « Tuto illustré »,
# accent ocre moutarde. Sujet R retours : « Remboursement ? Lis ça avant de cliquer » : le bouton « demander un remboursement »
# cliqué à la légère -> des utilisateurs racontent un compte bloqué après des demandes à répétition (témoignages, rien d'autre)
# -> le bon réflexe avant : les avis avec photos -> ça ne va pas quand même : seconde main -> avant de valider : le code promo
# dans la case code promo -> ligne « ✔ Code promo : -14 % » (le seul ralenti) -> carte de fin.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacoo » seulement à l'oral (« l'appli Hacou », « code promo Hacou huit cent quarante-six »).
# Voix : Speko Hélène (inworld, inworld-tts-2), speed 1.08, une synthèse par réplique, réplique 7 refaite une fois
# (« Moins quatorze » compris « Moi, quatorze » -> « Tu as moins quatorze pour cent ») ; silences internes plafonnés à 0,16 s,
# atempo 1.1, -19 LUFS, recollées avec 0,2 s au début et 0,35 s entre elles (SPLITS).
NAME = 'hacoo81'
TITLE = 'Tuto remboursement ocre moutarde'
CODE = '<u>HACOO846</u>'
LINES = [
 ("Sur l'appli Hacou, avec le code promo Hacou huit cent quarante-six : évite quand même ça.", [("Sur l'appli,", "Sur l'appli Akou,"), ("avec le <i>code promo</i>", "avec le code promo Akou"), (CODE + "&nbsp;:", "huit cent quarante-six :"), ("évite quand même", None), ("<em>ça.</em>", None)]),
 ("Le remboursement demandé à la légère.", [("Le remboursement", None), ("demandé", None), ("<em>à&nbsp;la&nbsp;légère.</em>", None)]),
 ("Des utilisateurs racontent que leur compte a été bloqué après des demandes à répétition.", [("Des utilisateurs", None), ("<i>racontent</i>", None), ("que leur compte", None), ("a été <em>bloqué</em>", None), ("après des demandes", None), ("<i>à répétition.</i>", None)]),
 ("Le bon réflexe, c'est avant : regarde les avis avec photos.", [("Le bon réflexe,", None), ("c'est <em>avant&nbsp;:</em>", None), ("regarde les avis", None), ("<em>avec&nbsp;photos.</em>", None)]),
 ("Ça ne te va pas quand même ? Revends-le en seconde main.", [("Ça ne te va pas", None), ("quand même&nbsp;?", None), ("Revends-le", None), ("en <em>seconde&nbsp;main.</em>", None)]),
 ("Et avant de valider : code promo Hacou huit cent quarante-six, dans la case code promo.", [("Et <em>avant</em> de valider :", None), ("<i>code promo</i>", "code promo Akou"), (CODE + ",", "huit cent quarante-six,"), ("dans la case", None), ("<em>code&nbsp;promo.</em>", None)]),
 ("Tu as moins quatorze pour cent sur ta commande, selon les conditions de l'appli. Enregistre la vidéo, les liens tendance sont en bio.", [("Tu as <em>-14&nbsp;%</em>", "Tu as moins quatorze pour cent"), ("sur ta commande,", None), ("selon les conditions", None), ("de l'appli.", None), ("<em>Enregistre</em> la vidéo,", None), ("les liens tendance", None), ("sont <i>en bio.</i>", None)]),
]
SPLITS = [(0.2, 4.404), (4.754, 6.319), (6.669, 10.183), (10.533, 13.113), (13.463, 15.46), (15.81, 19.718), (20.068, 25.433)]
MINLEN = 1.8
GAP = 0.26
TAIL = 2.4

AC = '#c8871a'
CSS = '''
#bgtex{background:linear-gradient(rgba(200,135,26,.11) 2px,transparent 2px) 0 0/100% 64px,#fbf8f1 !important}
.ttl em{color:#c8871a}
.ttl mark{background:#ffd27a}
#sub em{background:#ffd27a}
#sub u{display:inline-block;text-decoration:none;background:#fff;border:6px solid #111;border-radius:14px;padding:0 16px 4px;font-family:'Archivo Black','Arial Black',sans-serif;font-weight:400;letter-spacing:4px;box-shadow:6px 6px 0 #c8871a}
.note.b{color:#a56a08}
.cc{position:absolute;left:0;width:1080px;text-align:center;z-index:3}
.cc .bx{display:inline-block;background:#fff;border:7px solid #111;border-radius:28px;padding:10px 40px 16px;box-shadow:10px 12px 0 #c8871a;white-space:nowrap}
.cc .k{font:900 34px Inter;letter-spacing:3px}
.cc .c{font:400 96px/1.1 'Archivo Black','Arial Black',sans-serif;letter-spacing:8px}
.rb{position:absolute;display:flex;align-items:center;justify-content:center;height:116px;padding:0 36px;border-radius:60px;background:#fff;border:7px solid #111;font:900 42px Inter;white-space:nowrap;box-shadow:8px 10px 0 #111}
.qm{position:absolute;font:700 220px 'Comic Relief',cursive;color:#c8871a;line-height:1}
.tag{position:absolute;padding:10px 30px;border:6px solid #111;border-radius:18px;background:#ffd27a;font:900 44px Inter;white-space:nowrap;box-shadow:6px 8px 0 #111}
.quo{position:absolute;padding:16px 30px;border:5px solid #111;border-radius:30px;background:#fff;font:700 42px 'Comic Relief',cursive;white-space:nowrap}
.rev{position:absolute;width:420px;padding:20px 24px;border:6px solid #111;border-radius:26px;background:#fff;box-shadow:8px 10px 0 #c8871a}
.rev .st{font:900 44px Inter;color:#c8871a;letter-spacing:4px}
.rev .ph{margin-top:12px;height:180px;border:5px solid #111;border-radius:16px;background:#f3ead7;display:flex;align-items:center;justify-content:center}
.rev .ln{margin-top:14px;height:20px;border-radius:10px;background:#ddd5c4}
.rev .ln.s{width:60%}
.pap{position:absolute;left:170px;width:740px;padding:30px 40px;background:#fff;border:6px solid #111;border-radius:34px;box-shadow:10px 12px 0 #c8871a}
.pap .t{font:900 40px Inter;margin-bottom:16px}
.pap .r{height:56px;border-radius:14px;background:#efe8d8;margin-bottom:12px}
.pap .k{margin-top:16px;font:900 30px Inter;letter-spacing:3px;color:#a56a08}
.pap .fr{display:flex;gap:16px;margin-top:8px}
.pap .fr .field{flex:1;height:100px;font:400 60px 'Archivo Black','Arial Black',sans-serif;letter-spacing:5px}
.pap .ap{height:100px;padding:0 26px;border-radius:18px;background:#c8871a;color:#111;font:900 32px Inter;display:flex;align-items:center;border:5px solid #111}
.pap .pay{margin-top:18px;height:84px;border-radius:42px;background:#111;color:#fff;font:900 36px Inter;display:flex;align-items:center;justify-content:center}
.okl{position:absolute;left:0;width:1080px;text-align:center}
.okl span{display:inline-block;padding:10px 40px;border:7px solid #111;border-radius:26px;background:#d9f7dd;color:#166534;font:900 70px Inter;white-space:nowrap;box-shadow:8px 10px 0 #111}
.endw{top:420px !important}
.endw .c{font:400 120px/1.15 'Archivo Black','Arial Black',sans-serif !important;letter-spacing:6px;background:#ffd27a !important}
'''

LOCK = '''<g class="ink"><path d="M60 150 L60 95 Q60 20 140 20 Q220 20 220 95 L220 150"/><rect x="25" y="150" width="230" height="190" rx="28" style="fill:#ffd27a"/>
 <circle cx="140" cy="230" r="24" style="fill:#111"/><path d="M140 250 L140 295"/></g>'''
LOUPE = '''<g class="ink"><circle cx="95" cy="95" r="80" style="fill:rgba(255,255,255,.35)"/><path d="M152 152 L240 240" style="stroke-width:20"/></g>'''
BOX = '''<g class="ink"><path d="M20 110 L170 60 L320 110 L320 300 L170 350 L20 300 Z" style="fill:#e9c98f"/><path d="M20 110 L170 160 L320 110 M170 160 L170 350"/>
 <path d="M20 110 L-10 170 L140 220 L170 160 M320 110 L350 170 L200 220 L170 160" style="fill:#f1d9a8"/></g>'''
PHOTO = '<svg width="120" height="100" viewBox="0 0 120 100"><g class="ink"><path d="M10 85 L45 40 L70 70 L85 55 L112 85 Z" style="fill:#c8871a;stroke-width:5"/><circle cx="88" cy="25" r="12" style="stroke-width:5"/></g></svg>'
FINGER = '''<g class="ink"><path d="M40 260 L40 70 Q40 40 65 40 Q90 40 90 70 L90 150 Q90 130 112 130 Q134 130 134 152 L134 165 Q134 148 154 148 Q176 148 176 170 L176 240 Q176 300 120 310 L80 310 Q40 300 40 260 Z" style="fill:#fff"/></g>'''


def code(top, g=None, fx='pop'):
    a = f' data-g="{g}" data-fx="{fx}"' if g else ''
    return f'<div class="cc" style="top:{top}px"{a}><div class="bx"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div></div></div>'


BODY = '''
  <div class="scene" data-s="0">''' + title("Remboursement ?<br><mark>Lis ça avant</mark>", 200, size=84) + code(440) + '''
   ''' + svg(110, 700, 240, 470, GUY, 'ink', '0 0 240 470') + '''
   <div class="rb" style="left:320px;top:830px;transform:rotate(-3deg)" data-g="0.3" data-fx="pop">Demander un remboursement</div>
   ''' + svg(600, 930, 216, 350, FINGER, '', '0 0 216 350').replace('class="abs "', 'class="abs" data-g="0.3" data-fx="up"') + '''
   <div class="qm" style="left:820px;top:640px;transform:rotate(10deg)" data-g="0.4" data-fx="stamp">?</div></div>
  <div class="scene" data-s="1" data-in="pop">''' + title('Le remboursement<br><em>à la légère</em>', 220, size=76) + '''
   <div class="rb" style="left:200px;top:700px;transform:rotate(2deg)" data-g="1.0" data-fx="pop">Demander un remboursement</div>
   ''' + circle(150, 650, 780, 230, '1.1') + '''
   <div class="note" style="left:180px;top:1010px;transform:rotate(-3deg);font-size:62px" data-g="1.2" data-fx="pop">✖ « je clique, on verra »</div></div>
  <div class="scene" data-s="2" data-in="right">''' + title('Des utilisateurs<br><em>racontent…</em>', 210, size=76) + '''
   <div class="tag" style="left:110px;top:440px;transform:rotate(-4deg)" data-g="2.1" data-fx="stamp">témoignages</div>
   ''' + svg(370, 540, 340, 437, LOCK, '', '0 0 280 360').replace('class="abs "', 'class="abs" data-g="2.3" data-fx="stamp"') + '''
   <div class="quo" style="left:110px;top:1030px;transform:rotate(-2deg)" data-g="2.3" data-fx="pop">« compte bloqué »</div>
   <div class="quo" style="left:330px;top:1160px;transform:rotate(3deg)" data-g="2.5" data-fx="pop">« demandes à répétition »</div></div>
  <div class="scene" data-s="3" data-in="left">''' + title('Le bon réflexe :<br><em>avant</em> de commander', 210, size=72) + '''
   <div class="rev" style="left:90px;top:470px;transform:rotate(-3deg)" data-g="3.2" data-fx="up"><div class="st">★★★★★</div><div class="ph">''' + PHOTO + '''</div><div class="ln"></div><div class="ln s"></div></div>
   <div class="rev" style="left:570px;top:560px;transform:rotate(3deg)" data-g="3.2" data-fx="up"><div class="st">★★★★☆</div><div class="ph">''' + PHOTO + '''</div><div class="ln"></div><div class="ln s"></div></div>
   ''' + svg(600, 820, 250, 250, LOUPE, '', '0 0 250 250').replace('class="abs "', 'class="abs" data-g="3.3" data-fx="pop"') + '''
   <div class="note" style="left:140px;top:1110px;transform:rotate(-3deg);font-size:60px" data-g="3.3" data-fx="pop">✔ les avis avec photos</div></div>
  <div class="scene" data-s="4" data-in="up">''' + title('Ça ne te va pas ?', 230, size=80) + '''
   <div class="abs" style="left:110px;top:520px;transform:rotate(-6deg)" data-g="4.0" data-fx="pop">''' + icon('Pyjama', 300) + '''</div>
   ''' + arrow(380, 640, 260, 120, 'M10 70 Q130 0 240 60 M200 30 L240 60 L195 90', '4.2') + '''
   ''' + svg(640, 520, 340, 370, BOX, '', '-20 40 380 330').replace('class="abs "', 'class="abs" data-g="4.2" data-fx="stamp"') + '''
   <div class="tag" style="left:560px;top:930px;transform:rotate(3deg)" data-g="4.3" data-fx="stamp">seconde main</div>
   <div class="note" style="left:130px;top:1080px;transform:rotate(-3deg);font-size:58px" data-g="4.2" data-fx="pop">revends-le ✔</div></div>
  <div class="scene" data-s="5" data-in="pop">''' + title('<em>Avant</em> de valider', 220, size=80) + '''
   <div class="pap" style="top:360px" data-g="5.0" data-fx="up"><div class="t">Ma commande</div><div class="r"></div><div class="r" style="width:70%"></div>
    <div class="k">CODE PROMO</div><div class="fr"><div class="field"><span data-g="5.2" data-fx="type">HACOO846</span></div><div class="ap">Appliquer</div></div>
    <div class="pay">Valider</div></div>
   ''' + circle(160, 630, 560, 170, '5.4') + '''
   <div class="note" style="left:120px;top:1060px;transform:rotate(-3deg);font-size:56px" data-g="5.4" data-fx="pop">la case code promo ↑</div></div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="okl" style="top:230px" data-g="6.0" data-fx="stamp" data-slow="6.0"><span>✔ Code promo : -14 %</span></div>
   <div class="endw" data-g="6.2" data-fx="up"><div class="k">CODE PROMO :</div><div class="c">HACOO846</div><div class="d">-14 % sur ta commande</div>
    <div class="b" data-g="6.5" data-fx="pop">liens des articles tendance en bio</div><div class="x">Offre soumise aux conditions de l'appli</div></div>
  </div>
'''
