import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
import qg_monabanq10 as M
# Vidéo QG du 20/12/2026 : Monabanq, S1 « L'erreur à éviter », style E (variante « bibliothèque verte »), voix Louis (smallest).
# Sources (lues le 20/12/2026) : https://www.monabanq.com/fr/parrainage.html : prime parrain « jusqu'à 50 € » (50 / 30 selon le compte),
# plaquette tarifaire, pièces justificatives demandées, délai légal de rétractation. Aucun montant écrit : 50 € dit une seule fois à l'oral (phrase de fin).
NAME = 'qg_monabanq12'
TITLE = 'QG Monabanq S1 ecran bibliotheque'
GAP = 0.16
TAIL = 0.7
MINLEN = 1.4
ROOT = ':root{--bg:#edf5ea}'
LINES = [
 ("Parrainage Monabanq : évite d'abord cette erreur.",
  [("<em>Parrainage Monabanq</em> :", None), ("évite d'abord", None), ("cette <em>erreur</em>.", None)]),
 ("Ouvrir un compte sans lire les tarifs.",
  [("Ouvrir un compte", None), ("sans <em>lire</em>", None), ("les <em>tarifs</em>.", None)]),
 ("Lis la plaquette tarifaire du site.",
  [("Lis la <em>plaquette</em>", None), ("tarifaire", None), ("du site.", None)]),
 ("Prépare aussi tes pièces justificatives.",
  [("Prépare aussi", None), ("tes <em>pièces</em>", None), ("justificatives.", None)]),
 ("Et retiens ton droit de rétractation.",
  [("Et retiens", None), ("ton <em>droit</em>", None), ("de <em>rétractation</em>.", None)]),
 ("Si tu veux ouvrir chez Monabanq, je peux te parrainer : écris-moi.",
  [("Si tu veux ouvrir", None), ("chez <em>Monabanq</em>,", None), ("je peux te <em>parrainer</em> :", None), ("écris-moi.", None)]),
 ("Et une fois client, toi aussi tu pourras parrainer tes amis : Monabanq verse jusqu'à 50 € par ami qui remplit les conditions.",
  [("Une fois <em>client</em>,", "Et une fois client,"), ("toi aussi", None), ("tu pourras <em>parrainer</em>", None), ("tes amis :", None), ("<em>un montant</em> par ami", "Monabanq verse jusqu'à 50 € par ami"), ("qui remplit", None), ("les conditions.", None)]),
]
SPLITS = [(0.05, 2.50), (2.88, 4.75), (4.96, 7.03), (7.40, 9.27), (10.17, 11.85), (12.33, 15.76), (16.34, 22.87)]

CSS = (M.CSS.replace('#fdeceb', '#edf5ea').replace('#fff5f4', '#f4faf1').replace('#fbdcd9', '#dcebd5').replace('#f5c6c1', '#c6dcbd')
       .replace('225,29,72', '21,128,61').replace('#7f1d3a', '#14532d').replace('#e11d48', '#15803d').replace('#ffe9ec', '#e3f4e4')
       .replace('#f4d9d6', '#d5e6d0').replace('#f1cfcc', '#cfe3c8').replace('#fdf0ef', '#f1f8ee').replace('#fffafa', '#fbfef9').replace('#fff7f6', '#f7fcf4')
       .replace('#e8b4af', '#a9cfa0').replace('#fecdd3', '#bbf7d0').replace('100,20,30', '20,60,30')) + '''
.cond{top:1010px;font-size:36px;line-height:1.3;color:#0f172a;background:#fff;border:4px solid #14532d;border-radius:22px;padding:16px 20px;left:60px;width:840px;font-weight:800}
.doc{border-radius:26px;border:4px solid #cfe3c8;background:#fbfef9;padding:22px 26px;margin:14px 0;font:800 36px Inter;white-space:nowrap}
.doc small{display:block;font:700 26px Inter;color:#64748b;margin-top:6px}
.doc.hl{background:#fef08a;border-color:#ca8a04}
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:12px;margin-top:20px}
.cal i{height:86px;border-radius:16px;background:#f1f8ee;border:3px solid #cfe3c8;font:800 30px/80px Inter;text-align:center;font-style:normal;color:#475569}
.cal i.on{background:#15803d;color:#fff;border-color:#14532d}
.big{position:absolute;left:60px;top:1260px;width:840px;text-align:center;font:900 76px/1.1 Anton,Inter;color:#14532d;z-index:8}
'''
BODY = '<div class="ment">Lien de parrainage : je touche une prime<br>Offre soumise à conditions</div>' + search('parrainage monabanq') + '''
  <div class="scene" data-s="0">
   <div class="zm" data-zg="0.1" data-zs="1.1" style="transform-origin:470px 1000px">''' + phone('''<div class="hi">Nouveau compte</div>
     <div class="doc">Tarifs<small>à lire avant de signer</small></div>
     <div class="doc">Pièces<small>à préparer</small></div>
     <div class="btn" data-g="0.2" data-fx="fade">Signer</div>''') + '''</div>
   <div class="redst" style="left:140px;top:1250px;transform:rotate(-4deg)" data-g="0.0" data-fx="stamp">L'ERREUR À ÉVITER</div></div>
  <div class="scene" data-s="1" data-in="right">''' + step(1, 4, 'AVANT DE SIGNER') + '''
   ''' + phone('''<div class="hd"><span class="bk">‹</span>Ouverture</div>
     <div class="doc" data-g="1.0" data-fx="up">Conditions<small>« lu et approuvé » ?</small></div>
     <div class="btn" data-g="1.1" data-fx="pop">Signer</div>''') + '''
   ''' + hand(470, 1130, '1.1', frm=(300, 380)) + '''
   <div class="redst" style="left:300px;top:1290px;transform:rotate(-5deg)" data-g="1.2" data-fx="stamp">SANS LIRE ✗</div></div>
  <div class="scene" data-s="2" data-in="right">''' + step(2, 4, 'LES TARIFS') + '''
   <div class="zm" data-zg="2.1" data-zs="1.1" style="transform-origin:470px 900px">''' + phone('''<div class="hd"><span class="bk">‹</span>Plaquette tarifaire</div>
     <div class="doc" data-g="2.0" data-fx="left">Carte bancaire</div>
     <div class="doc hl" data-g="2.1" data-fx="left">Frais du compte</div>
     <div class="doc" data-g="2.2" data-fx="left">Services</div>''') + '''</div>
   <div class="chip" style="left:150px;top:1250px;transform:rotate(-3deg)" data-g="2.2" data-fx="pop">sur le site officiel ✓</div></div>
  <div class="scene" data-s="3" data-in="up">''' + step(3, 4, 'LES PIÈCES') + '''
   ''' + phone('''<div class="hd"><span class="bk">‹</span>Pièces demandées</div>
     <div class="ck" data-g="3.0" data-fx="left"><i>✓</i>Pièce n° 1</div>
     <div class="ck" data-g="3.1" data-fx="left"><i>✓</i>Pièce n° 2</div>
     <div class="ck" data-g="3.2" data-fx="left"><i>✓</i>Pièce n° 3</div>''') + '''
   <div class="stk" style="left:110px;top:1190px;transform:rotate(-4deg)" data-g="3.2" data-fx="stamp">DOSSIER COMPLET</div></div>
  <div class="scene" data-s="4" data-in="right">''' + step(4, 4, 'TON DROIT') + '''
   <div class="zm" data-zg="4.1" data-zs="1.08" style="transform-origin:470px 1000px">''' + phone('''<div class="hd"><span class="bk">‹</span>Rétractation</div>
     <div class="cal">''' + ''.join(f'<i class="{"on" if k < 5 else ""}" data-g="4.{1 if k < 3 else 2}" data-fx="pop"></i>' for k in range(14)) + '''</div>
     <div class="lim" data-g="4.2" data-fx="pop">Droit de rétractation<small>prévu par la loi</small></div>''') + '''</div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="chat" data-g="5.0" data-fx="up"><div class="h"><i></i>Ton ami</div>
    <div class="bb you" data-g="5.0" data-fx="left">Tu peux me parrainer ?</div>
    <div class="bb me" data-g="5.2" data-fx="right">Oui, écris-moi 🤝</div></div>
   <div class="cond" data-g="5.1" data-fx="fade">Offre soumise aux conditions en vigueur. Conditions consultées le 20/12/2026 sur monabanq.com.<br><b>Lien de parrainage : je touche une prime.</b></div></div>
  <div class="scene" data-s="6" data-in="pop">
   <div class="zm" data-zg="6.1" data-zs="1.06" style="transform-origin:470px 1000px">''' + phone('''<div class="hd"><span class="bk">‹</span>Parrainage</div>
     <div class="mail" data-g="6.0" data-fx="up"><small>à ton ami</small><b>Invitation envoyée</b><p>Il ouvre son compte</p></div>
     <div class="ck" data-g="6.2" data-fx="left"><i>✓</i>Conditions remplies</div>
     <div class="btn" data-g="6.1" data-fx="pop">Parrainer un ami</div>''') + '''</div>
   <div class="chip" style="left:150px;top:1300px" data-g="6.4" data-fx="pop">une fois client, à ton tour</div></div>
'''
JS = M.JS
