import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
from hacoo_items import icon
# Hacoo, 04/12/2026, vidéo 3 (compte affiliation, tâche « 2 vidéos Hacoo en plus ») - style E « Écran d'appli en gros plan », accent violet prune.
# Format check-list « Avant de payer tes cadeaux, vérifie ces 4 lignes » (fiche « Vidéo 2 » du brief veille/briefs/2026-12-04.md) :
# téléphone DESSINÉ générique (en-tête « Ma commande »), « ATTENDS » -> 1 taille (guide des tailles) -> 2 quantité (mug x2 corrigé en x1)
# -> 3 adresse (fictive) -> 4 case code promo : hzklink tapé -> ligne -14 % (-9,38 €) -> 67,00 € barré -> 57,62 € (le seul ralenti) -> fin.
# RÈGLE DU 26/11 : le nom de l'appli n'est JAMAIS écrit (écran, sous-titres) : seulement dit à l'oral (« l'appli Hacou », « code promo Hacou »).
# Prix d'exemple : pyjama 26 € + plaid 32 € + mug 9 € = 67,00 € ; -14 % = 9,38 € (67 x 0,14) ; total 57,62 € (67 x 0,86 ; 67 - 9,38).
# (avant correction de la quantité : mug x2 = 18 €, total 76,00 € affiché puis barré, sans réduction calculée dessus).
# Voix : Speko Manon (cartesia sonic-3.5), speed 1.08, une synthèse par réplique, silences internes plafonnés à 0,16 s, atempo 1.18, -19 LUFS.
NAME = 'hacoo76'
TITLE = 'Check-list cadeaux prune'
ROOT = ':root{--bg:#f7eef4}'
LINES = [
 ("Attends ! Avant de payer tes cadeaux sur l'appli Hacou, vérifie ces quatre lignes.", [("<em>Attends&nbsp;!</em>", None), ("Avant de payer", None), ("tes cadeaux,", "tes cadeaux sur l'appli Hacou,"), ("vérifie ces <em>4&nbsp;lignes.</em>", "vérifie ces quatre lignes.")]),
 ("Un : la taille. Ouvre le guide des tailles de chaque article.", [("<em>1</em> : la taille.", "Un : la taille."), ("Ouvre le guide", None), ("des tailles", None), ("de chaque article.", None)]),
 ("Deux : la quantité. Un mug en double, ça arrive vite.", [("<em>2</em> : la quantité.", "Deux : la quantité."), ("Un mug en double,", None), ("ça arrive <em>vite.</em>", "ça arrive vite.")]),
 ("Trois : l'adresse. Chez toi, ou directement chez la personne ?", [("<em>3</em> : l'adresse.", "Trois : l'adresse."), ("Chez toi,", None), ("ou directement", None), ("chez la personne&nbsp;?", "chez la personne ?")]),
 ("Quatre : la case code promo. Code promo Hacou : H, Z, K, link.", [("<em>4</em> : la case", "Quatre : la case"), ("code promo.", None), ("<em>Code promo</em>", "Code promo Hacou :"), ("<i>hzklink</i>.", "H, Z, K, link.")]),
 ("Moins quatorze pour cent : soixante-sept euros deviennent cinquante-sept euros et soixante-deux centimes.", [("<em>-14&nbsp;%</em> :", "Moins quatorze pour cent :"), ("67&nbsp;€ deviennent", "soixante-sept euros deviennent"), ("<em>57,62&nbsp;€.</em>", "cinquante-sept euros et soixante-deux centimes.")]),
 ("Enregistre la vidéo pour tes commandes de Noël.", [("<em>Enregistre</em> la vidéo", "Enregistre la vidéo"), ("pour tes commandes", None), ("de Noël.", None)]),
]
SPLITS = [(0.2, 4.119), (4.569, 7.413), (7.863, 10.627), (11.077, 13.856), (14.306, 18.907), (19.357, 24.018), (24.468, 26.769)]
TAIL = 1.8
GAP = 0.2
MINLEN = 1.8

P = '#7b2d6b'   # violet prune
PL = '#f8eaf4'
CSS = '''
body,#stage{background:#f7eef4}
#cam{transform-origin:470px 250px}
#bgtex{background:radial-gradient(circle at 1px 1px,rgba(123,45,107,.10) 2px,transparent 2.5px) 0 0/44px 44px,linear-gradient(160deg,#fff9fc 0%,#f3e3ee 60%,#ead2e3 100%)}
.search .cur{background:''' + P + '''}
.rip{border-color:''' + P + '''}
#sub em{color:#ffd43b}
.ap .hd{margin-bottom:20px}
.ap .row{height:96px}
.ap .row .p{margin-left:auto;font:900 38px Inter;color:#0f172a}
.ap .row .ic{width:80px;height:80px;border-radius:20px;background:#f1f5f9;display:flex;align-items:center;justify-content:center;flex:none}
.ap .row small{font:700 28px Inter;color:#64748b;margin-left:-8px}
.ap .row.hlr{background:''' + PL + ''';border-radius:18px;outline:5px solid ''' + P + '''}
.ap .fr2{display:flex;gap:16px;align-items:center}
.ap .fr2 .fd{flex:1}
.ap .ap2{height:104px;padding:0 26px;border-radius:24px;background:''' + P + ''';color:#fff;font:900 34px Inter;display:flex;align-items:center;white-space:nowrap}
.ap .fd.on{border-color:''' + P + ''';background:''' + PL + '''}
.ap .fd .cd{font:900 46px 'DejaVu Sans Mono',monospace;color:#0f172a;white-space:pre}
.ap .disc{height:88px;display:flex;align-items:center;font:900 30px Inter;color:''' + P + ''';border-bottom:3px solid #eef2f7;white-space:nowrap}
.ap .disc .p{margin-left:auto;font:900 40px Inter;color:''' + P + '''}
.ap .tot{display:flex;align-items:baseline;justify-content:space-between;margin-top:12px;font:900 44px Inter;white-space:nowrap}
.ap .tot b{font:900 68px Inter;letter-spacing:-2px}
.ap .tot s{font:800 36px Inter;color:#94a3b8;text-decoration-color:''' + P + ''';text-decoration-thickness:5px;margin-right:14px}
.ap .ex{font:700 26px Inter;color:#94a3b8;margin-top:2px}
.gain{background:''' + P + ''';box-shadow:0 12px 0 #3d1235}
.endc{background:#2e0f29}
.endc .c{background:#ffd43b;color:#0f172a}
.endc .b{color:#f0bfe3}
.step{background:''' + P + '''}
.hook{position:absolute;left:70px;top:326px;padding:12px 26px;border-radius:22px;background:#fff;border:5px solid #0f172a;box-shadow:8px 8px 0 #0f172a;font:900 48px/1.12 Inter;color:#0f172a;z-index:8;white-space:nowrap}
.hook b{color:''' + P + '''}
.wait{position:absolute;padding:12px 30px;border-radius:24px;background:#e11d48;color:#fff;font:900 70px Inter;border:6px solid #0f172a;box-shadow:10px 10px 0 #0f172a;z-index:9;white-space:nowrap;transform:rotate(-5deg)}
.stk.cb{background:#fff;color:''' + P + '''}
.stk.pl{background:''' + P + ''';color:#fff}
.stk.ye{background:#ffd43b;color:#0f172a;font-family:'DejaVu Sans Mono',monospace}
.ring{position:absolute;border:8px solid #e11d48;border-radius:50%;z-index:9;transform:rotate(-3deg)}
.num4{position:absolute;left:30px;top:640px;display:flex;flex-direction:column;gap:14px;z-index:8}
.num4 span{width:64px;height:64px;border-radius:50%;background:#fff;border:4px solid #0f172a;font:900 34px Inter;color:#0f172a;display:flex;align-items:center;justify-content:center}
.num4 span.on{background:''' + P + ''';color:#fff}
.num4 span.ok{background:#16a34a;color:#fff}
.adr{position:absolute;left:150px;top:640px;width:700px;padding:26px 30px;border-radius:30px;background:#fff;border:5px solid #0f172a;box-shadow:10px 10px 0 #0f172a;z-index:8}
.adr .t{font:900 34px Inter;color:''' + P + ''';letter-spacing:1px}
.adr .l{font:800 40px Inter;color:#0f172a;margin-top:10px;white-space:nowrap}
.adr .s{font:700 28px Inter;color:#94a3b8;margin-top:6px}
.adr .opt{display:flex;gap:16px;margin-top:20px}
.adr .opt span{flex:1;height:84px;border-radius:22px;border:4px solid #cbd5e1;display:flex;align-items:center;justify-content:center;font:900 34px Inter;white-space:nowrap}
.adr .opt span.on{border-color:''' + P + ''';background:''' + PL + ''';color:''' + P + '''}
'''


def cart(qty=1, field='', disc=False, total='67,00 €', old=None, hl=None, gd=None):
    items = [('Pyjama', 'Pyjama', '<small>· taille M</small>', '26,00 €'), ('Plaid', 'Plaid', '', '32,00 €'),
             ('Mug', 'Mug', f'<small>× {qty}</small>', f'{9 * qty},00 €')]
    rows = ''.join(f'<div class="row{" hlr" if hl == k else ""}"><span class="ic">{icon(ic, 68)}</span>{lab}{sm}<span class="p">{pr}</span></div>'
                   for k, (ic, lab, sm, pr) in enumerate(items))
    f = f'<div class="fd on"><span class="cd">{field}</span></div>' if field else '<div class="fd" style="color:#94a3b8">Ajouter un code</div>'
    d = ''
    if disc:
        a = f' data-g="{gd}" data-fx="right"' if gd else ''
        d = f'<div class="disc"{a}>Code promo (-14 %)<span class="p">-9,38 €</span></div>'
    o = f'<s>{old}</s>' if old else ''
    return phone(f'''<div class="hd">Ma commande</div>{rows}
     <div class="lb">Code promo</div>
     <div class="fr2">{f}<div class="ap2">Appliquer</div></div>{d}
     <div class="tot"><span>Total</span><span>{o}<b>{total}</b></span></div><div class="ex">prix d'exemple</div>''')


def nums(k):
    return '<div class="num4">' + ''.join(f'<span class="{"on" if i == k else ("ok" if i < k else "")}">{"✓" if i < k else i}</span>' for i in (1, 2, 3, 4)) + '</div>'


FIELDY = 1050
BODY = search('cadeaux de Noël, code promo ?') + '''
  <div class="scene" data-s="0">''' + cart(qty=2, total='76,00 €') + nums(0) + '''
   <div class="hook">Avant de payer tes cadeaux,<br>vérifie ces <b>4 lignes</b></div>
   <div class="wait" style="left:520px;top:1120px" data-g="0.0" data-fx="stamp">ATTENDS</div></div>
  <div class="scene" data-s="1" data-in="right">''' + step(1, 4, 'LA TAILLE') + '''<div class="zm" data-zg="1.0" data-zs="1.1" style="transform-origin:470px 700px">''' + cart(qty=2, total='76,00 €', hl=0) + '''</div>''' + nums(1) + '''
   <div class="stk pl" style="left:300px;top:840px;transform:rotate(-3deg);font-size:48px" data-g="1.1" data-fx="stamp">guide des tailles ✓</div></div>
  <div class="scene" data-s="2" data-in="left">''' + step(2, 4, 'LA QUANTITÉ') + '''<div class="zm" data-zg="2.0" data-zs="1.1" style="transform-origin:470px 900px">''' + cart(qty=1, total='67,00 €', old='76,00 €', hl=2) + hand(560, 905, '2.1', (240, 400)) + '''</div>''' + nums(2) + '''
   <div class="stk ye" style="left:470px;top:440px;transform:rotate(-3deg);font-size:52px;font-family:Inter" data-g="2.1" data-fx="stamp">× 2 → × 1</div></div>
  <div class="scene" data-s="3" data-in="right">''' + step(3, 4, "L'ADRESSE") + cart(qty=1) + nums(3) + '''
   <div class="abs" style="inset:0;background:rgba(247,238,244,.55);z-index:7"></div>
   <div class="adr" data-g="3.0" data-fx="pop"><div class="t">LIVRAISON</div><div class="l">12 rue des Exemples</div><div class="s">adresse fictive</div>
    <div class="opt"><span class="on" data-g="3.1" data-fx="pop">Chez toi</span><span data-g="3.2" data-fx="pop">Chez la personne</span></div></div>
   <div class="stk cb" style="left:220px;top:1080px;transform:rotate(-2deg);font-size:48px" data-g="3.3" data-fx="stamp">vérifie avant de payer</div></div>
  <div class="scene" data-s="4" data-in="right">''' + step(4, 4, 'CODE PROMO') + '''<div class="zm" data-zg="4.1" data-zs="1.1" style="transform-origin:700px ''' + str(FIELDY) + '''px">''' + cart(field='<span data-g="4.3" data-fx="type">hzklink</span>') + hand(735, FIELDY, '4.2', (200, 380)) + '''</div>''' + nums(4) + '''
   <div class="stk ye" style="left:150px;top:470px;transform:rotate(-2deg);font-size:52px" data-g="4.2" data-fx="stamp">CODE PROMO : hzklink</div></div>
  <div class="scene" data-s="5" data-in="pop"><div class="zm" data-zg="5.0" data-zs="1.04" style="transform-origin:470px 1000px">''' + cart(field='hzklink', disc=True, total='57,62 €', old='67,00 €', gd='5.0') + '''</div>
   <div class="stk cb" style="left:150px;top:450px;transform:rotate(-2deg);font-size:44px" data-g="5.0" data-fx="pop">-14 % = -9,38 €</div>
   <div class="gain" style="left:250px;top:600px;font-size:120px" data-g="5.2" data-fx="stamp" data-slow="5.2">57,62 €</div></div>
  <div class="scene" data-s="6" data-in="pop">''' + cart(field='hzklink', disc=True, total='57,62 €', old='67,00 €') + '''
   <div class="abs" style="inset:0;background:rgba(247,238,244,.92);z-index:7"></div>
   <div class="endc" style="top:440px" data-g="6.0" data-fx="up"><div class="k">✓ TAILLE · QUANTITÉ · ADRESSE<br>✓ CODE PROMO</div><div class="c">hzklink</div><div class="d">-14 % avec le code hzklink</div><div class="b">liens des articles tendance en bio</div></div>
   <div class="cond" style="top:1000px;height:200px;display:flex;align-items:center;justify-content:center;font-size:30px;background:#fff;border:3px solid #7b2d6b" data-g="6.0" data-fx="fade">Prix d'exemple · -14 % avec le code promo hzklink · Offre soumise aux conditions en vigueur</div></div>
'''
