import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
import qg_monabanq10 as M
# Vidéo QG du 26/12/2026 : Hello bank + BoursoBank, scénario S8 « Duel sans chiffres », style E (variante « cuisine beurre »), voix Clémence (gradium).
# Sources (lues le 26/12/2026) : boursobank.com/banque-en-ligne (outil de budget Wicount, cartes) ; hellobank.fr (carte virtuelle dès l'ouverture, offres Hello One / Prime ; parrain 20 € par parrainage validé, https://www.hellobank.fr/fr/votre-offre-parrainage/).
# Seul montant : 20 € dit une fois à l'oral (phrase de fin).
NAME = 'qg_hellobank7'
TITLE = 'QG Hello bank x BoursoBank S8 ecran cuisine'
GAP = 0.16
TAIL = 0.7
MINLEN = 1.4
ROOT = ':root{--bg:#fbf3d9}'
LINES = [
 ("Hello bank ou BoursoBank : laquelle pour toi ?",
  [("<em>Hello bank</em> ou", None), ("<em>BoursoBank</em> :", None), ("laquelle", None), ("pour toi ?", None)]),
 ("Budget à suivre ? BoursoBank a un outil dédié.",
  [("<em>Budget</em>", None), ("à suivre ?", None), ("BoursoBank", None), ("a un outil dédié.", None)]),
 ("Payer dès l'ouverture ? Hello bank propose une carte virtuelle.",
  [("Payer dès", None), ("l'<em>ouverture</em> ?", None), ("Hello bank", None), ("propose une", None), ("carte <em>virtuelle</em>.", None)]),
 ("Ça dépend de ton usage, pas d'un classement.",
  [("Ça dépend", None), ("de ton <em>usage</em>,", None), ("pas d'un", None), ("<em>classement</em>.", None)]),
 ("Si tu veux ouvrir chez Hello bank, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>Hello bank</em>,", None), ("je peux te", None), ("<em>parrainer</em> :", None), ("écris-moi.", None)]),
 ("Une fois client, toi aussi tu parraines : Hello bank verse 20 € par ami qui remplit les conditions.",
  [("Une fois <em>client</em>,", None), ("toi aussi", None), ("tu <em>parraines</em>", None), ("Hello bank verse", None), ("<em>un montant</em> par ami", "Hello bank verse 20 € par ami"), ("qui remplit", None), ("les conditions.", None)]),
]
SPLITS = [(0.05, 2.30), (2.78, 5.40), (5.90, 9.14), (9.43, 11.40), (11.86, 14.75), (15.28, 20.40)]
CSS = (M.CSS.replace('#fdeceb', '#fbf3d9').replace('#fff5f4', '#fdf8e6').replace('#fbdcd9', '#f6e9b8').replace('#f5c6c1', '#ecd98b')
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
BODY = '<div class="ment">Lien de parrainage : je touche une prime<br>Offre soumise à conditions</div>' + search('parrainage hello bank') + '''
  <div class="scene" data-s="0">
   <div class="zm" data-zg="0.1" data-zs="1.1" style="transform-origin:470px 1000px">''' + phone('''<div class="hi">Ta banque en ligne</div>
     <div class="doc">Hello bank<small>carte virtuelle</small></div>
     <div class="doc">BoursoBank<small>outil de budget</small></div>
     <div class="btn" data-g="0.2" data-fx="fade">Laquelle ?</div>''') + '''</div>
   <div class="redst" style="left:120px;top:1250px;transform:rotate(-4deg)" data-g="0.0" data-fx="stamp">HELLO BANK OU BOURSOBANK ?</div></div>
  <div class="scene" data-s="1" data-in="right">''' + step(1, 3, 'LE BUDGET') + '''
   <div class="zm" data-zg="1.1" data-zs="1.08" style="transform-origin:470px 1000px">''' + phone('''<div class="hd"><span class="bk">‹</span>Mon budget</div>
     <div class="doc" data-g="1.0" data-fx="left">Courses<small>suivi par catégorie</small></div>
     <div class="doc hl" data-g="1.1" data-fx="left">Sorties<small>suivi par catégorie</small></div>
     <div class="doc" data-g="1.2" data-fx="left">Transports<small>suivi par catégorie</small></div>''') + '''</div>
   <div class="chip" style="left:150px;top:1250px;transform:rotate(-3deg)" data-g="1.2" data-fx="pop">BoursoBank : outil de budget ✓</div></div>
  <div class="scene" data-s="2" data-in="up">''' + step(2, 3, "L'OUVERTURE") + '''
   ''' + phone('''<div class="hd"><span class="bk">‹</span>Ma carte</div>
     <div class="ck" data-g="2.0" data-fx="left"><i>✓</i>Carte virtuelle</div>
     <div class="ck" data-g="2.1" data-fx="left"><i>✓</i>Premiers achats</div>
     <div class="btn" data-g="2.2" data-fx="pop">Payer</div>''') + '''
   <div class="stk" style="left:110px;top:1190px;transform:rotate(-4deg)" data-g="2.3" data-fx="stamp">HELLO BANK ✓</div></div>
  <div class="scene" data-s="3" data-in="right">''' + step(3, 3, 'TON USAGE') + '''
   <div class="zm" data-zg="3.1" data-zs="1.08" style="transform-origin:470px 1000px">''' + phone('''<div class="hd"><span class="bk">‹</span>Mon usage</div>
     <div class="doc" data-g="3.0" data-fx="up">Je suis mon budget</div>
     <div class="doc" data-g="3.1" data-fx="up">Je paie en ligne</div>
     <div class="lim" data-g="3.2" data-fx="pop">Pas de classement<small>à toi de voir</small></div>''') + '''</div></div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="chat" data-g="4.0" data-fx="up"><div class="h"><i></i>Ton ami</div>
    <div class="bb you" data-g="4.0" data-fx="left">Tu peux me parrainer ?</div>
    <div class="bb me" data-g="4.3" data-fx="right">Oui, écris-moi 🤝</div></div>
   <div class="cond" data-g="4.1" data-fx="fade">Offre soumise aux conditions en vigueur. Conditions consultées le 26/12/2026 sur hellobank.fr et boursobank.com.<br><b>Lien de parrainage : je touche une prime.</b></div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="zm" data-zg="5.1" data-zs="1.06" style="transform-origin:470px 1000px">''' + phone('''<div class="hd"><span class="bk">‹</span>Parrainage</div>
     <div class="mail" data-g="5.0" data-fx="up"><small>à ton ami</small><b>Invitation envoyée</b><p>Il ouvre son compte</p></div>
     <div class="ck" data-g="5.2" data-fx="left"><i>✓</i>Conditions remplies</div>
     <div class="btn" data-g="5.1" data-fx="pop">Parrainer un ami</div>''') + '''</div>
   <div class="chip" style="left:150px;top:1300px" data-g="5.4" data-fx="pop">sous conditions</div></div>
'''
JS = M.JS
