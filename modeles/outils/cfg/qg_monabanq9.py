import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
from qg_figs import *
# Vidéo QG du 07/12/2026, vidéo 1 : Monabanq F18 « Parraine à ton tour », style T variante papier pêche (grille orangée), casquette / cheveux bouclés,
# noeud papillon bleu. Source : monabanq.com/fr/parrainage.html consultée le 07/12/2026 (prime parrain jusqu'à 50 €, 5 parrainages par année glissante,
# offre valable depuis le 16/11/2026, sans date de fin) -> total oral 50 x 5 = 250 € (une seule fois, à l'oral). Voix : Mathieu (inworld).
NAME = 'qg_monabanq9'
TITLE = 'QG Monabanq F18 T peche'
JS = 'const CAM=0.6, PUSH=0.011;' + FIGJS + '''
const QM=[...document.querySelectorAll('.qm')];
const _ex=extra; extra=function(t){_ex(t);QM.forEach((q,i)=>{q.style.translate=`0 ${Math.sin(t*6+i*2)*10}px`;q.style.rotate=`${Math.sin(t*3+i)*8}deg`});
 const cu=document.querySelector('.cur'); if(cu) cu.style.opacity=(Math.floor(t*2.4)%2)?0:1;
 document.querySelectorAll('.env').forEach(e=>{e.style.translate=`0 ${Math.sin(t*4)*6}px`});};
'''
GAP = 0.14
TAIL = 0.6
MINLEN = 1.5
LINES = [
 ("Parrainage Monabanque : et si c'était toi, le parrain ?",
  [("<em>Parrainage Monabanq</em> :", None), ("et si c'était <i>toi</i>,", None), ("le <em>parrain</em> ?", None)]),
 ("Je te parraine en privé, tu remplis les conditions, et tu as ton propre lien.",
  [("Je te parraine", None), ("en <em>privé</em>,", None), ("tu remplis les <em>conditions</em>,", None), ("et tu as", None), ("ton <em>propre lien</em>.", None)]),
 ("Chaque ami qui remplit les conditions, c'est une prime de la banque. Au maximum, jusqu'à deux cent cinquante euros par an, plafond fixé par la banque, seulement si chacun de tes amis remplit les conditions : ce n'est pas garanti.",
  [("Une prime <i>par ami</i>", None), ("qui remplit les conditions.", None), ("Au <em>maximum</em>,", None), ("<em>par an</em>,", "jusqu'à deux cent cinquante euros par an,"), ("<em>plafond</em> fixé", None), ("par la banque,", None),
   ("seulement si", None), ("<i>chacun</i> de tes amis", None), ("remplit les conditions :", None), ("ce n'est <em>pas garanti</em>.", None)]),
 ("Et moi, je ne touche rien sur les amis de mes filleuls.",
  [("Et moi,", None), ("je ne touche <i>rien</i>", None), ("sur les amis", None), ("de mes filleuls.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi", None), ("en <em>privé</em>.", None)]),
 ("Tu inviterais qui en premier ? Dis-le en commentaire.",
  [("Tu inviterais qui", None), ("en <em>premier</em> ?", None), ("Dis-le en <i>commentaire</i>.", None)]),
]
SPLITS = [(0.3, 3.136), (3.636, 7.596), (8.096, 18.523), (19.023, 21.868), (22.368, 25.186), (25.686, 28.483)]

BOW = '<path d="M96 140 L120 152 L96 168 Z" style="fill:#2a6fdb"/><path d="M144 140 L120 152 L144 168 Z" style="fill:#2a6fdb"/><circle cx="120" cy="152" r="9" style="fill:#2a6fdb"/>'  # nœud papillon rouge
GLASS = ''

CSS = FIGCSS + '''
#bgtex{background:linear-gradient(rgba(230,120,50,.17) 2px,transparent 2px) 0 0/48px 48px,linear-gradient(90deg,rgba(230,120,50,.17) 2px,transparent 2px) 0 0/48px 48px,#fff1e4 !important}
#sub{left:80px;width:840px;font-size:66px}
.ment{position:absolute;left:110px;top:196px;width:780px;padding:10px 16px 12px;border:5px solid #111;border-radius:18px;background:#fff;text-align:center;z-index:9;box-shadow:6px 7px 0 #111}
.ment b{display:block;font:900 28px Inter;color:#111;white-space:nowrap}
.ment span{display:block;font:800 28px Inter;color:#e63946;white-space:nowrap}
.ttl{top:330px;left:80px;width:840px}
.qm{position:absolute;font:700 140px/1 'Comic Relief',cursive;color:#e63946}
.ck{display:flex;align-items:center;gap:20px;font:800 44px Inter;white-space:nowrap;height:104px}
.ck b{color:#1b8a3c;font:900 60px Inter;width:56px}
.env{position:absolute;width:250px;height:160px;border:6px solid #111;border-radius:14px;background:#fff;overflow:hidden}
.env:before{content:'';position:absolute;left:-6px;top:-70px;width:250px;height:150px;border:6px solid #111;transform:scaleY(.55) rotate(45deg);transform-origin:50% 100%;background:#ffe14d}
.env .w{position:absolute;left:0;right:0;bottom:12px;text-align:center;font:900 26px Inter;letter-spacing:1px}
.head{position:absolute;width:104px;height:104px}
.stampr{position:absolute;padding:12px 26px;border:8px solid #e63946;border-radius:22px;color:#e63946;font:900 50px/1.15 Inter;text-align:center;background:rgba(250,249,246,.92);white-space:nowrap}
.cmt{position:absolute;left:90px;top:520px;width:820px;padding:30px 34px 34px}
.cmt .h{font:900 38px Inter;border-bottom:4px solid #111;padding-bottom:16px;margin-bottom:22px}
.cmt .q{font:900 54px/1.15 Inter}
.cmt .in{margin-top:28px;height:96px;border:5px solid #111;border-radius:48px;display:flex;align-items:center;padding:0 30px;font:700 34px Inter;color:#888;white-space:nowrap}
.cmt .cur{display:inline-block;width:5px;height:46px;background:#111;margin-left:6px}
.endw{top:330px;left:110px;width:780px}
.endw .c{font-size:112px}
.endw .k{font-size:42px}
.cond{left:110px;width:780px;font-size:25px}
'''


def head(x, y, g, i):
    mouths = ['M34 64 Q52 80 70 64', 'M36 66 Q52 76 68 66']
    return (f'<svg class="head ink" style="left:{x}px;top:{y}px" viewBox="0 0 104 104" data-g="{g}" data-fx="pop">'
            f'<circle cx="52" cy="52" r="44" style="fill:#fff"/><path d="M38 44 l0 6 M66 44 l0 6"/><path d="{mouths[i % 2]}"/></svg>')


HEADS = ''.join(head(110 + (i % 5) * 160, 780 + (i // 5) * 140, f'2.{min(3, 2 + i // 4)}', i) for i in range(10))
HEADS = ''.join(head(110 + (i % 5) * 160, 770 + (i // 5) * 130, '2.0', i) for i in range(10))

BODY = '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0">''' + title('Parrainage<br><mark>Monabanq</mark>', 330, size=100) + '''
   <div class="note" style="left:200px;top:560px;font-size:58px;transform:rotate(-3deg)">à ton tour de parrainer ?</div>''' + \
    guy(400, 700, 'cap', 'open', 'up', 1.0, extra_svg=BOW + GLASS) + \
    circle(330, 650, 400, 560, '0.1', -3) + '''
   <div class="tag" style="left:150px;top:900px;background:#ffd27a" data-g="0.1" data-fx="stamp">TOI</div>
   <div class="qm" style="left:700px;top:700px" data-g="0.2" data-fx="pop">?</div><div class="qm" style="left:180px;top:1060px" data-g="0.2" data-fx="pop">?</div></div>
  <div class="scene" data-s="1" data-in="right">''' + title('<mark>1</mark> je te parraine', 330, size=84) + \
    guy(70, 470, 'curly', 'smile', 'point', 0.8) + guy(640, 470, 'cap', 'open', 'up', 0.8, g='1.1', fx='right', extra_svg=BOW + GLASS) + '''
   <div class="tag" style="left:90px;top:860px">MOI</div><div class="tag" style="left:690px;top:860px;background:#ffd27a" data-g="1.1" data-fx="stamp">TOI</div>
   <div class="env" style="left:380px;top:560px" data-g="1.0" data-fx="left"><div class="w">EN PRIVÉ</div></div>
   <div class="paper" style="left:120px;top:990px;width:760px;padding:14px 34px">
    <div class="ck" data-g="1.1" data-fx="left"><b>✓</b>tu remplis les conditions</div>
    <div class="ck" data-g="1.3" data-fx="left"><b>✓</b>tu as ton propre lien</div></div></div>
  <div class="scene" data-s="2" data-in="right">''' + title('<mark>2</mark> tes amis', 330, size=84) + \
    guy(450, 440, 'cap', 'smile', 'up', 0.6, extra_svg=BOW + GLASS) + \
    arrow(160, 620, 300, 150, 'M290 10 Q120 30 30 140 M20 100 L30 142 L70 128', '2.0') + arrow(590, 620, 300, 150, 'M10 10 Q180 30 270 140 M232 128 L272 142 L280 100', '2.0') + \
    HEADS + '''
   <div class="paper" style="left:110px;top:1040px;width:780px;padding:12px 26px;font:800 36px/1.25 Inter;text-align:center" data-g="2.0" data-fx="up">une prime par ami<br><span class="hl" data-g="2.6" data-fx="pop">seulement si chacun remplit les conditions</span></div>
   <div class="stampr" style="left:150px;top:1240px;font-size:34px;transform:rotate(-3deg)" data-g="2.3" data-fx="stamp">plafond fixé par la banque<br>seulement si les conditions sont remplies</div>
   <div class="stampr" style="left:230px;top:1090px;font-size:36px;transform:rotate(2deg);z-index:7;display:none"></div></div>
  <div class="scene" data-s="3" data-in="up">''' + title('Et moi ?', 330, size=96) + \
    guy(90, 520, 'curly', 'flat', 'shrug', 0.95) + '''
   <div class="tag" style="left:120px;top:990px">MOI</div>
   <div class="stampr" style="left:400px;top:560px;transform:rotate(-6deg)" data-g="3.1" data-fx="stamp">RIEN</div>
   <div class="note" style="left:400px;top:720px;font-size:60px;color:#111;line-height:1.2;white-space:normal;width:500px" data-g="3.2" data-fx="pop">sur les amis<br>de mes filleuls</div>
   <div class="paper" style="left:380px;top:930px;width:520px;padding:18px 24px;font:900 40px/1.25 Inter;text-align:center" data-g="3.3" data-fx="up">UN SEUL NIVEAU<br><span class="hl">toi → tes amis</span></div></div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="endw" data-g="4.0" data-fx="up"><div class="k">SI TU VEUX QUE JE TE PARRAINE</div><div class="c" style="font-size:84px">ÉCRIS-MOI</div><div class="d">en privé</div></div>''' + \
    guy(110, 830, 'curly', 'smile', 'up', 0.55) + '''</div>
  <div class="scene" data-s="5" data-in="pop">''' + title('À toi de jouer', 330, size=84) + '''
   <div class="paper cmt" data-g="5.0" data-fx="up"><div class="h">Commentaires</div><div class="q">Tu inviterais qui<br>en <span class="hl">premier</span> ?</div>
    <div class="in" data-g="5.2" data-fx="pop">Dis-le en commentaire<span class="cur"></span></div></div>''' + \
    guy(620, 960, 'cap', 'smile', 'hip', 0.62, extra_svg=BOW + GLASS) + '''
   <div class="qm" style="left:520px;top:1010px" data-g="5.1" data-fx="pop">?</div>
   <div class="cond" style="top:1000px;left:110px;width:480px;font-size:27px;line-height:1.25;text-align:left;z-index:5">Offre soumise aux conditions en vigueur.<br>Parrainage Monabanq : une prime par filleul dont le compte est toujours ouvert 60 jours après l'ouverture, dans la limite fixée par la banque. Un seul niveau de parrainage.<br>Lien de parrainage : je touche une prime.</div></div>
'''
