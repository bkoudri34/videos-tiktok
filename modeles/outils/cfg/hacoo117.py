import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
# Hacoo, 01/01/2027, vidéo du soir (compte affiliation, tâche « 1 vidéo Hacoo en plus », programmée 21:00) -
# style E « Écran d'appli en gros plan », vert émeraude / corail sur fond gris perle.
# Fiche « Vidéo 2 » du brief veille/briefs/2027-01-01.md : « Tu as modifié ta commande ? Revérifie ça » :
# téléphone DESSINÉ, on change la taille (pastilles S -> M, sans prix) -> ATTENDS -> 1 redescends au récap (lignes grises
# sans chiffres) -> 2 cherche la ligne code promo (« elle n'y est plus ? », jamais affirmé) -> 3 remets HACOO846, deux O,
# Appliquer, ligne « ✔ Code promo : -14 % » (le seul ralenti, sans montant) -> Payer -> conditions -> carte de fin.
# Règles de Badr du 04/12 : code HACOO846 (seule écriture de « HACOO » à l'image), aucun panier, aucun prix, aucun total.
# Règle du 26/11 : « Hacou » seulement à l'oral. Mentions au-dessus de y = 1540. Sans sujet R.
# Voix : Speko Manon (cartesia), speed 1.08, une synthèse par réplique, silences de bord coupés, silences internes
# plafonnés à 0,16 s, atempo 1.06, -19 LUFS, 0,2 s au début et 0,3 s entre les répliques.
NAME = 'hacoo117'
TITLE = "Tu as modifié ta commande ? Revérifie ça, vert émeraude / corail"
ROOT = ':root{--bg:#eceef1}'
LINES = [
 ("Attends ! Code promo Hacou, huit cent quarante-six, sur l'appli Hacou : tu as modifié ta commande ? Revérifie-le.",
  [("<em>Attends&nbsp;!</em>", "Attends !"), ("<i>Code promo</i> HACOO846,", "Code promo Hacou, huit cent quarante-six,"), ("sur l'appli&nbsp;:", "sur l'appli Hacou :"),
   ("tu as <em>modifié</em>", "tu as modifié"), ("ta commande&nbsp;?", "ta commande ?"), ("<em>Revérifie-le.</em>", "Revérifie-le.")]),
 ("Un : après chaque modif, redescends jusqu'au récap.",
  [("<em>1</em> : après chaque modif,", "Un : après chaque modif,"), ("redescends", None), ("jusqu'au <em>récap.</em>", "jusqu'au récap.")]),
 ("Deux : cherche la ligne code promo. Elle n'y est plus ?",
  [("<em>2</em> : cherche la ligne", "Deux : cherche la ligne"), ("<em>code promo.</em>", "code promo."), ("Elle n'y est plus&nbsp;?", "Elle n'y est plus ?")]),
 ("Trois : remets-le. Code promo Hacou, huit cent quarante-six. Deux lettres O. Appliquer.",
  [("<em>3</em> : remets-le.", "Trois : remets-le."), ("<i>Code promo</i> HACOO846.", "Code promo Hacou, huit cent quarante-six."), ("<em>Deux lettres O,</em>", "Deux lettres O."), ("appliquer.", "Appliquer.")]),
 ("La ligne moins quatorze pour cent est revenue. Là, tu peux payer.",
  [("La ligne <em>-14&nbsp;%</em>", "La ligne moins quatorze pour cent"), ("est revenue.", None), ("Là, <em>tu peux payer.</em>", "Là, tu peux payer.")]),
 ("Moins quatorze pour cent sur la commande, selon les conditions de l'appli.",
  [("<em>-14&nbsp;%</em>", "Moins quatorze pour cent"), ("sur la commande,", None), ("selon les conditions", None), ("de l'appli.", None)]),
 ("Une modif, une vérif. Enregistre-la. Les liens des articles tendance sont en bio.",
  [("<em>Une modif,</em>", "Une modif,"), ("<em>une vérif.</em>", "une vérif."), ("Enregistre-la.", None), ("Liens des articles", "Les liens des articles"), ("tendance <em>en bio.</em>", "tendance sont en bio.")]),
]
SPLITS = [(0.2, 6.05), (6.35, 9.06), (9.36, 11.93), (12.23, 17.32), (17.62, 20.98), (21.28, 24.57), (24.87, 29.45)]
GAP = 0.26
MINLEN = 1.8
TAIL = 1.5

B = '#047857'   # vert émeraude
BD = '#065f46'
O = '#f97362'   # corail
R = '#e11d48'
CF = "'Arial Black',Inter,sans-serif"
CSS = '''
body,#stage{background:#eceef1}
#bgtex{background:radial-gradient(circle at 1px 1px,rgba(4,120,87,.10) 2px,transparent 2.5px) 0 0/44px 44px,linear-gradient(160deg,#f6f7f8 0%,#eaecee 60%,#dfe2e5 100%)}
#vig{background:radial-gradient(120% 90% at 45% 45%,rgba(0,0,0,0) 62%,rgba(10,40,30,.15) 100%)}
.search .cur{background:''' + B + '''}
.rip{border-color:''' + O + '''}
#sub{top:1445px}
#sub em{color:#6ee7b7}
#sub i{color:#ffa48f}
.ap .hd{margin-bottom:14px}
.ap .row{height:116px;gap:14px;border-bottom:none}
.ap .row .ic{width:92px;height:92px;border-radius:20px;background:#f1f5f3;display:flex;align-items:center;justify-content:center;flex:none}
.ap .pl{width:74px;height:74px;border-radius:37px;border:4px solid #cbd5e1;display:flex;align-items:center;justify-content:center;font:900 32px Inter;color:#64748b;flex:none}
.ap .pl.sel{border-color:''' + B + ''';background:''' + B + ''';color:#fff}
.ap .md{margin-left:auto;padding:0 20px;height:64px;border-radius:32px;background:#fff1ee;color:#c2410c;font:800 28px Inter;display:flex;align-items:center}
.ap .rc{background:#f8fafc;border-radius:22px;padding:8px 22px 14px;border:3px solid #eef2f7}
.ap .rc .gl{height:22px;margin:16px 0}
.ap .rc .gl.s{width:70%}
.ap .slot{margin-top:14px;height:92px;border-radius:16px;border:4px dashed #cbd5e1;display:flex;align-items:center;padding:0 20px;font:800 32px Inter;color:#94a3b8;white-space:nowrap}
.ap .disc{margin-top:14px;height:92px;display:flex;align-items:center;font:900 36px Inter;color:#15803d;white-space:nowrap;background:#effaf3;border-radius:16px;padding:0 20px;border:3px solid #bfe6cc}
.ap .disc .p{margin-left:auto;font:900 42px Inter;color:#15803d}
.ap .lb{margin:16px 0 8px}
.ap .fr2{display:flex;gap:16px;align-items:center}
.ap .fr2 .fd{flex:1;position:relative;padding:0 18px}
.ap .ap2{height:104px;padding:0 24px;border-radius:24px;background:''' + B + ''';color:#fff;font:900 32px Inter;display:flex;align-items:center;white-space:nowrap}
.ap .fd.on{border-color:''' + O + ''';background:#fff5f2}
.ap .fd.good{border-color:#16a34a;background:#effaf3}
.ap .fd .cd{font:900 44px ''' + CF + ''';color:#0f172a;white-space:pre;letter-spacing:2px}
.ap .fd .cd b{color:#c2410c;text-decoration:underline 5px;text-underline-offset:8px}
.ap .fd .ph0{font:700 34px Inter;color:#94a3b8}
.ap .fd .cr{display:inline-block;width:4px;height:52px;background:''' + O + ''';vertical-align:-10px;margin:0 2px}
.ap .btn{background:''' + B + ''';margin-top:24px}
.endc{background:#064e3b}
.endc .c{background:#ffd9cf;color:#0f172a;font:900 46px ''' + CF + ''';letter-spacing:2px}
.endc .b{color:#a7f3d0}
.endc .sv{margin-top:18px;display:inline-block;padding:10px 26px;border-radius:30px;background:#fff;color:#064e3b;font:900 30px/1.2 Inter}
.step{background:''' + BD + '''}
.step b{color:#ffc2b3}
.hook{position:absolute;left:70px;top:326px;padding:12px 26px;border-radius:22px;background:#fff;border:5px solid #0f172a;box-shadow:8px 8px 0 #0f172a;font:900 50px/1.12 Inter;color:#0f172a;z-index:8;white-space:nowrap}
.hook b{color:''' + B + '''}
.wait{position:absolute;padding:12px 30px;border-radius:24px;background:''' + O + ''';color:#0f172a;font:900 70px Inter;border:6px solid #0f172a;box-shadow:10px 10px 0 #0f172a;z-index:9;white-space:nowrap;transform:rotate(-5deg)}
.stk.code{background:#ffd9cf;font:900 50px ''' + CF + ''';letter-spacing:2px}
.stk.ok{background:''' + B + ''';color:#fff}
.stk.gl{background:#fff;color:''' + BD + '''}
.stk.no{background:#fff;color:''' + R + '''}
.ring{position:absolute;border:8px solid ''' + R + ''';border-radius:50%;z-index:9;transform:rotate(-3deg)}
.ring.g{border-color:#16a34a}
.cond{font:700 32px/1.3 Inter;color:#064e3b;border:3px solid ''' + B + '''}
.loupe{position:absolute;z-index:9}
'''


def tee(c, s=76):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M34 14 L14 26 L22 44 L30 40 L30 88 L70 88 L70 40 L78 44 L86 26 L66 14 Q58 24 50 24 Q42 24 34 14 Z" '
            f'fill="{c}" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/></svg>')


BIGLOUPE = ('<svg width="230" height="230" viewBox="0 0 100 100"><circle cx="42" cy="42" r="30" fill="rgba(255,255,255,.25)" stroke="#0f172a" stroke-width="7"/>'
            '<path d="M64 64 L90 90" stroke="#0f172a" stroke-width="11" stroke-linecap="round"/></svg>')


def scr(size='M', line='slot', code='empty', gd=None):
    """Écran « Ma commande » dessiné, sans prix ni chiffres. line = slot | disc ; code = empty | oo | good."""
    pills = ''.join(f'<span class="pl{" sel" if s == size else ""}">{s}</span>' for s in ('S', 'M', 'L'))
    if line == 'disc':
        a = f' data-g="{gd}" data-fx="right" data-slow="{gd}"' if gd else ''
        ln = f'<div class="disc"{a}>✔ Code promo<span class="p">-14 %</span></div>'
    else:
        ln = '<div class="slot">ligne code promo&nbsp;?</div>'
    if code == 'empty':
        f = '<div class="fd"><span class="ph0">Ajouter un code</span></div>'
    elif code == 'oo':
        f = '<div class="fd on"><span class="cd">HAC<b>OO</b>846</span><span class="cr"></span></div>'
    else:
        f = '<div class="fd good"><span class="cd">HACOO846</span></div>'
    return phone(f'''<div class="hd">Ma commande</div>
     <div class="row"><span class="ic">{tee(B)}</span>{pills}<span class="md">Modifier</span></div>
     <div class="rc"><div class="lb">Récapitulatif</div><div class="gl"></div><div class="gl s"></div><div class="gl"></div>{ln}</div>
     <div class="lb">Code promo</div>
     <div class="fr2">{f}<div class="ap2">Appliquer</div></div>
     <div class="btn">Payer</div>''')


# coordonnées approximatives (stage), vérifiées sur les images fixes
MX, MY = 400, 700      # pastille « M »
SLX, SLY = 470, 1000   # emplacement de la ligne code promo
FX, FY = 330, 1185     # champ code
AX, AY = 665, 1185     # Appliquer
PX, PY = 660, 1290     # Payer
FULL = 'left:0;top:0;width:1080px;height:1920px'
BODY = search('commande modifiée&nbsp;?') + '''
  <div class="scene" data-s="0">''' + scr('S') + hand(MX, MY, '0.3', (260, 380)) + '''
   <div class="abs" style="''' + FULL + '''" data-g="0.3" data-fx="fade">''' + scr('M') + '''</div>
   <div class="hook">Tu as modifié ta commande&nbsp;?<br><b>Revérifie ça</b></div>
   <div class="wait" style="left:560px;top:860px" data-g="0.0" data-fx="stamp">ATTENDS</div>
   <div class="stk code" style="left:70px;top:1235px;transform:rotate(-2deg)" data-g="0.0" data-fx="pop">CODE PROMO : HACOO846</div></div>
  <div class="scene" data-s="1" data-in="right">''' + step(1, 3, 'REDESCENDS AU RÉCAP') + '''<div class="zm" data-zg="1.1" data-zs="1.22" style="transform-origin:470px 900px">''' + scr('M') + '''</div>
   <div class="stk gl" style="left:560px;top:745px;transform:rotate(3deg);font-size:46px" data-g="1.1" data-fx="pop">↓ le récap</div>
   <div class="stk ok" style="left:100px;top:1240px;transform:rotate(-2deg);font-size:46px" data-g="1.2" data-fx="stamp">après CHAQUE modif</div></div>
  <div class="scene" data-s="2" data-in="left">''' + step(2, 3, 'LA LIGNE CODE PROMO') + '''<div class="zm" data-zg="2.0" data-zs="1.3" style="transform-origin:''' + f'{SLX}px {SLY}px' + '''">''' + scr('M') + '''
    <div class="ring" style="left:''' + str(SLX - 300) + 'px;top:' + str(SLY - 75) + '''px;width:600px;height:150px;border-radius:75px" data-g="2.2" data-fx="draw"></div></div>
   <div class="loupe" style="left:600px;top:760px" data-g="2.0" data-fx="pop">''' + BIGLOUPE + '''</div>
   <div class="stk no" style="left:110px;top:1240px;transform:rotate(-3deg);font-size:52px" data-g="2.2" data-fx="stamp">elle n'y est plus&nbsp;?</div></div>
  <div class="scene" data-s="3" data-in="right">''' + step(3, 3, 'REMETS LE CODE') + '''<div class="zm" data-zg="3.1" data-zs="1.15" style="transform-origin:470px 1100px">''' + scr('M', code='oo') + hand(AX, AY, '3.3', (220, 380)) + '''
    <div class="abs" style="''' + FULL + '''" data-g="3.3" data-fx="fade">''' + scr('M', line='disc', code='good', gd='3.3') + '''</div></div>
   <div class="stk code" style="left:70px;top:755px;transform:rotate(-2deg)" data-g="3.1" data-fx="pop">CODE PROMO : HACOO846</div></div>
  <div class="scene" data-s="4" data-in="pop">''' + scr('M', line='disc', code='good') + '''
   <div class="ring g" style="left:''' + str(SLX - 300) + 'px;top:' + str(SLY - 75) + '''px;width:600px;height:150px;border-radius:75px" data-g="4.0" data-fx="draw"></div>
   <div class="gain" style="left:560px;top:790px;font-size:76px" data-g="4.1" data-fx="stamp">✔ -14 %</div>''' + hand(PX, PY, '4.2', (220, 360)) + '''
   <div class="stk ok" style="left:150px;top:560px;transform:rotate(-2deg);font-size:46px" data-g="4.2" data-fx="stamp">ligne revenue → Payer</div></div>
  <div class="scene" data-s="5" data-in="right">''' + scr('M', line='disc', code='good') + '''
   <div class="abs" style="inset:0;background:rgba(236,238,241,.75);z-index:7"></div>
   <div class="cond" style="top:760px;font-size:44px;padding:34px 22px" data-g="5.0" data-fx="up"><b style="font:900 80px Inter;color:#047857">-14 %</b><br>sur la commande<br>selon les conditions de l'appli</div></div>
  <div class="scene" data-s="6" data-in="pop">''' + scr('M', line='disc', code='good') + '''
   <div class="abs" style="inset:0;background:rgba(236,238,241,.92);z-index:7"></div>
   <div class="endc" style="top:430px;padding:44px 24px 40px" data-g="6.0" data-fx="up"><div class="k">UNE MODIF = UNE VÉRIF<br>✓ RÉCAP · ✓ LIGNE -14 % · PAYER</div><div class="c">CODE PROMO : HACOO846</div><div class="d">-14 % sur ta commande<br>selon les conditions de l'appli</div><div class="b">liens des articles tendance en bio</div><div class="sv" data-g="6.2" data-fx="pop">ENREGISTRE-LA POUR<br>TA PROCHAINE COMMANDE</div></div></div>
'''
