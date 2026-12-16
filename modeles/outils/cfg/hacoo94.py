import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
# Hacoo, 16/12/2026, vidéo du soir (compte affiliation hzklink846, tâche « 1 vidéo Hacoo en plus », programmée 21:00) -
# style E « Écran d'appli en gros plan », rouge canneberge / vert sapin sur fond crème, petits flocons dessinés.
# Fiche « Vidéo 2 » du brief veille/briefs/2026-12-16.md : « Cadeaux de Noël : la case à ne pas oublier » :
# écran « Ma commande » DESSINÉ (3 paquets-cadeaux génériques, aucun prix) -> ATTENDS -> 1 la case code promo -> 2 HACOO846
# (deux lettres O) + Appliquer -> 3 coupon proposé ? coche + Confirmer (au conditionnel) -> 4 ligne « ✔ Code promo : -14 % »
# (le seul ralenti, sans montant) -> conditions -> carte de fin. Aucune promesse ni date de livraison, aucune urgence.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacou » seulement à l'oral. Mentions au-dessus de y = 1540 (ORANGE conformité du 15/12).
# Voix : Speko Etienne (cartesia), speed 1.08, une synthèse par réplique, -19 LUFS, silences internes plafonnés à 0,16 s,
# atempo 1.07, 0,2 s au début et 0,3 s entre les répliques.
NAME = 'hacoo94'
TITLE = 'Cadeaux de Noël, la case code promo, canneberge / sapin'
ROOT = ':root{--bg:#fbf5ea}'
LINES = [
 ("Attends ! Code promo Hacou, huit cent quarante-six, sur l'appli Hacou : tes cadeaux de Noël, ne les valide pas sans cette case.",
  [("<em>Attends&nbsp;!</em>", "Attends !"), ("<i>Code promo</i> HACOO846,", "Code promo Hacou, huit cent quarante-six,"), ("sur l'appli&nbsp;:", "sur l'appli Hacou :"),
   ("tes cadeaux de Noël,", "tes cadeaux de Noël,"), ("ne valide pas", "ne les valide pas"), ("<em>sans cette case.</em>", "sans cette case.")]),
 ("Un : sur la page de commande, trouve la case code promo.",
  [("<em>1</em> : sur la page", "Un : sur la page"), ("de commande,", None), ("trouve la case", None), ("<em>code promo.</em>", None)]),
 ("Deux : tape code promo Hacou, huit cent quarante-six. Deux lettres O, pas de zéro. Puis appliquer.",
  [("<em>2</em> : tape", "Deux : tape"), ("<i>code promo</i> HACOO846.", "code promo Hacou, huit cent quarante-six."),
   ("<em>Deux lettres O,</em>", "Deux lettres O,"), ("pas de zéro.", None), ("Puis <em>appliquer.</em>", "Puis appliquer.")]),
 ("Trois : si un coupon t'est proposé, coche-le et confirme.",
  [("<em>3</em> : si un coupon", "Trois : si un coupon"), ("t'est proposé,", None), ("<em>coche-le</em>", None), ("et confirme.", None)]),
 ("Quatre : la ligne moins quatorze pour cent apparaît. Là, tu peux payer.",
  [("<em>4</em> : la ligne <em>-14&nbsp;%</em>", "Quatre : la ligne moins quatorze pour cent"), ("apparaît.", None),
   ("Là, tu peux <em>payer.</em>", "Là, tu peux payer.")]),
 ("Moins quatorze pour cent sur ta commande, selon les conditions de l'appli.",
  [("<em>-14&nbsp;%</em> sur ta commande,", "Moins quatorze pour cent sur ta commande,"), ("selon les conditions", None), ("de l'appli.", None)]),
 ("Envoie la vidéo à celui qui fait ses cadeaux à la dernière minute.",
  [("<em>Envoie</em> la vidéo", None), ("à celui qui fait ses cadeaux", None), ("<em>à la dernière minute.</em>", None)]),
]
SPLITS = [(0.2, 5.98), (6.28, 9.08), (9.38, 14.56), (14.86, 17.8), (18.1, 21.19), (21.49, 24.62), (24.92, 27.5)]
GAP = 0.3
MINLEN = 2.0
TAIL = 2.4

P = '#b3123b'   # rouge canneberge
G = '#1f5d3a'   # vert sapin
PL = '#fdecef'
CF = "'Arial Black',Inter,sans-serif"
CSS = '''
body,#stage{background:#fbf5ea}
#bgtex{background:radial-gradient(circle at 1px 1px,rgba(31,93,58,.10) 2px,transparent 2.5px) 0 0/44px 44px,linear-gradient(160deg,#fffaf1 0%,#f7eedd 60%,#efe2c9 100%)}
#vig{background:radial-gradient(120% 90% at 45% 45%,rgba(0,0,0,0) 62%,rgba(80,30,20,.14) 100%)}
.flk{position:absolute;opacity:.55;z-index:1}
.search .cur{background:''' + P + '''}
.rip{border-color:''' + P + '''}
#sub em{color:#ffd43b}
#sub i{color:#ff9db3}
.ap .hd{margin-bottom:22px}
.ap .row{height:110px;gap:14px}
.ap .row .ic{width:84px;height:84px;border-radius:20px;background:#f6efe2;display:flex;align-items:center;justify-content:center;flex:none}
.ap .row .t{margin-left:12px;font:800 34px Inter;color:#64748b}
.ap .fr2{display:flex;gap:16px;align-items:center}
.ap .fr2 .fd{flex:1;position:relative}
.ap .ap2{height:104px;padding:0 24px;border-radius:24px;background:''' + G + ''';color:#fff;font:900 32px Inter;display:flex;align-items:center;white-space:nowrap}
.ap .fd.on{border-color:''' + P + ''';background:''' + PL + '''}
.ap .fd.good{border-color:#16a34a;background:#effaf3}
.ap .fd .cd{font:900 44px ''' + CF + ''';color:#0f172a;white-space:pre;letter-spacing:2px}
.ap .fd .cd b{color:''' + P + ''';text-decoration:underline 5px;text-underline-offset:8px}
.ap .fd .ph0{font:700 34px Inter;color:#94a3b8}
.ap .fd .cr{display:inline-block;width:4px;height:52px;background:''' + P + ''';vertical-align:-10px;margin-left:2px}
.ap .cp{margin-top:18px;height:96px;display:flex;align-items:center;gap:16px;padding:0 18px;border:4px dashed ''' + G + ''';border-radius:20px;background:#f2f8f3;font:900 32px Inter;color:''' + G + ''';white-space:nowrap}
.ap .cp .bx{width:52px;height:52px;border-radius:12px;border:5px solid ''' + G + ''';display:flex;align-items:center;justify-content:center;font:900 38px Inter;color:#fff;flex:none}
.ap .cp .bx.on{background:''' + G + '''}
.ap .cp .cf{margin-left:auto;padding:10px 20px;border-radius:16px;background:''' + G + ''';color:#fff;font:900 28px Inter}
.ap .disc{margin-top:18px;height:96px;display:flex;align-items:center;font:900 36px Inter;color:#15803d;white-space:nowrap;background:#effaf3;border-radius:16px;padding:0 20px;border:3px solid #bfe6cc}
.ap .disc .p{margin-left:auto;font:900 42px Inter;color:#15803d}
.ap .btn{background:''' + P + '''}
.endc{background:#123d27}
.endc .c{background:#ffd43b;color:#0f172a;font:900 46px ''' + CF + ''';letter-spacing:2px}
.endc .b{color:#ffc2cf}
.endc .sv{margin-top:18px;display:inline-block;padding:10px 26px;border-radius:30px;background:#fff;color:#123d27;font:900 30px/1.2 Inter}
.step{background:''' + G + '''}
.hook{position:absolute;left:70px;top:326px;padding:12px 26px;border-radius:22px;background:#fff;border:5px solid #0f172a;box-shadow:8px 8px 0 #0f172a;font:900 50px/1.12 Inter;color:#0f172a;z-index:8;white-space:nowrap}
.hook b{color:''' + P + '''}
.wait{position:absolute;padding:12px 30px;border-radius:24px;background:''' + P + ''';color:#fff;font:900 70px Inter;border:6px solid #0f172a;box-shadow:10px 10px 0 #0f172a;z-index:9;white-space:nowrap;transform:rotate(-5deg)}
.stk.code{background:#ffd43b;font:900 50px ''' + CF + ''';letter-spacing:2px}
.stk.ok{background:''' + G + ''';color:#fff}
.stk.gl{background:#fff;color:''' + P + '''}
.ring{position:absolute;border:8px solid ''' + P + ''';border-radius:50%;z-index:9;transform:rotate(-3deg)}
.cond{font:700 30px/1.3 Inter;color:#123d27;border:3px solid ''' + G + '''}
'''


def gift(c1, c2, s=70):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><rect x="14" y="40" width="72" height="50" rx="6" fill="{c1}"/>'
            f'<rect x="8" y="28" width="84" height="18" rx="5" fill="{c1}" stroke="rgba(0,0,0,.12)" stroke-width="2"/>'
            f'<rect x="44" y="28" width="12" height="62" fill="{c2}"/><path d="M50 28 Q34 6 24 18 Q18 28 50 28 Q82 28 76 18 Q66 6 50 28 Z" fill="none" stroke="{c2}" stroke-width="7"/></svg>')


FLAKE = ('<svg width="{s}" height="{s}" viewBox="0 0 40 40"><g stroke="#ffffff" stroke-width="3.2" stroke-linecap="round">'
         '<path d="M20 3V37M5 11.5L35 28.5M5 28.5L35 11.5"/><path d="M15 6L20 10L25 6M15 34L20 30L25 34"/></g>'
         '<g stroke="' + G + '" stroke-opacity=".35" stroke-width="1.4" stroke-linecap="round"><path d="M20 3V37M5 11.5L35 28.5M5 28.5L35 11.5"/></g></svg>')
FLAKES = ''.join(f'<div class="flk" style="left:{x}px;top:{y}px">{FLAKE.format(s=s)}</div>'
                 for x, y, s in ((30, 470, 46), (880, 560, 60), (40, 980, 38), (900, 1180, 48), (950, 860, 34), (30, 1600, 52), (880, 1700, 40)))
ICS = ''.join(f'<span class="ic">{gift(a, b)}</span>' for a, b in ((P, '#ffd43b'), (G, '#f4c9d3'), ('#ffd43b', P)))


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
     <div class="row">{ICS}<span class="t">3 cadeaux</span></div>
     <div class="lb">Code promo</div>
     <div class="fr2">{f}<div class="ap2">Appliquer</div></div>{c}{d}
     <div class="btn">Payer</div>''')


# coordonnées (stage) : champ ≈ y 800..904 (FY 852), bouton Appliquer ≈ x 655 ; Payer ≈ y 994 sans ligne en plus,
# ≈ y 1108 avec une ligne (coupon ou -14 %), ≈ y 1222 avec les deux. Bouton Confirmer ≈ x 680, y 966.
FX, FY = 330, 852
AX, AY = 655, 852
CX, CY = 690, 966
BODY = FLAKES + search('code promo, cadeaux de Noël') + '''
  <div class="scene" data-s="0">''' + scr('empty') + hand(470, 994, '0.0', (240, 420)) + '''
   <div class="hook">Cadeaux de Noël&nbsp;:<br>la case <b>à ne pas oublier</b></div>
   <div class="wait" style="left:560px;top:1040px" data-g="0.0" data-fx="stamp">ATTENDS</div>
   <div class="stk code" style="left:70px;top:1200px;transform:rotate(-2deg)" data-g="0.0" data-fx="pop">CODE PROMO : HACOO846</div></div>
  <div class="scene" data-s="1" data-in="right">''' + step(1, 4, 'LA CASE CODE PROMO') + '''<div class="zm" data-zg="1.0" data-zs="1.3" style="transform-origin:''' + f'{FX}px {FY}px' + '''">''' + scr('empty') + '''
    <div class="ring" style="left:170px;top:''' + str(FY - 90) + '''px;width:360px;height:180px" data-g="1.2" data-fx="draw"></div></div>
   <div class="stk gl" style="left:250px;top:1130px;transform:rotate(-3deg);font-size:54px" data-g="1.3" data-fx="stamp">avant de payer&nbsp;!</div></div>
  <div class="scene" data-s="2" data-in="left">''' + step(2, 4, 'TAPE LE CODE') + '''<div class="zm" data-zg="2.0" data-zs="1.3" style="transform-origin:''' + f'{FX}px {FY}px' + '''">''' + scr('typed') + hand(AX, AY, '2.4', (220, 400)) + '''</div>
   <div class="stk code" style="left:70px;top:1110px;transform:rotate(-2deg)" data-g="2.1" data-fx="pop">CODE PROMO : HACOO846</div>
   <div class="stk gl" style="left:170px;top:1240px;transform:rotate(2deg);font-size:46px" data-g="2.2" data-fx="stamp">deux lettres O, pas de zéro</div></div>
  <div class="scene" data-s="3" data-in="right">''' + step(3, 4, 'COUPON PROPOSÉ ?') + '''<div class="zm" data-zg="3.0" data-zs="1.2" style="transform-origin:''' + f'{CX}px {CY}px' + '''">''' + scr('good', coupon='off') + '''
    <div class="abs" style="left:0;top:0;width:1080px;height:1920px" data-g="3.2" data-fx="fade">''' + scr('good', coupon='on') + '''</div>''' + hand(CX, CY, '3.3', (200, 400)) + '''</div>
   <div class="stk ok" style="left:230px;top:1230px;transform:rotate(-3deg);font-size:50px" data-g="3.2" data-fx="stamp">si proposé&nbsp;: coche + confirme</div></div>
  <div class="scene" data-s="4" data-in="pop">''' + step(4, 4, 'LA LIGNE -14 %') + '''<div class="zm" data-zg="4.0" data-zs="1.12" style="transform-origin:470px 1000px">''' + scr('good', disc=True, gd='4.0') + hand(470, 1108, '4.2', (220, 400)) + '''</div>
   <div class="gain" style="left:560px;top:1250px;font-size:80px" data-g="4.1" data-fx="stamp">✔ -14 %</div></div>
  <div class="scene" data-s="5" data-in="right"><div class="zm" data-zg="5.0" data-zs="1.08" style="transform-origin:470px 960px">''' + scr('good', disc=True) + '''</div>
   <div class="cond" style="top:1205px;font-size:36px" data-g="5.0" data-fx="fade">-14 % sur ta commande · selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop">''' + scr('good', disc=True) + '''
   <div class="abs" style="inset:0;background:rgba(251,245,234,.92);z-index:7"></div>
   <div class="endc" style="top:430px;padding:44px 24px 40px" data-g="6.0" data-fx="up"><div class="k">✓ LA CASE · ✓ APPLIQUÉ<br>✓ LIGNE -14 %</div><div class="c">CODE PROMO : HACOO846</div><div class="d">-14 % sur ta commande<br>selon les conditions de l'appli</div><div class="b">liens des articles tendance en bio</div><div class="sv" data-g="6.1" data-fx="pop">ENVOIE-LA À CELUI QUI FAIT<br>SES CADEAUX AU DERNIER MOMENT</div></div></div>
'''
