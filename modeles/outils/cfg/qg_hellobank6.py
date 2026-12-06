import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from qg_ecran import *
# Vidéo QG du 06/12/2026 : Hello bank. Format F18 « Parraine à ton tour », style E (variante « bureau lavande », téléphone indigo).
# Règles anti-bannissement : aucun montant écrit ; un seul niveau ; plafond « fixé par la banque » en mots.
# Offre vérifiée le 06/12/2026 sur https://www.hellobank.fr/fr/votre-offre-parrainage/ : parrain 20 € par parrainage validé, limité à
# 20 parrainages par année civile ; opération jusqu'au 08/12/2026 à 15 h => PAS de total annuel (offre finie avant 12 mois).
# Voix : Leo (xai / tts), une synthèse par réplique, atempo 1.05.
NAME = 'qg_hellobank6'
TITLE = 'QG Hello bank F18 ecran'
GAP = 0.18
TAIL = 0.7
MINLEN = 1.4
ROOT = ':root{--bg:#e8ebf7}'
LINES = [
 ("Parrainage Hello bank : une fois client, à toi de parrainer.",
  [("<em>Parrainage Hello bank</em> :", None), ("une fois client,", None), ("à toi de <em>parrainer</em>.", None)]),
 ("Avec mon lien, tu ouvres ton compte et remplis les conditions.",
  [("Avec mon <em>lien</em>,", None), ("tu ouvres ton compte", None), ("et remplis les <em>conditions</em>.", None)]),
 ("Puis tu invites tes amis : une prime par ami.",
  [("Puis tu invites", None), ("tes <em>amis</em> :", None), ("une prime <em>par ami</em>.", None)]),
 ("Au maximum 20 € par ami, dans la limite de vingt parrainages par an fixée par la banque, seulement si chacun de tes amis remplit les conditions. Ce n'est pas garanti.",
  [("Au <em>maximum</em>", "Au maximum vingt euros"), ("<em>par ami</em>,", "par ami,"), ("limite <em>fixée</em> par la banque,", "dans la limite de vingt parrainages par an fixée par la banque,"),
   ("seulement si <i>chacun</i>", None), ("de tes amis remplit", None), ("les conditions.", None), ("Ce n'est <i>pas garanti</i>.", None)]),
 ("Et moi, je ne touche rien sur les amis de mes filleuls.",
  [("Et moi,", None), ("je ne touche <em>rien</em>", None), ("sur les amis de mes filleuls.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi en <em>privé</em>.", None)]),
 ("Ton premier invité, ce serait qui ? Dis-le en commentaire.",
  [("Ton premier <em>invité</em>,", None), ("ce serait qui ?", None), ("Dis-le en <em>commentaire</em>.", None)]),
]
SPLITS = [(0.3, 3.488), (3.988, 6.974), (7.474, 9.774), (10.274, 18.891), (19.391, 21.829), (22.329, 24.543), (25.043, 27.783)]

CSS = '''
html,body,#stage{background:#e8ebf7}
#bgtex{background:radial-gradient(circle at 1px 1px,rgba(79,70,229,.13) 2px,transparent 2.5px) 0 0/40px 40px,linear-gradient(165deg,#f4f5fd 0%,#e3e6f6 55%,#d3d8ef 100%)}
#vig{background:radial-gradient(120% 90% at 45% 45%,rgba(0,0,0,0) 62%,rgba(30,30,100,.16) 100%)}
.ment{position:absolute;left:30px;top:206px;width:870px;padding:10px 14px;border-radius:18px;background:#1f2937;color:#fff;font:800 33px/1.25 Inter;text-align:center;z-index:12}
.search{top:306px;border-color:#2a2a6b}
.search .cur{background:#4f46e5}
.step{top:416px;background:#2a2a6b}
.ph{top:490px;background:#2a2a6b}
.ph .isl{background:#2a2a6b}
#sub{left:60px;width:840px;font-size:62px;-webkit-text-stroke:0;text-shadow:5px 0 0 #0f172a,-5px 0 0 #0f172a,0 5px 0 #0f172a,0 -5px 0 #0f172a,4px 4px 0 #0f172a,-4px 4px 0 #0f172a,4px -4px 0 #0f172a,-4px -4px 0 #0f172a,0 9px 0 #0f172a}
.rip{border-color:#4f46e5}
.ap .btn{background:#4f46e5}
.hi{font:900 46px Inter;margin-bottom:22px}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.tl{height:196px;border-radius:30px;background:#f1f2fb;border:4px solid #d9dcf0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:10px;font:800 34px Inter;color:#334155}
.tl span{font-size:60px;line-height:1}
.tl.par{background:#eef2ff;border-color:#4f46e5;color:#4f46e5;box-shadow:0 0 0 8px rgba(15,118,110,.18)}
.mail{border-radius:28px;border:4px solid #d9dcf0;background:#fafaff;padding:22px 24px;margin-bottom:22px}
.mail small{display:block;font:700 26px Inter;color:#94a3b8}
.mail b{display:block;font:900 38px/1.2 Inter;margin-top:6px}
.mail p{font:700 28px/1.3 Inter;color:#64748b;margin-top:6px}
.ck{display:flex;align-items:center;gap:20px;height:100px;border-radius:24px;border:4px solid #d1fae5;background:#f0fdf4;padding:0 24px;font:800 36px Inter;margin:16px 0;white-space:nowrap}
.ck i{width:58px;height:58px;border-radius:50%;background:#16a34a;color:#fff;font:900 34px/58px Inter;text-align:center;font-style:normal;flex:none}
.fr{display:flex;align-items:center;gap:20px;height:104px;border-bottom:3px solid #e4e6f4;font:800 36px Inter;white-space:nowrap}
.fr .av{width:66px;height:66px;border-radius:50%;flex:none}
.fr .ok{margin-left:auto;color:#16a34a;font:900 34px Inter}
.chip{position:absolute;padding:12px 24px;border-radius:20px;background:#fff;border:4px solid #2a2a6b;font:800 32px Inter;white-space:nowrap;z-index:7;box-shadow:6px 6px 0 #2a2a6b}
.slots{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin:26px 0 10px}
.slots i{height:120px;border-radius:24px;border:4px dashed #b9bfe0;background:#f6f7fd;position:relative;font-style:normal}
.slots i b{position:absolute;left:50%;top:50%;width:70px;height:70px;margin:-35px 0 0 -35px;border-radius:50%}
.lim{border-radius:24px;background:#2a2a6b;color:#fff;padding:20px 24px;font:900 38px/1.25 Inter;text-align:center;margin-top:24px}
.lim small{display:block;font:700 26px Inter;color:#c7d2fe;margin-top:6px}
.redst{position:absolute;padding:10px 26px;border-radius:16px;border:6px solid #dc2626;color:#dc2626;background:rgba(255,255,255,.94);font:900 54px Inter;white-space:nowrap;z-index:8}
.tree{position:relative;height:420px}
.tree .me{position:absolute;left:186px;top:0;width:200px;height:200px;border-radius:50%;background:#2a2a6b;color:#fff;font:900 44px/200px Inter;text-align:center}
.tree .f{position:absolute;top:250px;width:150px;text-align:center;font:800 28px Inter;color:#334155}
.tree .f b{display:block;width:120px;height:120px;margin:0 auto 10px;border-radius:50%;border:5px solid #16a34a}
.tree svg{position:absolute;left:0;top:0}
.lvl{border-radius:22px;background:#fef3c7;border:4px solid #2a2a6b;padding:16px 22px;font:900 36px Inter;text-align:center}
.inp{height:110px;border-radius:26px;border:4px solid #4f46e5;background:#eef2ff;display:flex;align-items:center;padding:0 28px;font:800 40px Inter;color:#94a3b8;white-space:nowrap;margin-top:16px}
.inp .c2{width:4px;height:56px;background:#4f46e5;margin-left:6px}
.chat{position:absolute;left:80px;top:500px;width:780px;border-radius:44px;background:#fff;border:5px solid #2a2a6b;box-shadow:12px 12px 0 #2a2a6b;padding:30px 30px 34px;z-index:7}
.chat .h{display:flex;align-items:center;gap:18px;font:900 36px Inter;padding-bottom:18px;border-bottom:3px solid #e4e6f4}
.chat .h i{width:64px;height:64px;border-radius:50%;background:#f4a261;flex:none}
.bb{max-width:560px;margin-top:24px;padding:20px 28px;border-radius:34px;font:800 38px/1.25 Inter}
.bb.you{background:#e4e6f4;border-bottom-left-radius:8px}
.bb.me{margin-left:auto;background:#4f46e5;color:#fff;border-bottom-right-radius:8px}
.cond{top:1000px;font-size:31px;line-height:1.3}
'''

AV = ['#f4a261', '#90be6d', '#7cc6fe', '#e5989b', '#cdb4db']


def frow(name, col, g):
    return (f'<div class="fr" data-g="{g}" data-fx="left"><i class="av" style="background:{col}"></i>{name}'
            f'<span class="ok">✓ invité</span></div>')


TREE = ''
_OLD = ('<svg width="572" height="340"><g stroke="#2a2a6b" stroke-width="7" stroke-linecap="round" fill="none">'
        '<path d="M286 200 L100 255"/><path d="M286 200 L286 255"/><path d="M286 200 L472 255"/></g></svg>')

BODY = '<div class="ment">Lien de parrainage : je touche une prime<br>Offre soumise à conditions</div>' + search('parrainage hello bank') + '''
  <div class="scene" data-s="0">
   <div class="zm" data-zg="0.1" data-zs="1.12" style="transform-origin:620px 1080px">''' + phone('''<div class="hi">Mon espace 👋</div>
     <div class="tiles"><div class="tl"><span>💳</span>Ma carte</div><div class="tl"><span>📊</span>Mes comptes</div>
     <div class="tl"><span>🐷</span>Épargne</div><div class="tl par"><span>🤝</span>Parrainer</div></div>
     <div class="gl" style="width:70%;margin-top:40px"></div><div class="gl" style="width:45%"></div>''') + '''</div>
   ''' + hand(625, 1085, '0.1') + '''
   <div class="stk" style="left:440px;top:462px;transform:rotate(4deg);font-size:44px">UNE FOIS CLIENT</div></div>
  <div class="scene" data-s="1" data-in="right">''' + step(1, 4, 'JE TE PARRAINE') + '''
   <div class="zm" data-zg="1.2" data-zs="1.06" style="transform-origin:470px 1100px">''' + phone('''<div class="hd"><span class="bk">‹</span>Messages</div>
     <div class="mail" data-g="1.0" data-fx="up"><small>en privé · de @htm.invest</small><b>Invitation de parrainage</b><p>Ouvre ton compte avec ce lien</p></div>
     <div class="ck" data-g="1.1" data-fx="left"><i>✓</i>Compte ouvert</div>
     <div class="ck" data-g="1.2" data-fx="left"><i>✓</i>Conditions remplies</div>''') + '''</div>
   <div class="chip" style="left:470px;top:1240px;transform:rotate(-3deg)" data-g="1.2" data-fx="pop">tu es client ✓</div></div>
  <div class="scene" data-s="2" data-in="right">''' + step(2, 4, 'TU INVITES TES AMIS') + '''
   <div class="zm" data-zg="2.2" data-zs="1.05" style="transform-origin:470px 1000px">''' + phone('''<div class="hd"><span class="bk">‹</span>Espace parrainage</div>''' +
     frow('Léa', AV[0], '2.0') + frow('Yanis', AV[1], '2.1') + frow('Inès', AV[2], '2.1') +
     '''<div class="btn" data-g="2.0" data-fx="fade">Inviter un ami</div>''') + '''</div>
   ''' + hand(470, 1150, '2.0', frm=(300, 380)) + '''
   <div class="chip" style="left:130px;top:1290px" data-g="2.2" data-fx="pop">1 prime par ami · si conditions remplies</div></div>
  <div class="scene" data-s="3" data-in="up">''' + step(3, 4, 'LE PLAFOND') + '''
   <div class="zm" data-zg="3.1" data-zs="1.16" style="transform-origin:470px 860px">''' + phone('''<div class="hd"><span class="bk">‹</span>Mes parrainages</div>
     <div class="lb">Cette année</div>
     <div class="slots">''' + ''.join(f'<i><b data-g="3.{k}" data-fx="pop" style="background:{AV[k]}"></b></i>' for k in range(5)) + '''</div>
     <div class="lim" data-g="3.2" data-fx="pop">Plafond fixé par la banque<small>limite de parrainages par année glissante</small></div>''') + '''</div>
   <div class="stk" style="left:90px;top:1112px;transform:rotate(-4deg)" data-g="3.0" data-fx="stamp">PRIME PAR AMI</div>
   <div class="chip" style="left:90px;top:1218px;font-size:31px" data-g="3.3" data-fx="pop">seulement si <b>chacun</b> remplit les conditions</div>
   <div class="redst" style="left:430px;top:1292px;transform:rotate(-5deg)" data-g="3.6" data-fx="stamp">PAS GARANTI</div></div>
  <div class="scene" data-s="4" data-in="right">''' + step(4, 4, 'UN SEUL NIVEAU') + '''
   ''' + phone('''<div class="hd"><span class="bk">‹</span>Mes filleuls</div>
     <div class="tree">''' + TREE + '''<div class="me" data-g="4.0" data-fx="pop">TOI</div>''' +
     ''.join(f'<div class="f" style="left:{x}px" data-g="4.{1 if k < 2 else 2}" data-fx="up"><b style="background:{AV[k]}"></b>ami {k + 1}</div>' for k, x in enumerate([25, 211, 397])) + '''</div>
     <div class="lvl" data-g="4.1" data-fx="pop">1 seul niveau : toi → tes amis</div>''') + '''
   <div class="chip" style="left:110px;top:1300px" data-g="4.2" data-fx="pop">moi : rien sur les amis de mes filleuls</div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="chat" data-g="5.0" data-fx="up"><div class="h"><i></i>Ton ami</div>
    <div class="bb you" data-g="5.0" data-fx="left">Tu peux me parrainer ?</div>
    <div class="bb me" data-g="5.2" data-fx="right">Oui, écris-moi en privé 🤝</div></div>
   <div class="cond" data-g="5.1" data-fx="fade">Offre soumise aux conditions en vigueur. Conditions consultées le 06/12/2026 sur hellobank.fr : prime du parrain par parrainage validé, dans la limite fixée par la banque ; opération jusqu'au 08/12/2026 à 15 h.<br><b>Lien de parrainage : je touche une prime.</b></div></div>
  <div class="scene" data-s="6" data-in="pop">
   ''' + phone('''<div class="hd"><span class="bk">‹</span>Nouvelle invitation</div>
     <div class="lb">Prénom de ton 1<sup>er</sup> invité</div>
     <div class="inp"><span data-g="6.1" data-fx="type">… ?</span><span class="c2" id="cur2"></span></div>
     <div class="btn" style="background:#cbd5e1;color:#64748b">Inviter</div>''') + '''
   <div class="stk" style="left:100px;top:1175px;font-size:50px;transform:rotate(-3deg)" data-g="6.2" data-fx="pop">DIS-LE EN COMMENTAIRE 👇</div>
   <div class="chip" style="left:470px;top:1060px;transform:rotate(5deg);font-size:40px" data-g="6.0" data-fx="pop">ton 1<sup>er</sup> invité ?</div></div>
'''

JS = JS.replace('PUSH=0.006','PUSH=0.002') + '''
const _ex=extra;extra=function(t){_ex(t);HANDS.forEach(h=>{const d=t-GT(h.i,h.j);if(d>0.7)h.el.style.opacity=Math.max(0,1-(d-0.7)/0.3);});const c=document.getElementById('cur2');if(c)c.style.opacity=(Math.floor(t*2.2)%2)?0:1;};
'''
