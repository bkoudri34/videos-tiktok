import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
import qg_monabanq10 as M
# Vidéo QG du 02/01/2027 : BoursoBank, scénario S6 « Ce que personne ne te dit », style E (variante « chambre lavande »), voix Clémence (gradium).
# Sources (lues le 02/01/2027) : boursobank.com (FAQ : carte utilisable avant réception via Apple Pay / Google Pay / Samsung Pay dès le mail de commande, suivi dans la rubrique Cartes) ; prime parrain non chiffrée sur le site (montant de l'offre en cours) → fin sans chiffre.
NAME = 'qg_boursorama15'
TITLE = 'QG BoursoBank S6 ecran chambre'
GAP = 0.16
TAIL = 0.7
MINLEN = 1.4
ROOT = ':root{--bg:#ece8fb}'
LINES = [
 ("Parrainage BoursoBank : ce que personne ne te dit sur la carte.",
  [("Ce que <em>personne</em>", None), ("ne te dit", None), ("sur la <em>carte</em>", None)]),
 ("Tu peux payer avant de la recevoir.",
  [("Tu peux <em>payer</em>", None), ("avant de", None), ("la <em>recevoir</em>", None)]),
 ("Dès le mail de commande, ouvre l'appli, rubrique Cartes, ajoute-la à Apple Pay ou Google Pay.",
  [("Dès le <em>mail</em>", None), ("ouvre l'<em>appli</em>,", None), ("rubrique <em>Cartes</em>,", None), ("ajoute-la à", None), ("Apple Pay", None), ("ou Google Pay", None)]),
 ("Si tu veux ouvrir chez BoursoBank, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>BoursoBank</em>,", None), ("je peux te", None), ("<em>parrainer</em> :", None), ("écris-moi.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer : BoursoBank prévoit une prime pour chaque ami qui remplit les conditions.",
  [("Une fois <em>client</em>,", None), ("toi aussi", None), ("tu pourras", None), ("<em>parrainer</em>", None), ("BoursoBank prévoit", None), ("une prime par ami", None), ("sous conditions.", None)]),
]
CSS = (M.CSS.replace('#fdeceb', '#ece8fb').replace('#fff5f4', '#f4f1fd').replace('#fbdcd9', '#ddd6f5').replace('#f5c6c1', '#c9bff0')
       .replace('225,29,72', '202,138,4').replace('#7f1d3a', '#713f12').replace('#e11d48', '#ca8a04').replace('#ffe9ec', '#fef3c7')
       .replace('#f4d9d6', '#f1e2a6').replace('#f1cfcc', '#ecd98b').replace('#fdf0ef', '#fdf6dc').replace('#fffafa', '#fffdf3').replace('#fff7f6', '#fffbea')
       .replace('#e8b4af', '#e3c766').replace('#fecdd3', '#fde68a').replace('100,20,30', '90,60,10')) + '''
.cond{top:1010px;font-size:40px;line-height:1.3;color:#0f172a;background:#fff;border:4px solid #713f12;border-radius:22px;padding:16px 20px;left:60px;width:840px;font-weight:800}
.doc{border-radius:26px;border:4px solid #ecd98b;background:#fffdf3;padding:22px 26px;margin:14px 0;font:800 36px Inter;white-space:nowrap}
.doc small{display:block;font:700 26px Inter;color:#64748b;margin-top:6px}
.doc.hl{background:#fef08a;border-color:#ca8a04}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:12px;margin-top:20px}
.cal i{height:86px;border-radius:16px;background:#fdf6dc;border:3px solid #ecd98b;font:800 30px/80px Inter;text-align:center;font-style:normal;color:#475569}
.cal i.on{background:#ca8a04;color:#fff;border-color:#713f12}
.big{position:absolute;left:60px;top:1260px;width:840px;text-align:center;font:900 76px/1.1 Anton,Inter;color:#713f12;z-index:8}
'''
BODY = '<div class="ment">Lien de parrainage : je touche une prime<br>Offre soumise à conditions</div>' + search('parrainage boursobank') + '''
  <div class="scene" data-s="0">
   <div class="zm" data-zg="0.1" data-zs="1.1" style="transform-origin:470px 1000px">''' + phone('''<div class="hi">Ta carte bancaire</div>
     <div class="doc">Commande<small>confirmée par mail</small></div>
     <div class="doc">Livraison<small>quelques jours</small></div>
     <div class="btn" data-g="0.2" data-fx="fade">Et en attendant ?</div>''') + '''</div>
   <div class="redst" style="left:120px;top:1250px;transform:rotate(-4deg)" data-g="0.0" data-fx="stamp">CE QU'ON NE TE DIT PAS</div></div>
  <div class="scene" data-s="1" data-in="right">''' + step(1, 3, 'AVANT LA CARTE') + '''
   <div class="zm" data-zg="1.0" data-zs="1.08" style="transform-origin:470px 1000px">''' + phone('''<div class="hd"><span class="bk">‹</span>Paiement</div>
     <div class="doc" data-g="1.0" data-fx="left">Carte en route<small>pas encore reçue</small></div>
     <div class="doc hl" data-g="1.1" data-fx="left">Paiement mobile ✓<small>déjà possible</small></div>
     <div class="btn" data-g="1.2" data-fx="pop">Payer</div>''') + '''</div></div>
  <div class="scene" data-s="2" data-in="up">''' + step(2, 3, "DANS L'APPLI") + '''
   ''' + phone('''<div class="hd"><span class="bk">‹</span>Cartes</div>
     <div class="ck" data-g="2.0" data-fx="left"><i>✓</i>Mail de commande reçu</div>
     <div class="ck" data-g="2.2" data-fx="left"><i>✓</i>Rubrique Cartes</div>
     <div class="ck" data-g="2.4" data-fx="left"><i>✓</i>Apple Pay ou Google Pay</div>''') + '''
   <div class="stk" style="left:110px;top:1190px;transform:rotate(-4deg)" data-g="2.5" data-fx="stamp">DANS L'APPLI ✓</div></div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="chat" data-g="3.0" data-fx="up"><div class="h"><i></i>Ton ami</div>
    <div class="bb you" data-g="3.0" data-fx="left">Tu peux me parrainer ?</div>
    <div class="bb me" data-g="3.3" data-fx="right">Oui, écris-moi 🤝</div></div>
   <div class="cond" data-g="3.1" data-fx="fade">Offre soumise aux conditions en vigueur. Conditions consultées le 02/01/2027 sur boursobank.com.<br><b>Lien de parrainage : je touche une prime.</b></div></div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="zm" data-zg="4.1" data-zs="1.06" style="transform-origin:470px 1000px">''' + phone('''<div class="hd"><span class="bk">‹</span>Parrainage</div>
     <div class="mail" data-g="4.0" data-fx="up"><small>à ton ami</small><b>Invitation envoyée</b><p>Il ouvre son compte</p></div>
     <div class="ck" data-g="4.2" data-fx="left"><i>✓</i>Conditions remplies</div>
     <div class="btn" data-g="4.1" data-fx="pop">Parrainer un ami</div>''') + '''</div>
   <div class="chip" style="left:150px;top:1300px" data-g="4.4" data-fx="pop">sous conditions</div></div>
'''
JS = M.JS
