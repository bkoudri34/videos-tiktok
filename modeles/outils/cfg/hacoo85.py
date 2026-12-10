import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
from hacoo_items import icon
# Hacoo, 10/12/2026, vidéo du soir (compte affiliation hzklink846, tâche « 1 vidéo Hacoo en plus », programmée 21:00) -
# style E « Écran d'appli en gros plan », accent bleu glacier. Fiche de réserve « Vidéo 3 » du brief veille/briefs/2026-12-09.md
# (« Le copier-coller qui casse le code », non utilisée par la tâche de 12:47) : téléphone DESSINÉ générique, le code collé
# dans la case code promo -> 1 un espace s'est collé après le 6 -> le code peut être refusé -> 2 efface l'espace -> 3 Appliquer
# -> ligne « ✔ Code promo : -14 % » (le seul ralenti) -> carte de fin.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacou » seulement à l'oral. Mention conditions au-dessus de y = 1540 (contrôle conformité du 09/12).
# Voix : Speko Louis (smallest lightning_v3.1_pro), speed 1.08, une synthèse par réplique, silences internes plafonnés à 0,16 s,
# -19 LUFS, 0,2 s au début et 0,4 s entre les répliques.
NAME = 'hacoo85'
TITLE = 'Copier-coller du code, bleu glacier'
ROOT = ':root{--bg:#e8f3fa}'
LINES = [
 ("Attends ! Code promo Hacou, huit cent quarante-six, sur l'appli Hacou : tu le colles ? Regarde la fin.",
  [("<em>Attends&nbsp;!</em>", "Attends !"), ("<i>Code promo</i> HACOO846,", "Code promo Hacou, huit cent quarante-six,"),
   ("tu le colles&nbsp;?", "sur l'appli Hacou : tu le colles ?"), ("Regarde <em>la fin.</em>", "Regarde la fin.")]),
 ("Un : regarde après le six. Un petit espace s'est collé là.",
  [("<em>1</em> : après le 6,", "Un : regarde après le six."), ("un petit <em>espace</em>", "Un petit espace"), ("s'est collé là.", None)]),
 ("Et avec cet espace, le code peut être refusé.",
  [("Et avec cet espace,", None), ("le code peut être <i>refusé.</i>", "le code peut être refusé.")]),
 ("Deux : efface cet espace, une seule fois.",
  [("<em>2</em> : efface cet espace,", "Deux : efface cet espace,"), ("<em>une seule</em> fois.", "une seule fois.")]),
 ("Trois : appuie sur appliquer.",
  [("<em>3</em> : appuie", "Trois : appuie"), ("sur <em>appliquer.</em>", "sur appliquer.")]),
 ("La ligne moins quatorze pour cent apparaît : vérifie-la avant de payer, selon les conditions de l'appli.",
  [("La ligne <em>-14&nbsp;%</em>", "La ligne moins quatorze pour cent"), ("apparaît&nbsp;:", "apparaît :"),
   ("vérifie-la <em>avant de payer,</em>", "vérifie-la avant de payer,"), ("selon les conditions de l'appli.", None)]),
 ("Code promo Hacou, huit cent quarante-six : enregistre la vidéo pour ta prochaine commande.",
  [("<i>Code promo</i> HACOO846&nbsp;:", "Code promo Hacou, huit cent quarante-six :"), ("<em>enregistre</em> la vidéo", "enregistre la vidéo"),
   ("pour ta prochaine commande.", None)]),
]
SPLITS = [(0.2, 4.64), (5.04, 7.55), (7.95, 10.4), (10.8, 13.05), (13.45, 14.73), (15.13, 19.36), (19.76, 23.69)]
GAP = 0.4
MINLEN = 2.0
TAIL = 2.6

P = '#1f6fa8'   # bleu glacier
PL = '#e2f1fb'
CF = "'Arial Black',Inter,sans-serif"
CSS = '''
body,#stage{background:#e8f3fa}
#bgtex{background:radial-gradient(circle at 1px 1px,rgba(31,111,168,.10) 2px,transparent 2.5px) 0 0/44px 44px,linear-gradient(160deg,#f7fcff 0%,#dcedf8 60%,#cbe3f3 100%)}
.search .cur{background:''' + P + '''}
.rip{border-color:''' + P + '''}
#sub em{color:#ffd43b}
#sub i{color:#7dd3fc}
.ap .hd{margin-bottom:22px}
.ap .row{height:110px;gap:14px}
.ap .row .ic{width:84px;height:84px;border-radius:20px;background:#f1f5f9;display:flex;align-items:center;justify-content:center;flex:none}
.ap .row .t{margin-left:12px;font:800 34px Inter;color:#64748b}
.ap .fr2{display:flex;gap:16px;align-items:center}
.ap .fr2 .fd{flex:1;position:relative}
.ap .ap2{height:104px;padding:0 24px;border-radius:24px;background:''' + P + ''';color:#fff;font:900 32px Inter;display:flex;align-items:center;white-space:nowrap}
.ap .fd.on{border-color:''' + P + ''';background:''' + PL + '''}
.ap .fd.bad{border-color:#e11d48;background:#fff1f3}
.ap .fd.good{border-color:#16a34a;background:#effaf3}
.ap .fd .cd{font:900 44px ''' + CF + ''';color:#0f172a;white-space:pre;letter-spacing:2px}
.ap .fd .sp{display:inline-block;width:28px;height:56px;vertical-align:-10px;background:#ffd43b;border-radius:6px;outline:3px dashed #b45309}
.ap .fd .cr{display:inline-block;width:4px;height:52px;background:''' + P + ''';vertical-align:-10px;margin-left:2px}
.ap .msg{height:70px;display:flex;align-items:center;font:900 30px Inter;white-space:nowrap}
.ap .msg.no{color:#e11d48}
.ap .disc{height:96px;display:flex;align-items:center;font:900 36px Inter;color:#15803d;border-top:3px solid #eef2f7;border-bottom:3px solid #eef2f7;white-space:nowrap;background:#effaf3;border-radius:16px;padding:0 20px}
.ap .disc .p{margin-left:auto;font:900 42px Inter;color:#15803d}
.ap .btn{background:''' + P + '''}
.endc{background:#0c2a40}
.endc .c{background:#ffd43b;color:#0f172a;font:900 46px ''' + CF + ''';letter-spacing:2px}
.endc .b{color:#9fd3f5}
.endc .sv{margin-top:18px;display:inline-block;padding:8px 26px;border-radius:30px;background:#fff;color:#0c2a40;font:900 34px Inter}
.step{background:''' + P + '''}
.hook{position:absolute;left:70px;top:326px;padding:12px 26px;border-radius:22px;background:#fff;border:5px solid #0f172a;box-shadow:8px 8px 0 #0f172a;font:900 50px/1.12 Inter;color:#0f172a;z-index:8;white-space:nowrap}
.hook b{color:''' + P + '''}
.wait{position:absolute;padding:12px 30px;border-radius:24px;background:#e11d48;color:#fff;font:900 70px Inter;border:6px solid #0f172a;box-shadow:10px 10px 0 #0f172a;z-index:9;white-space:nowrap;transform:rotate(-5deg)}
.stk.code{background:#ffd43b;font:900 50px ''' + CF + ''';letter-spacing:2px}
.stk.no{background:#e11d48;color:#fff}
.stk.ok{background:#16a34a;color:#fff}
.stk.gl{background:#fff;color:''' + P + '''}
.ring{position:absolute;border:8px solid #e11d48;border-radius:50%;z-index:9;transform:rotate(-3deg)}
.cond{font:700 28px/1.3 Inter;color:#0c2a40;border:3px solid ''' + P + '''}
'''

ICS = ''.join(f'<span class="ic">{icon(n, 70)}</span>' for n in ('Bonnet', 'Écharpe', 'Chaussons'))


def scr(state='pasted', disc=False, gd=None, msg=None):
    """Écran « Ma commande » dessiné, sans prix : state = pasted (espace + curseur), bad (refusé), clean (espace effacé), good (appliqué)."""
    sp = '<span class="sp"></span>' if state in ('pasted', 'bad') else ''
    cls = {'pasted': 'on', 'bad': 'bad', 'clean': 'on', 'good': 'good'}[state]
    cur = '<span class="cr"></span>' if state != 'good' else ''
    f = f'<div class="fd {cls}"><span class="cd">HACOO846</span>{sp}{cur}</div>'
    m = ''
    if msg:
        m = f'<div class="msg no"{msg}>✗ Code non reconnu</div>'
    d = ''
    if disc:
        a = f' data-g="{gd}" data-fx="right" data-slow="{gd}"' if gd else ''
        d = f'<div class="disc"{a}>✔ Code promo<span class="p">-14 %</span></div>'
    return phone(f'''<div class="hd">Ma commande</div>
     <div class="row">{ICS}<span class="t">3 articles</span></div>
     <div class="lb">Code promo</div>
     <div class="fr2">{f}<div class="ap2">Appliquer</div></div>{m}{d}
     <div class="btn">Payer</div>''')


# coordonnées (stage) : app à x 184..756 ; champ ≈ y 800..904 ; fin du code ≈ x 470 ; bouton Appliquer ≈ x 650, y 852
FX, FY = 470, 852
AX, AY = 655, 852
BODY = search('code promo, copier-coller ?') + '''
  <div class="scene" data-s="0">''' + scr('pasted') + '''
   <div class="hook">Tu colles le code&nbsp;?<br>Regarde <b>la fin</b></div>
   <div class="wait" style="left:560px;top:1040px" data-g="0.0" data-fx="stamp">ATTENDS</div>
   <div class="stk code" style="left:70px;top:1200px;transform:rotate(-2deg)" data-g="0.1" data-fx="pop">CODE PROMO : HACOO846</div></div>
  <div class="scene" data-s="1" data-in="right">''' + step(1, 3, "L'ESPACE CACHÉ") + '''<div class="zm" data-zg="1.0" data-zs="1.35" style="transform-origin:''' + f'{FX}px {FY}px' + '''">''' + scr('pasted') + '''
    <div class="ring" style="left:''' + str(FX - 70) + '''px;top:''' + str(FY - 70) + '''px;width:140px;height:140px" data-g="1.1" data-fx="draw"></div></div>
   <div class="stk gl" style="left:330px;top:1130px;transform:rotate(-3deg);font-size:54px" data-g="1.1" data-fx="stamp">un espace caché&nbsp;!</div></div>
  <div class="scene" data-s="2" data-in="left"><div class="zm" data-zg="2.0" data-zs="1.15" style="transform-origin:''' + f'{AX}px {AY}px' + '''">''' + scr('bad', msg=' data-g="2.1" data-fx="pop"') + hand(AX, AY, '2.0', (220, 400)) + '''</div>
   <div class="stk no" style="left:300px;top:1150px;transform:rotate(-4deg);font-size:64px" data-g="2.1" data-fx="stamp">REFUSÉ ✗</div></div>
  <div class="scene" data-s="3" data-in="right">''' + step(2, 3, 'EFFACE-LE') + '''<div class="zm" data-zg="3.0" data-zs="1.35" style="transform-origin:''' + f'{FX}px {FY}px' + '''">''' + scr('pasted') + '''
    <div class="abs" style="left:0;top:0;width:1080px;height:1920px" data-g="3.1" data-fx="fade">''' + scr('clean') + '''</div>''' + hand(FX + 8, FY + 10, '3.0', (240, 420)) + '''</div>
   <div class="stk ok" style="left:300px;top:1130px;transform:rotate(-3deg);font-size:54px" data-g="3.1" data-fx="stamp">✓ plus d'espace</div></div>
  <div class="scene" data-s="4" data-in="right">''' + step(3, 3, 'APPLIQUER') + '''<div class="zm" data-zg="4.0" data-zs="1.15" style="transform-origin:''' + f'{AX}px {AY}px' + '''">''' + scr('clean') + hand(AX, AY, '4.1', (200, 400)) + '''</div>
   <div class="stk gl" style="left:330px;top:1150px;transform:rotate(-2deg);font-size:54px" data-g="4.1" data-fx="stamp">appliqué&nbsp;?</div></div>
  <div class="scene" data-s="5" data-in="pop"><div class="zm" data-zg="5.0" data-zs="1.12" style="transform-origin:470px 960px">''' + scr('good', disc=True, gd='5.0') + '''</div>
   <div class="gain" style="left:300px;top:1110px;font-size:92px" data-g="5.1" data-fx="stamp">✔ -14 %</div>
   <div class="cond" style="top:1250px" data-g="5.3" data-fx="fade">-14 % sur ta commande · selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop">''' + scr('good', disc=True) + '''
   <div class="abs" style="inset:0;background:rgba(232,243,250,.92);z-index:7"></div>
   <div class="endc" style="top:430px;padding:44px 24px 40px" data-g="6.0" data-fx="up"><div class="k">✓ PAS D'ESPACE · ✓ APPLIQUÉ<br>✓ LIGNE -14 %</div><div class="c">CODE PROMO : HACOO846</div><div class="d">-14 % sur ta commande<br>selon les conditions de l'appli</div><div class="b">liens des articles tendance en bio</div><div class="sv" data-g="6.1" data-fx="pop">ENREGISTRE LA VIDÉO ↓</div></div></div>
'''
