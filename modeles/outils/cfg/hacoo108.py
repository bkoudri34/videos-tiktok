import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
# Hacoo, 26/12/2026, vidéo du soir (compte affiliation hzklink846, tâche « 1 vidéo Hacoo en plus », programmée 21:00) -
# style E « Écran d'appli en gros plan », jaune moutarde / bleu marine sur fond gris perle.
# Fiche de réserve « Vidéo 3 » du brief veille/briefs/2026-12-25.md : « Code copié-collé ? Gare à l'espace invisible » :
# téléphone DESSINÉ, le code collé dans la case avec un espace devant -> ATTENDS -> le piège (zoom sur l'espace, surligné rouge)
# -> 1 efface l'espace -> 2 deux lettres O -> 3 Appliquer + ligne « ✔ Code promo : -14 % » (le seul ralenti, sans montant)
# -> 4 seulement là : Payer + conditions -> carte de fin. On n'affirme pas que l'espace est la seule cause d'un refus.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacou » seulement à l'oral. Mentions au-dessus de y = 1540. Sans sujet R.
# Voix : Speko Etienne (cartesia), speed 1.08, une synthèse par réplique, silences coupés, atempo 1.06, -19 LUFS,
# 0,2 s au début et 0,3 s entre les répliques.
NAME = 'hacoo108'
TITLE = "Code copié-collé ? Gare à l'espace invisible, jaune moutarde / bleu marine"
ROOT = ':root{--bg:#eceef2}'
LINES = [
 ("Attends ! Code promo Hacou, huit cent quarante-six, collé dans l'appli Hacou ? Regarde le début de la case.",
  [("<em>Attends&nbsp;!</em>", "Attends !"), ("<i>Code promo</i> HACOO846,", "Code promo Hacou, huit cent quarante-six,"), ("collé dans l'appli&nbsp;?", "collé dans l'appli Hacou ?"),
   ("Regarde <em>le début</em>", "Regarde le début"), ("de la case.", None)]),
 ("Un copier-coller peut ajouter un espace devant le code.",
  [("Un copier-coller", None), ("peut ajouter", None), ("<em>un espace</em>", "un espace"), ("devant le code.", None)]),
 ("Un : efface l'espace, le code doit toucher le bord de la case.",
  [("<em>1</em> : efface l'espace,", "Un : efface l'espace,"), ("le code doit toucher", None), ("<em>le bord</em> de la case.", "le bord de la case.")]),
 ("Deux : vérifie, deux lettres O. Code promo Hacou, huit cent quarante-six.",
  [("<em>2</em> : vérifie,", "Deux : vérifie,"), ("<em>deux lettres O.</em>", "deux lettres O."), ("<i>Code promo</i> HACOO846.", "Code promo Hacou, huit cent quarante-six.")]),
 ("Trois : appliquer, et la ligne moins quatorze pour cent apparaît.",
  [("<em>3</em> : appliquer,", "Trois : appliquer,"), ("et la ligne <em>-14&nbsp;%</em>", "et la ligne moins quatorze pour cent"), ("apparaît.", None)]),
 ("Quatre : seulement là, tu paies. Moins quatorze pour cent, selon les conditions de l'appli.",
  [("<em>4</em> : seulement là,", "Quatre : seulement là,"), ("<em>tu paies.</em>", "tu paies."), ("<em>-14&nbsp;%</em>,", "Moins quatorze pour cent,"),
   ("selon les conditions", None), ("de l'appli.", None)]),
 ("Enregistre-la pour ta prochaine commande. Les liens des articles tendance sont en bio.",
  [("<em>Enregistre-la</em>", "Enregistre-la"), ("pour ta prochaine", None), ("commande.", None), ("Liens des articles", "Les liens des articles"), ("tendance <em>en bio.</em>", "tendance sont en bio.")]),
]
SPLITS = [(0.2, 6.13), (6.43, 8.97), (9.27, 12.66), (12.96, 17.41), (17.71, 20.78), (21.08, 25.27), (25.57, 29.76)]
GAP = 0.26
MINLEN = 1.8
TAIL = 1.5

B = '#1d2f6f'   # bleu marine
O = '#e0a10d'   # jaune moutarde
OD = '#9a6a00'  # moutarde foncée (texte sur fond clair)
BL = '#e8ecf7'
R = '#e11d48'
CF = "'Arial Black',Inter,sans-serif"
CSS = '''
body,#stage{background:#eceef2}
#bgtex{background:radial-gradient(circle at 1px 1px,rgba(29,47,111,.10) 2px,transparent 2.5px) 0 0/44px 44px,linear-gradient(160deg,#f7f7f8 0%,#ebebee 60%,#e0e1e6 100%)}
#vig{background:radial-gradient(120% 90% at 45% 45%,rgba(0,0,0,0) 62%,rgba(20,30,70,.15) 100%)}
.search .cur{background:''' + O + '''}
.rip{border-color:''' + O + '''}
#sub em{color:#ffd23f}
#sub i{color:#ffb86b}
.ap .hd{margin-bottom:22px}
.ap .row{height:110px;gap:14px}
.ap .row .ic{width:84px;height:84px;border-radius:20px;background:#f1f3f9;display:flex;align-items:center;justify-content:center;flex:none}
.ap .fr2{display:flex;gap:16px;align-items:center}
.ap .fr2 .fd{flex:1;position:relative;padding:0 18px}
.ap .ap2{height:104px;padding:0 24px;border-radius:24px;background:''' + B + ''';color:#fff;font:900 32px Inter;display:flex;align-items:center;white-space:nowrap}
.ap .fd.on{border-color:''' + O + ''';background:#fff8e6}
.ap .fd.bad{border-color:''' + R + ''';background:#fff1f2}
.ap .fd.good{border-color:#16a34a;background:#effaf3}
.ap .fd .cd{font:900 44px ''' + CF + ''';color:#0f172a;white-space:pre;letter-spacing:2px}
.ap .fd .cd b{color:''' + OD + ''';text-decoration:underline 5px;text-underline-offset:8px}
.ap .fd .sp{display:inline-block;width:40px;height:56px;vertical-align:-12px;background:rgba(225,29,72,.22);border-bottom:6px solid ''' + R + ''';margin-right:4px}
.ap .fd .ph0{font:700 34px Inter;color:#94a3b8}
.ap .fd .cr{display:inline-block;width:4px;height:52px;background:''' + O + ''';vertical-align:-10px;margin:0 2px}
.ap .paste{position:absolute;left:250px;top:-70px;padding:10px 22px;border-radius:14px;background:#0f172a;color:#fff;font:800 28px Inter;white-space:nowrap}
.ap .disc{margin-top:18px;height:96px;display:flex;align-items:center;font:900 36px Inter;color:#15803d;white-space:nowrap;background:#effaf3;border-radius:16px;padding:0 20px;border:3px solid #bfe6cc}
.ap .disc .p{margin-left:auto;font:900 42px Inter;color:#15803d}
.ap .btn{background:''' + B + '''}
.endc{background:#14214f}
.endc .c{background:#ffd23f;color:#0f172a;font:900 46px ''' + CF + ''';letter-spacing:2px}
.endc .b{color:#ffd98a}
.endc .sv{margin-top:18px;display:inline-block;padding:10px 26px;border-radius:30px;background:#fff;color:#14214f;font:900 30px/1.2 Inter}
.step{background:''' + B + '''}
.step b{color:#ffd23f}
.hook{position:absolute;left:70px;top:326px;padding:12px 26px;border-radius:22px;background:#fff;border:5px solid #0f172a;box-shadow:8px 8px 0 #0f172a;font:900 50px/1.12 Inter;color:#0f172a;z-index:8;white-space:nowrap}
.hook b{color:''' + R + '''}
.wait{position:absolute;padding:12px 30px;border-radius:24px;background:''' + O + ''';color:#0f172a;font:900 70px Inter;border:6px solid #0f172a;box-shadow:10px 10px 0 #0f172a;z-index:9;white-space:nowrap;transform:rotate(-5deg)}
.stk.code{background:#ffd23f;font:900 50px ''' + CF + ''';letter-spacing:2px}
.stk.ok{background:''' + B + ''';color:#fff}
.stk.gl{background:#fff;color:''' + B + '''}
.stk.no{background:#fff;color:''' + R + '''}
.ring{position:absolute;border:8px solid ''' + R + ''';border-radius:50%;z-index:9;transform:rotate(-3deg)}
.cond{font:700 32px/1.3 Inter;color:#14214f;border:3px solid ''' + B + '''}
'''


# icônes génériques d'objets (décor, aucun prix, aucune marque, aucun nombre d'articles)
def tee(c, s=70):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M34 14 L14 26 L22 44 L30 40 L30 88 L70 88 L70 40 L78 44 L86 26 L66 14 Q58 24 50 24 Q42 24 34 14 Z" '
            f'fill="{c}" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/></svg>')


def bag(c, s=70):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M36 36 Q36 16 50 16 Q64 16 64 36" fill="none" stroke="#0f172a" stroke-width="5"/>'
            f'<rect x="20" y="34" width="60" height="54" rx="10" fill="{c}" stroke="#0f172a" stroke-width="4"/></svg>')


ICS = ''.join(f'<span class="ic">{fn(c)}</span>' for fn, c in ((tee, B), (bag, O), (tee, '#7dd3fc')))


def scr(code='empty', disc=False, gd=None, paste=False):
    """Écran « Ma commande » dessiné, sans prix. code = empty | space | cut | oo | good."""
    if code == 'empty':
        f = '<div class="fd"><span class="ph0">Ajouter un code</span></div>'
    elif code == 'space':
        f = '<div class="fd bad"><span class="cr"></span><span class="sp"></span><span class="cd">HACOO846</span></div>'
    elif code == 'cut':
        f = '<div class="fd on"><span class="cr"></span><span class="cd">HACOO846</span></div>'
    elif code == 'oo':
        f = '<div class="fd on"><span class="cd">HAC<b>OO</b>846</span><span class="cr"></span></div>'
    else:
        f = '<div class="fd good"><span class="cd">HACOO846</span></div>'
    if paste:
        f = f.replace('</div>', '<span class="paste">Coller</span></div>', 1)
    d = ''
    if disc:
        a = f' data-g="{gd}" data-fx="right" data-slow="{gd}"' if gd else ''
        d = f'<div class="disc"{a}>✔ Code promo<span class="p">-14 %</span></div>'
    return phone(f'''<div class="hd">Ma commande</div>
     <div class="row">{ICS}</div>
     <div class="lb">Code promo</div>
     <div class="fr2">{f}<div class="ap2">Appliquer</div></div>{d}
     <div class="btn">Payer</div>''')


# coordonnées (stage) : champ code ≈ y 800..904 (FY 852), début du champ x ≈ 200..260 (l'espace), Appliquer ≈ x 655 ;
# Payer : sans ligne ≈ y 1050 ; avec la ligne -14 % ≈ y 1165.
FX, FY = 240, 852
AX, AY = 655, 852
PX, PY = 470, 1165
FULL = 'left:0;top:0;width:1080px;height:1920px'
BODY = search('code copié-collé&nbsp;?') + '''
  <div class="scene" data-s="0">''' + scr('space', paste=True) + '''
   <div class="hook">Code copié-collé&nbsp;?<br><b>Gare à l'espace invisible</b></div>
   <div class="wait" style="left:520px;top:1000px" data-g="0.0" data-fx="stamp">ATTENDS</div>
   <div class="stk code" style="left:70px;top:1150px;transform:rotate(-2deg)" data-g="0.0" data-fx="pop">CODE PROMO : HACOO846</div></div>
  <div class="scene" data-s="1" data-in="right"><div class="step">LE PIÈGE · <b>UN ESPACE</b></div><div class="zm" data-zg="1.0" data-zs="1.4" style="transform-origin:''' + f'{FX}px {FY}px' + '''">''' + scr('space') + '''
    <div class="ring" style="left:''' + str(FX - 80) + 'px;top:' + str(FY - 80) + '''px;width:150px;height:160px" data-g="1.1" data-fx="draw"></div></div>
   <div class="stk no" style="left:120px;top:1180px;transform:rotate(-3deg);font-size:54px" data-g="1.2" data-fx="stamp">↑ un espace&nbsp;!</div>
   <div class="stk gl" style="left:300px;top:1285px;transform:rotate(2deg);font-size:40px" data-g="1.3" data-fx="pop">invisible au premier coup d'œil</div></div>
  <div class="scene" data-s="2" data-in="left">''' + step(1, 4, "EFFACE L'ESPACE") + '''<div class="zm" data-zg="2.0" data-zs="1.3" style="transform-origin:''' + f'{FX}px {FY}px' + '''">''' + scr('space') + hand(FX - 10, FY, '2.0', (240, 400)) + '''
    <div class="abs" style="''' + FULL + '''" data-g="2.1" data-fx="fade">''' + scr('cut') + '''</div></div>
   <div class="stk ok" style="left:120px;top:1180px;transform:rotate(-3deg);font-size:50px" data-g="2.1" data-fx="stamp">✔ espace effacé</div>
   <div class="stk gl" style="left:330px;top:1285px;transform:rotate(2deg);font-size:40px" data-g="2.2" data-fx="pop">le code colle au bord</div></div>
  <div class="scene" data-s="3" data-in="right">''' + step(2, 4, 'DEUX LETTRES O') + '''<div class="zm" data-zg="3.0" data-zs="1.25" style="transform-origin:''' + f'{FX + 80}px {FY}px' + '''">''' + scr('oo') + '''</div>
   <div class="stk gl" style="left:150px;top:1160px;transform:rotate(-2deg);font-size:48px" data-g="3.1" data-fx="stamp">O = lettre · pas de zéro</div>
   <div class="stk code" style="left:70px;top:1265px;transform:rotate(2deg)" data-g="3.2" data-fx="pop">CODE PROMO : HACOO846</div></div>
  <div class="scene" data-s="4" data-in="pop">''' + step(3, 4, 'APPLIQUER') + '''<div class="zm" data-zg="4.1" data-zs="1.12" style="transform-origin:470px 1000px">''' + scr('oo') + hand(AX, AY, '4.0', (220, 400)) + '''
    <div class="abs" style="''' + FULL + '''" data-g="4.1" data-fx="fade">''' + scr('good', disc=True, gd='4.1') + '''</div></div>
   <div class="gain" style="left:540px;top:1230px;font-size:80px" data-g="4.2" data-fx="stamp">✔ -14 %</div></div>
  <div class="scene" data-s="5" data-in="right">''' + step(4, 4, 'SEULEMENT LÀ : PAYER') + scr('good', disc=True) + '''
   <div class="ring" style="left:230px;top:''' + str(PY - 70) + '''px;width:480px;height:140px;border-radius:70px" data-g="5.1" data-fx="draw"></div>
   <div class="stk ok" style="left:150px;top:1215px;transform:rotate(-2deg);font-size:48px" data-g="5.1" data-fx="stamp">ligne -14 % vue → Payer</div>
   <div class="cond" style="top:1312px;font-size:32px;white-space:nowrap" data-g="5.2" data-fx="fade">-14 % selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop">''' + scr('good', disc=True) + '''
   <div class="abs" style="inset:0;background:rgba(236,238,242,.92);z-index:7"></div>
   <div class="endc" style="top:430px;padding:44px 24px 40px" data-g="6.0" data-fx="up"><div class="k">✗ PAS D'ESPACE · ✓ DEUX O<br>✓ LIGNE -14 % · PUIS PAYER</div><div class="c">CODE PROMO : HACOO846</div><div class="d">-14 % sur ta commande<br>selon les conditions de l'appli</div><div class="b">liens des articles tendance en bio</div><div class="sv" data-g="6.1" data-fx="pop">ENREGISTRE-LA POUR<br>TA PROCHAINE COMMANDE</div></div></div>
'''
