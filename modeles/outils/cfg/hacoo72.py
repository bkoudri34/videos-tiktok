import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from alerte import *
from hacoo_items import ICONS
# Hacoo, 03/12/2026, vidéo 1 (compte affiliation, tâche de 12:47) - style A « Alerte stickers », gribouillis violet lavande.
# Sujet R (retours) : « STOP : 3 erreurs avant ta première commande » : ① taille habituelle -> mesure à plat + guide ; ② sans les avis avec photos ;
# ③ remboursement à la légère (« des utilisateurs racontent… ») -> revends en seconde main ; bon réflexe : code promo hzklink -14 %
# -> panier d'exemple survêt 38 € + baskets 45 € = 83,00 € -> -11,62 € -> 71,38 € (ralenti) -> fin « enregistre / envoie-la ».
# Calcul : 83,00 × 0,14 = 11,62 ; 83,00 × 0,86 = 71,38 ; 83,00 - 11,62 = 71,38. Prix d'exemple, articles génériques sans marque.
# Règle du 26/11 : « Hacoo » n'est JAMAIS écrit à l'image (ni sous-titres) : seulement dit à l'oral (« l'appli Hacou », « code promo Hacou »).
# Voix : Marc (azure, fr-FR-Marc:MAI-Voice-2.1), speed 1.08, une synthèse par réplique, aucune réplique refaite ; silences internes plafonnés
# à 0,16 s, atempo 1.17, -19 LUFS, 0,2 s au début et 0,3 s entre les répliques (SPLITS).
NAME = 'hacoo72'
TITLE = 'Alerte premiere commande lavande'
MINLEN = 1.6
GAP = 0.18
TAIL = 1.8
LINES = [
 ("Première commande sur l'appli Hacou ? Stop, évite ces trois erreurs.", [(kara("Première commande"), None), (kara("sur l'appli ?"), "sur l'appli Hacou ?"), (kara("<i>Stop,</i> évite"), None), (kara("ces <em>3 erreurs.</em>"), "ces trois erreurs.")]),
 ("Un : prendre ta taille habituelle. Mesure plutôt un vêtement à plat et compare au guide.", [(kara("<em>Un :</em> prendre"), None), (kara("ta taille habituelle."), None), (kara("Mesure plutôt un vêtement"), None), (kara("<em>à plat</em>"), None), (kara("et compare au guide."), None)]),
 ("Deux : commander sans regarder les avis avec photos. Ce sont eux qui montrent la vraie taille.", [(kara("<em>Deux :</em> commander"), None), (kara("sans regarder"), None), (kara("les <em>avis avec photos.</em>"), None), (kara("Ce sont eux qui montrent"), None), (kara("la vraie taille."), None)]),
 ("Trois : demander un remboursement à la légère. Des utilisateurs racontent que leur compte a été bloqué.", [(kara("<em>Trois :</em> demander"), None), (kara("un remboursement"), None), (kara("<i>à la légère.</i>"), None), (kara("Des utilisateurs racontent"), None), (kara("que leur compte a été bloqué."), None)]),
 ("Si ça ne te va pas, revends-le en seconde main.", [(kara("Si ça ne te va pas,"), None), (kara("revends-le"), None), (kara("en <em>seconde main.</em>"), None)]),
 ("Et avant de payer : code promo Hacou, H, Z, K, link. Quatre-vingt-trois euros deviennent soixante et onze euros trente-huit.", [(kara("Et avant de payer :"), None), (kara("<em>code promo</em>"), "code promo Hacou,"), ('<u>hzklink</u>', "H, Z, K, link."), (kara("<em>83 €</em> deviennent"), "Quatre-vingt-trois euros deviennent"), (kara("<i>71,38 €</i>"), "soixante et onze euros trente-huit.")]),
 ("Enregistre la vidéo pour ta première commande.", [(kara("<em>Enregistre</em> la vidéo"), None), (kara("pour ta première commande."), None)]),
]
SPLITS = [(0.2, 3.09), (3.39, 7.685), (7.985, 12.653), (12.953, 18.046), (18.346, 20.705), (21.005, 26.991), (27.291, 29.351)]

SIZES = '''<rect class="ol" x="20" y="20" width="360" height="260" rx="22" fill="#fff"/>
<rect x="20" y="20" width="360" height="62" rx="22" fill="#a98bff" stroke="#141414" stroke-width="8"/>
<text x="200" y="64" text-anchor="middle" font-family="Inter,Arial Black,sans-serif" font-weight="900" font-size="34" fill="#141414">GUIDE DES TAILLES</text>
''' + ''.join(f'<text x="{70+k*86}" y="140" text-anchor="middle" font-family="Inter,Arial Black,sans-serif" font-weight="900" font-size="38" fill="#141414">{t}</text><rect x="{40+k*86}" y="165" width="60" height="{30+k*16}" rx="8" fill="#e6dcff" stroke="#141414" stroke-width="5"/>' for k, t in enumerate(['S', 'M', 'L', 'XL']))
RULER = '<rect class="ol" x="10" y="20" width="380" height="70" rx="10" fill="#ffd84a"/>' + ''.join(f'<line x1="{30+k*20}" y1="20" x2="{30+k*20}" y2="{50 if k%5 else 66}" stroke="#141414" stroke-width="5"/>' for k in range(18))
PHONE = '''<rect class="ol" x="70" y="10" width="260" height="440" rx="40" fill="#141414"/><rect x="88" y="50" width="224" height="370" rx="20" fill="#fff"/>
<text x="200" y="90" text-anchor="middle" font-family="Inter,Arial Black,sans-serif" font-weight="900" font-size="24" fill="#141414">AVIS (photos)</text>
''' + ''.join(f'<rect x="{102+k*72}" y="110" width="60" height="60" rx="10" fill="{c}" stroke="#141414" stroke-width="4"/>' for k, c in enumerate(['#cbbcff', '#ffd2a8', '#bfe8d2'])) + \
 ''.join(f'<text x="104" y="{220+r*62}" font-family="DejaVu Sans" font-size="34" fill="#f5b400">★★★★<tspan fill="#d6d0c6">★</tspan></text><rect x="104" y="{232+r*62}" width="{180-r*30}" height="12" rx="6" fill="#d6d0c6"/>' for r in range(3))
TAGSM = '''<path class="ol" d="M40 60 H250 L330 140 L250 220 H40 Z" fill="#bfe8d2"/><circle cx="250" cy="140" r="16" fill="#fff" stroke="#141414" stroke-width="8"/>
<text x="140" y="130" text-anchor="middle" font-family="Inter,Arial Black,sans-serif" font-weight="900" font-size="32" fill="#141414">SECONDE</text>
<text x="140" y="178" text-anchor="middle" font-family="Inter,Arial Black,sans-serif" font-weight="900" font-size="32" fill="#141414">MAIN</text>'''
SMALLGRID = ''.join(avatar(90 + 150 * (k % 3), 90 + 150 * (k // 3), s, h, m) for k, (s, h, m) in enumerate([
    ('#f2c59a', '#3b2a20', 'smile'), ('#c98b5e', '#141414', 'flat'), ('#f6d3b3', '#e0a84a', 'sad'),
    ('#8d5a3b', '#141414', 'smile'), ('#f2c59a', '#7a4a2a', 'sad'), ('#e0ac7e', '#2a2a2a', 'flat')])) + banned(240, 90, '3.4') + banned(390, 240, '3.4')

CSS = '''
.dood span{color:#a98bff;opacity:.6}
#sub u{display:inline-block;padding:2px 20px 6px;margin:0 4px;border-radius:12px;background:#ffd84a;color:#141414;border:5px solid #141414;text-decoration:none;text-transform:none;font-family:'DejaVu Sans Mono',Menlo,monospace}
.lc{text-transform:none!important}
.tk{left:170px;width:740px;padding:22px 40px 20px;font:800 34px Inter,'Arial Black',sans-serif}
.tk .r{display:flex;justify-content:space-between;padding:5px 0;white-space:nowrap}
.tk .r.red{color:#ee3b3b}
.tk .tot{border-top:5px dashed #141414;margin-top:8px;padding-top:10px;font-size:50px}
.tk .ex{text-align:center;font:700 24px Inter,sans-serif;color:#6b6257;margin-top:6px}
.st{position:relative;display:inline-block}
.st:after{content:'';position:absolute;left:-4px;right:-4px;top:52%;height:5px;background:#ee3b3b;transform:rotate(-4deg)}
.cp{left:150px;width:780px;padding:24px 40px 26px}
.cp .lab{font:900 32px Inter,'Arial Black',sans-serif;letter-spacing:2px}
.cp .f{margin-top:12px;height:100px;border:6px solid #141414;border-radius:20px;background:#fff;display:flex;align-items:center;padding:0 28px;font:900 62px 'DejaVu Sans Mono',Menlo,monospace}
.note{position:absolute;left:150px;width:780px;text-align:center;font:700 italic 30px Inter,sans-serif;color:#4a4238}
.cond{position:absolute;left:90px;width:900px;text-align:center;font:700 28px Inter,sans-serif;color:#4a4238}
'''


def ic(name, x, y, s=170, g=None):
    return stk(x, y, s, s, ICONS[name], g=g, vb='0 0 200 200')


TOP = '<div class="r"><span>Survêt</span><span>38,00 €</span></div><div class="r"><span>Baskets</span><span>45,00 €</span></div>'

BODY = chrome() + '''
  <div class="scene" data-s="0">''' + tag('PREMIÈRE COMMANDE') + ban('⚠ STOP', 300, 'red', rot=-3, size=96) + ban('3 erreurs avant ta', 445, size=62, rot=1) + ban('première commande', 560, 'yel', size=62, rot=-1) + ic('Survêt', 150, 720, 330) + ic('Baskets', 560, 740, 330) + red_circle(520, 700, 400, 380, '0.2') + '''
   <div class="ban" style="top:1440px"><span class="pill" style="background:#ffd84a;font-size:36px">CODE PROMO : <span class="mono lc">hzklink</span> · -14 %</span></div></div>
  <div class="scene" data-s="1" data-in="pop">''' + tag('① LA TAILLE') + ban('✖ Ta taille habituelle', 300, 'red', g='1.0', size=56, rot=-2) + stk(190, 430, 700, 525, SIZES, g='1.2', vb='0 0 400 300') + stk(240, 940, 600, 142, RULER, g='1.3', fx='left', vb='0 0 400 95') + ban('✔ Mesure à plat + guide', 1060, 'grn', g='1.3', size=50, rot=2) + '''</div>
  <div class="scene" data-s="2" data-in="right">''' + tag('② LES AVIS') + ban('✖ Sans lire les avis', 300, 'red', g='2.0', size=56, rot=2) + stk(330, 420, 420, 485, PHONE, g='2.2', vb='0 0 400 460') + ban('✔ Avis avec photos', 940, 'grn', g='2.2', size=56, rot=-2) + '<div class="note" style="top:1050px" data-g="2.3" data-fx="fade">elles montrent la vraie taille</div></div>' + '''
  <div class="scene" data-s="3" data-in="pop">''' + tag('③ REMBOURSEMENT') + ban('✖ Rembourser à la légère', 300, 'red', g='3.1', size=52, rot=-2) + stk(120, 470, 300, 300, PADLOCK, g='3.2', vb='0 0 400 400') + stk(470, 450, 480, 320, SMALLGRID, g='3.3', vb='0 0 480 320') + '''
   <div class="note" style="top:830px" data-g="3.3" data-fx="fade">« des utilisateurs racontent un compte bloqué »</div></div>
  <div class="scene" data-s="4" data-in="right">''' + tag('MON CONSEIL') + ban('Trop petit ?', 300, 'yel', size=64, rot=-2) + stk(160, 440, 380, 380, tee('#a98bff'), g='4.0', vb='0 0 400 330') + stk(560, 520, 370, 260, TAGSM, g='4.1', fx='stamp', vb='0 0 370 260') + ban('✔ Revends-le en seconde main', 900, 'grn', g='4.2', size=48, rot=2) + '''</div>
  <div class="scene" data-s="5" data-in="pop">''' + tag('LE BON RÉFLEXE') + '''
   <div class="card cp" style="top:290px"><div class="lab">CODE PROMO</div><div class="f"><span class="lc" data-g="5.2" data-fx="type">hzklink</span></div></div>
   <div class="card tk" style="top:600px">''' + TOP + '''
    <div class="r"><span>Sous-total</span><span class="st" data-g="5.3" data-fx="strike">83,00 €</span></div><div class="r red" data-g="5.3" data-fx="left"><span>Code promo -14 %</span><span>-11,62 €</span></div>
    <div class="r tot"><span>Total</span><span data-g="5.4" data-fx="stamp" data-slow="5.4">71,38 €</span></div><div class="ex">prix d'exemple</div></div></div>
  <div class="scene" data-s="6" data-in="pop">''' + tag('PARTAGE') + stk(430, 280, 220, 300, BOOKMARK, g='6.0', vb='0 0 260 320') + ban('Enregistre cette vidéo', 620, size=52, g='6.0', rot=-2) + ban('Envoie-la ↗', 735, 'red', g='6.1', rot=2, size=56) + '''
   <div class="ban" style="top:860px" data-g="6.1" data-fx="up"><span class="pill" style="background:#ffd84a;font-size:44px">CODE PROMO : <span class="mono lc">hzklink</span></span></div>
   <div class="ban" style="top:955px" data-g="6.1" data-fx="up"><span class="pill" style="background:#fff;font-size:38px">-14 % avec le code <span class="mono lc">hzklink</span></span></div>
   <div class="ban" style="top:1040px" data-g="6.1" data-fx="up"><span class="pill" style="background:#fff;font-size:34px">liens des articles tendance en bio</span></div>
   <div class="cond" style="top:1440px">Offre soumise aux conditions en vigueur · prix d'exemple</div></div>
'''
