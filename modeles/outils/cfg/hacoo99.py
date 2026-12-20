import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
# Hacoo, 20/12/2026, vidéo du soir (compte affiliation hzklink846, tâche « 1 vidéo Hacoo en plus », programmée 21:00) -
# style E « Écran d'appli en gros plan », bleu électrique / orange sur fond gris perle.
# Fiche de réserve « Vidéo 4 » du brief veille/briefs/2026-12-18.md : « Ton code dans la recherche ? Mauvaise case » :
# accueil DESSINÉ, le code tapé dans la barre de recherche de l'appli -> ATTENDS + croix -> 1 la recherche = des articles ->
# 2 passe à la commande -> 3 case code promo, HACOO846 (deux lettres O) + Appliquer -> coupon à cocher si proposé (conditionnel)
# -> 4 ligne « ✔ Code promo : -14 % » (le seul ralenti, sans montant) + conditions -> carte de fin.
# On n'affirme pas que la recherche « bloque » le code : seulement que ce n'est pas la bonne case.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacou » seulement à l'oral. Mentions au-dessus de y = 1540.
# Voix : Speko Etienne (cartesia), speed 1.08, une synthèse par réplique, silences coupés, atempo 1.04, -19 LUFS,
# 0,2 s au début et 0,3 s entre les répliques.
NAME = 'hacoo99'
TITLE = 'Ton code dans la recherche ? Mauvaise case, bleu électrique / orange'
ROOT = ':root{--bg:#eceef2}'
LINES = [
 ("Attends ! Code promo Hacou, huit cent quarante-six, dans la barre de recherche de l'appli Hacou ? Mauvaise case.",
  [("<em>Attends&nbsp;!</em>", "Attends !"), ("<i>Code promo</i> HACOO846,", "Code promo Hacou, huit cent quarante-six,"), ("dans la barre", None),
   ("de recherche", None), ("de l'appli&nbsp;?", "de l'appli Hacou ?"), ("<em>Mauvaise case.</em>", "Mauvaise case.")]),
 ("La barre de recherche, c'est pour trouver des articles, pas pour le code.",
  [("<em>1</em> : la recherche,", "La barre de recherche,"), ("c'est pour trouver", None), ("des <em>articles,</em>", "des articles,"), ("<i>pas pour le code.</i>", "pas pour le code.")]),
 ("Passe à la commande, jusqu'à la page où tu valides.",
  [("<em>2</em> : passe", "Passe"), ("à la <em>commande,</em>", "à la commande,"), ("jusqu'à la page", None), ("où tu <em>valides.</em>", "où tu valides.")]),
 ("Là, dans la case code promo : code promo Hacou, huit cent quarante-six. Deux lettres O. Puis appliquer.",
  [("<em>3</em> : là, dans la case", "Là, dans la case"), ("<em>code promo&nbsp;:</em>", "code promo :"), ("<i>Code promo</i> HACOO846.", "code promo Hacou, huit cent quarante-six."),
   ("<em>Deux lettres O.</em>", "Deux lettres O."), ("Puis <em>appliquer.</em>", "Puis appliquer.")]),
 ("Si un coupon t'est proposé, coche-le et confirme.",
  [("Si un coupon", None), ("t'est proposé,", None), ("<em>coche-le</em>", None), ("et confirme.", None)]),
 ("La ligne moins quatorze pour cent apparaît, selon les conditions de l'appli.",
  [("<em>4</em> : la ligne <em>-14&nbsp;%</em>", "La ligne moins quatorze pour cent"), ("apparaît,", None),
   ("selon les conditions", None), ("de l'appli.", None)]),
 ("Envoie la vidéo à celui qui tape tout dans la recherche.",
  [("<em>Envoie</em> la vidéo", None), ("à celui qui tape tout", None), ("<em>dans la recherche.</em>", None)]),
]
SPLITS = [(0.2, 5.88), (6.18, 9.61), (9.91, 12.45), (12.75, 19.02), (19.32, 22.1), (22.4, 25.76), (26.06, 28.78)]
GAP = 0.3
MINLEN = 2.0
TAIL = 2.4

B = '#1f5cff'   # bleu électrique
O = '#ff7a1a'   # orange
BL = '#eaf0ff'
CF = "'Arial Black',Inter,sans-serif"
CSS = '''
body,#stage{background:#eceef2}
#bgtex{background:radial-gradient(circle at 1px 1px,rgba(31,92,255,.10) 2px,transparent 2.5px) 0 0/44px 44px,linear-gradient(160deg,#f7f8fa 0%,#e9ebf0 60%,#dfe2e9 100%)}
#vig{background:radial-gradient(120% 90% at 45% 45%,rgba(0,0,0,0) 62%,rgba(20,30,70,.15) 100%)}
.search .cur{background:''' + O + '''}
.rip{border-color:''' + O + '''}
#sub em{color:#ffd43b}
#sub i{color:#ffa45c}
.ap .hd{margin-bottom:22px}
.ap .sf{height:104px;border-radius:52px;border:4px solid #cbd5e1;background:#f8fafc;display:flex;align-items:center;gap:16px;padding:0 26px;position:relative}
.ap .sf .ph0{font:700 34px Inter;color:#94a3b8}
.ap .sf.bad{border-color:#e11d48;background:#fff1f2}
.ap .sf .cd{font:900 42px ''' + CF + ''';color:#0f172a;letter-spacing:2px}
.ap .sf .tx{font:800 38px Inter;color:#0f172a}
.ap .sf .cr{display:inline-block;width:4px;height:50px;background:''' + O + ''';margin-left:-10px}
.ap .grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:26px}
.ap .grid .tl{height:210px;border-radius:28px;background:#f1f4fb;display:flex;align-items:center;justify-content:center;border:3px solid #e2e8f0}
.ap .grid .tl.hl{border:5px solid ''' + B + ''';background:''' + BL + '''}
.ap .nav{margin-top:28px;height:112px;border-radius:56px;background:''' + O + ''';color:#fff;font:900 40px Inter;display:flex;align-items:center;justify-content:center;white-space:nowrap}
.ap .row{height:110px;gap:14px}
.ap .row .ic{width:84px;height:84px;border-radius:20px;background:#f1f4fb;display:flex;align-items:center;justify-content:center;flex:none}
.ap .row .t{margin-left:12px;font:800 34px Inter;color:#64748b}
.ap .fr2{display:flex;gap:16px;align-items:center}
.ap .fr2 .fd{flex:1;position:relative}
.ap .ap2{height:104px;padding:0 24px;border-radius:24px;background:''' + B + ''';color:#fff;font:900 32px Inter;display:flex;align-items:center;white-space:nowrap}
.ap .fd.on{border-color:''' + O + ''';background:#fff4ea}
.ap .fd.good{border-color:#16a34a;background:#effaf3}
.ap .fd .cd{font:900 44px ''' + CF + ''';color:#0f172a;white-space:pre;letter-spacing:2px}
.ap .fd .cd b{color:''' + O + ''';text-decoration:underline 5px;text-underline-offset:8px}
.ap .fd .ph0{font:700 34px Inter;color:#94a3b8}
.ap .fd .cr{display:inline-block;width:4px;height:52px;background:''' + O + ''';vertical-align:-10px;margin-left:2px}
.ap .cp{margin-top:18px;height:96px;display:flex;align-items:center;gap:16px;padding:0 18px;border:4px dashed ''' + B + ''';border-radius:20px;background:''' + BL + ''';font:900 32px Inter;color:''' + B + ''';white-space:nowrap}
.ap .cp .bx{width:52px;height:52px;border-radius:12px;border:5px solid ''' + B + ''';display:flex;align-items:center;justify-content:center;font:900 38px Inter;color:#fff;flex:none}
.ap .cp .bx.on{background:''' + B + '''}
.ap .cp .cf{margin-left:auto;padding:10px 20px;border-radius:16px;background:''' + B + ''';color:#fff;font:900 28px Inter}
.ap .disc{margin-top:18px;height:96px;display:flex;align-items:center;font:900 36px Inter;color:#15803d;white-space:nowrap;background:#effaf3;border-radius:16px;padding:0 20px;border:3px solid #bfe6cc}
.ap .disc .p{margin-left:auto;font:900 42px Inter;color:#15803d}
.ap .btn{background:''' + B + '''}
.endc{background:#0d1b4d}
.endc .c{background:#ffd43b;color:#0f172a;font:900 46px ''' + CF + ''';letter-spacing:2px}
.endc .b{color:#ffc79a}
.endc .sv{margin-top:18px;display:inline-block;padding:10px 26px;border-radius:30px;background:#fff;color:#0d1b4d;font:900 30px/1.2 Inter}
.step{background:''' + B + '''}
.hook{position:absolute;left:70px;top:326px;padding:12px 26px;border-radius:22px;background:#fff;border:5px solid #0f172a;box-shadow:8px 8px 0 #0f172a;font:900 50px/1.12 Inter;color:#0f172a;z-index:8;white-space:nowrap}
.hook b{color:''' + O + '''}
.wait{position:absolute;padding:12px 30px;border-radius:24px;background:''' + O + ''';color:#fff;font:900 70px Inter;border:6px solid #0f172a;box-shadow:10px 10px 0 #0f172a;z-index:9;white-space:nowrap;transform:rotate(-5deg)}
.xx{position:absolute;z-index:9}
.stk.code{background:#ffd43b;font:900 50px ''' + CF + ''';letter-spacing:2px}
.stk.ok{background:''' + B + ''';color:#fff}
.stk.gl{background:#fff;color:''' + O + '''}
.stk.no{background:#fff;color:#e11d48}
.ring{position:absolute;border:8px solid ''' + O + ''';border-radius:50%;z-index:9;transform:rotate(-3deg)}
.cond{font:700 32px/1.3 Inter;color:#0d1b4d;border:3px solid ''' + B + '''}
'''

# icônes génériques d'objets (décor, aucun prix, aucune marque)
def tee(c, s=120):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M34 14 L14 26 L22 44 L30 40 L30 88 L70 88 L70 40 L78 44 L86 26 L66 14 Q58 24 50 24 Q42 24 34 14 Z" '
            f'fill="{c}" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/></svg>')


def shoe(c, s=120):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M10 64 L12 40 Q22 42 30 36 L44 52 Q60 58 80 60 Q92 62 92 74 L92 78 L10 78 Z" fill="{c}" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M10 78 L92 78" stroke="#0f172a" stroke-width="8"/></svg>')


def bag(c, s=120):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M36 36 Q36 16 50 16 Q64 16 64 36" fill="none" stroke="#0f172a" stroke-width="5"/>'
            f'<rect x="20" y="34" width="60" height="54" rx="10" fill="{c}" stroke="#0f172a" stroke-width="4"/></svg>')


def cap(c, s=120):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M18 62 Q18 26 50 26 Q82 26 82 62 Z" fill="{c}" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M60 62 L94 62 Q94 72 80 72 L18 72 L18 62" fill="{c}" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/></svg>')


TILES = [tee(B), shoe(O), bag('#ffd43b'), cap('#7dd3fc')]
LOUPE2 = '<svg width="44" height="44" viewBox="0 0 50 50"><circle cx="21" cy="21" r="14" fill="none" stroke="#64748b" stroke-width="6"/><path d="M31 31 L44 44" stroke="#64748b" stroke-width="7" stroke-linecap="round"/></svg>'


def home(q='empty', hl=False):
    """Accueil dessiné : barre de recherche de l'appli, 4 vignettes génériques sans prix, bouton « Commander »."""
    if q == 'code':
        f = f'<div class="sf bad">{LOUPE2}<span class="cd">HACOO846</span><span class="cr"></span></div>'
    elif q == 'art':
        f = f'<div class="sf">{LOUPE2}<span class="tx">baskets</span></div>'
    else:
        f = f'<div class="sf">{LOUPE2}<span class="ph0">Rechercher un article</span></div>'
    g = ''.join(f'<div class="tl{" hl" if hl else ""}">{t}</div>' for t in TILES)
    return phone(f'''<div class="hd">Accueil</div>{f}<div class="grid">{g}</div><div class="nav">Commander</div>''')


ICS = ''.join(f'<span class="ic">{fn(c, 70)}</span>' for fn, c in ((tee, B), (shoe, O), (bag, '#ffd43b')))


def scr(code='empty', coupon=None, disc=False, gd=None):
    """Écran « Ma commande » dessiné, sans prix. code = empty | typed | good ; coupon = None | 'off' | 'on'."""
    if code == 'empty':
        f = '<div class="fd"><span class="ph0">Ajouter un code</span></div>'
    elif code == 'typed':
        f = '<div class="fd on"><span class="cd">HAC<b>OO</b>846</span><span class="cr"></span></div>'
    else:
        f = '<div class="fd good"><span class="cd">HACOO846</span></div>'
    c = ''
    if coupon:
        on = ' on' if coupon == 'on' else ''
        c = f'<div class="cp"><span class="bx{on}">✔</span>Coupon proposé<span class="cf">Confirmer</span></div>'
    d = ''
    if disc:
        a = f' data-g="{gd}" data-fx="right" data-slow="{gd}"' if gd else ''
        d = f'<div class="disc"{a}>✔ Code promo<span class="p">-14 %</span></div>'
    return phone(f'''<div class="hd">Ma commande</div>
     <div class="row">{ICS}<span class="t">3 articles</span></div>
     <div class="lb">Code promo</div>
     <div class="fr2">{f}<div class="ap2">Appliquer</div></div>{c}{d}
     <div class="btn">Payer</div>''')


XSVG = '<svg width="150" height="150" viewBox="0 0 100 100"><path d="M14 14 L86 86 M86 14 L14 86" stroke="#e11d48" stroke-width="15" stroke-linecap="round"/></svg>'
# coordonnées (stage) : accueil : barre de recherche de l'appli ≈ y 640..744 (centre 692), vignettes y 770..1210,
# bouton Commander ≈ y 1240..1352 (centre 1296). Commande : champ ≈ y 800..904 (FY 852), Appliquer ≈ x 655,
# Confirmer ≈ x 690, y 966.
SY = 692
FX, FY = 330, 852
AX, AY = 655, 852
CX, CY = 690, 966
BODY = search('le code promo&nbsp;: quelle case&nbsp;?') + '''
  <div class="scene" data-s="0">''' + home('code') + '''
   <div class="hook">Ton code dans la recherche&nbsp;?<br><b>Mauvaise case</b></div>
   <div class="xx" style="left:560px;top:''' + str(SY - 75) + '''px" data-g="0.0" data-fx="stamp">''' + XSVG + '''</div>
   <div class="wait" style="left:520px;top:1010px" data-g="0.0" data-fx="stamp">ATTENDS</div>
   <div class="stk code" style="left:70px;top:1120px;transform:rotate(-2deg)" data-g="0.0" data-fx="pop">CODE PROMO : HACOO846</div></div>
  <div class="scene" data-s="1" data-in="right">''' + step(1, 4, 'PAS DANS LA RECHERCHE') + '''<div class="zm" data-zg="1.0" data-zs="1.1" style="transform-origin:470px 900px">''' + home('art', hl=True) + '''</div>
   <div class="stk ok" style="left:200px;top:1060px;transform:rotate(-3deg);font-size:52px" data-g="1.2" data-fx="stamp">recherche = articles</div>
   <div class="stk no" style="left:300px;top:1200px;transform:rotate(2deg);font-size:52px" data-g="1.3" data-fx="stamp">✗ pas le code</div></div>
  <div class="scene" data-s="2" data-in="left">''' + step(2, 4, 'PASSE À LA COMMANDE') + home() + hand(470, 1296, '2.1', (240, 380)) + '''
   <div class="abs" style="left:0;top:0;width:1080px;height:1920px" data-g="2.2" data-fx="fade">''' + scr('empty') + '''</div>
   <div class="stk gl" style="left:150px;top:1200px;transform:rotate(-2deg);font-size:46px" data-g="2.3" data-fx="stamp">jusqu'à la page où tu valides</div></div>
  <div class="scene" data-s="3" data-in="right">''' + step(3, 4, 'LA CASE CODE PROMO') + '''<div class="zm" data-zg="3.0" data-zs="1.3" style="transform-origin:''' + f'{FX}px {FY}px' + '''">''' + scr('empty') + '''
    <div class="abs" style="left:0;top:0;width:1080px;height:1920px" data-g="3.2" data-fx="fade">''' + scr('typed') + '''</div>
    <div class="ring" style="left:170px;top:''' + str(FY - 90) + '''px;width:360px;height:180px" data-g="3.1" data-fx="draw"></div>''' + hand(AX, AY, '3.4', (220, 400)) + '''</div>
   <div class="stk code" style="left:70px;top:1110px;transform:rotate(-2deg)" data-g="3.2" data-fx="pop">CODE PROMO : HACOO846</div>
   <div class="stk gl" style="left:170px;top:1240px;transform:rotate(2deg);font-size:46px" data-g="3.3" data-fx="stamp">deux lettres O, pas de zéro</div></div>
  <div class="scene" data-s="4" data-in="right">''' + step(3, 4, 'COUPON PROPOSÉ ?') + '''<div class="zm" data-zg="4.0" data-zs="1.2" style="transform-origin:''' + f'{CX}px {CY}px' + '''">''' + scr('good', coupon='off') + '''
    <div class="abs" style="left:0;top:0;width:1080px;height:1920px" data-g="4.2" data-fx="fade">''' + scr('good', coupon='on') + '''</div>''' + hand(CX, CY, '4.2', (200, 400)) + '''</div>
   <div class="stk ok" style="left:230px;top:1230px;transform:rotate(-3deg);font-size:50px" data-g="4.2" data-fx="stamp">si proposé&nbsp;: coche + confirme</div></div>
  <div class="scene" data-s="5" data-in="pop">''' + step(4, 4, 'LA LIGNE -14 %') + '''<div class="zm" data-zg="5.0" data-zs="1.12" style="transform-origin:470px 1000px">''' + scr('good', disc=True, gd='5.0') + '''</div>
   <div class="gain" style="left:540px;top:1160px;font-size:80px" data-g="5.1" data-fx="stamp">✔ -14 %</div>
   <div class="cond" style="top:1315px;font-size:34px;white-space:nowrap" data-g="5.2" data-fx="fade">-14 % selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop">''' + scr('good', disc=True) + '''
   <div class="abs" style="inset:0;background:rgba(236,238,242,.92);z-index:7"></div>
   <div class="endc" style="top:430px;padding:44px 24px 40px" data-g="6.0" data-fx="up"><div class="k">✗ PAS LA RECHERCHE<br>✓ LA CASE · ✓ LIGNE -14 %</div><div class="c">CODE PROMO : HACOO846</div><div class="d">-14 % sur ta commande<br>selon les conditions de l'appli</div><div class="b">liens des articles tendance en bio</div><div class="sv" data-g="6.1" data-fx="pop">ENVOIE-LA À CELUI QUI<br>TAPE TOUT DANS LA RECHERCHE</div></div></div>
'''
