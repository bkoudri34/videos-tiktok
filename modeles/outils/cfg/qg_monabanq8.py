import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tuto import *
from qg_figs import *
# Vidéo QG du 05/12/2026, vidéo 1 : Monabanq. Format F18 « Parraine à ton tour » (4e F18 Monabanq... 5e en QG).
# Style T « tuto illustré » (personnages blancs au trait), variante papier millimétré vert menthe, nœud papillon rouge / lunettes
# (la 28/11 : papier bleu + écharpe jaune). Règles anti-bannissement : AUCUN montant écrit (sous-titre « par an » sur le total oral),
# bandeau de mentions permanent, un seul niveau (toi -> tes amis), « je ne touche rien sur les amis de mes filleuls ».
# Source : https://www.monabanq.com/fr/parrainage.html (consultée le 05/12/2026, mentions légales renvoi 1, offre valable depuis le
# 16/11/2026, sans date de fin) : parrain jusqu'à 50 € par filleul (50 € Uniq+, 30 € Pratiq+ ou Uniq), versés 60 jours après
# l'ouverture si le compte du filleul est toujours ouvert, dans la limite de 5 parrainages par année glissante.
# Total oral (règle 6) : 50 € x 5 = 250 € par an au maximum (une seule fois, à l'oral).
# Voix : Cosmo (xai tts, speed 1.1), une synthèse par réplique, pauses internes ramenées à 0,18 s, atempo 1.0-1.04.
NAME = 'qg_monabanq8'
TITLE = 'QG Monabanq parraine a ton tour T'
JS = 'const CAM=0.6, PUSH=0.011;' + FIGJS + '''
const QM=[...document.querySelectorAll('.qm')];
const _ex=extra; extra=function(t){_ex(t);QM.forEach((q,i)=>{q.style.translate=`0 ${Math.sin(t*6+i*2)*10}px`;q.style.rotate=`${Math.sin(t*3+i)*8}deg`});
 const cu=document.querySelector('.cur'); if(cu) cu.style.opacity=(Math.floor(t*2.4)%2)?0:1;
 document.querySelectorAll('.env').forEach(e=>{e.style.translate=`0 ${Math.sin(t*4)*6}px`});};
'''
GAP = 0.26
TAIL = 1.1
MINLEN = 1.5
LINES = [
 ("Parrainage Monabanque : à ton tour de parrainer ?",
  [("<em>Parrainage Monabanq</em> :", None), ("à ton tour", None), ("de <i>parrainer</i> ?", None)]),
 ("Je te parraine, tu remplis les conditions, et tu as ton propre lien.",
  [("Je te parraine,", None), ("tu remplis", None), ("les <em>conditions</em>,", None), ("et tu as", None), ("ton <em>propre lien</em>.", None)]),
 ("Une prime par ami. Au maximum, jusqu'à deux cent cinquante euros par an, plafond fixé par la banque, seulement si chacun de tes amis remplit les conditions : ce n'est pas garanti.",
  [("Une prime <i>par ami</i>.", None), ("Au <em>maximum</em>,", None), ("<em>par an</em>,", "jusqu'à deux cent cinquante euros par an,"), ("<em>plafond</em> fixé", None), ("par la banque,", None),
   ("seulement si", None), ("<i>chacun</i> de tes amis", None), ("remplit les conditions :", None), ("ce n'est <em>pas garanti</em>.", None)]),
 ("Et moi, je ne touche rien sur les amis de mes filleuls.",
  [("Et moi,", None), ("je ne touche <i>rien</i>", None), ("sur les amis", None), ("de mes filleuls.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi", None), ("en <em>privé</em>.", None)]),
 ("Tu inviterais qui en premier ? Dis-le en commentaire.",
  [("Tu inviterais qui", None), ("en <em>premier</em> ?", None), ("Dis-le en <i>commentaire</i>.", None)]),
]
SPLITS = [(0.0, 2.423), (2.923, 6.331), (6.831, 15.081), (15.581, 17.898), (18.398, 20.903), (21.403, 23.776)]

BOW = '<path d="M96 140 L120 152 L96 168 Z" style="fill:#e63946"/><path d="M144 140 L120 152 L144 168 Z" style="fill:#e63946"/><circle cx="120" cy="152" r="9" style="fill:#e63946"/>'  # nœud papillon rouge
GLASS = '<circle cx="98" cy="75" r="17" style="fill:none"/><circle cx="142" cy="75" r="17" style="fill:none"/><path d="M115 75 L125 75"/>'

CSS = FIGCSS + '''
#bgtex{background:linear-gradient(rgba(40,150,110,.16) 2px,transparent 2px) 0 0/48px 48px,linear-gradient(90deg,rgba(40,150,110,.16) 2px,transparent 2px) 0 0/48px 48px,#eef7f1 !important}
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
    guy(400, 700, 'none', 'open', 'up', 1.0, extra_svg=BOW + GLASS) + \
    circle(330, 650, 400, 560, '0.1', -3) + '''
   <div class="tag" style="left:150px;top:900px;background:#9be3c0" data-g="0.1" data-fx="stamp">TOI</div>
   <div class="qm" style="left:700px;top:700px" data-g="0.2" data-fx="pop">?</div><div class="qm" style="left:180px;top:1060px" data-g="0.2" data-fx="pop">?</div></div>
  <div class="scene" data-s="1" data-in="right">''' + title('<mark>1</mark> je te parraine', 330, size=84) + \
    guy(70, 470, 'bun', 'smile', 'point', 0.8) + guy(640, 470, 'none', 'open', 'up', 0.8, g='1.1', fx='right', extra_svg=BOW + GLASS) + '''
   <div class="tag" style="left:90px;top:860px">MOI</div><div class="tag" style="left:690px;top:860px;background:#9be3c0" data-g="1.1" data-fx="stamp">TOI</div>
   <div class="env" style="left:380px;top:560px" data-g="1.0" data-fx="left"><div class="w">EN PRIVÉ</div></div>
   <div class="paper" style="left:120px;top:990px;width:760px;padding:14px 34px">
    <div class="ck" data-g="1.1" data-fx="left"><b>✓</b>tu remplis les conditions</div>
    <div class="ck" data-g="1.3" data-fx="left"><b>✓</b>tu as ton propre lien</div></div></div>
  <div class="scene" data-s="2" data-in="right">''' + title('<mark>2</mark> tes amis', 330, size=84) + \
    guy(450, 440, 'none', 'smile', 'up', 0.6, extra_svg=BOW + GLASS) + \
    arrow(160, 620, 300, 150, 'M290 10 Q120 30 30 140 M20 100 L30 142 L70 128', '2.0') + arrow(590, 620, 300, 150, 'M10 10 Q180 30 270 140 M232 128 L272 142 L280 100', '2.0') + \
    HEADS + '''
   <div class="paper" style="left:110px;top:1040px;width:780px;padding:12px 26px;font:800 36px/1.25 Inter;text-align:center" data-g="2.0" data-fx="up">une prime par ami<br><span class="hl" data-g="2.6" data-fx="pop">seulement si chacun remplit les conditions</span></div>
   <div class="stampr" style="left:150px;top:1240px;font-size:34px;transform:rotate(-3deg)" data-g="2.3" data-fx="stamp">plafond fixé par la banque<br>seulement si les conditions sont remplies</div>
   <div class="stampr" style="left:230px;top:1090px;font-size:36px;transform:rotate(2deg);z-index:7;display:none"></div></div>
  <div class="scene" data-s="3" data-in="up">''' + title('Et moi ?', 330, size=96) + \
    guy(90, 520, 'bun', 'flat', 'shrug', 0.95) + '''
   <div class="tag" style="left:120px;top:990px">MOI</div>
   <div class="stampr" style="left:400px;top:560px;transform:rotate(-6deg)" data-g="3.1" data-fx="stamp">RIEN</div>
   <div class="note" style="left:400px;top:720px;font-size:60px;color:#111;line-height:1.2;white-space:normal;width:500px" data-g="3.2" data-fx="pop">sur les amis<br>de mes filleuls</div>
   <div class="paper" style="left:380px;top:930px;width:520px;padding:18px 24px;font:900 40px/1.25 Inter;text-align:center" data-g="3.3" data-fx="up">UN SEUL NIVEAU<br><span class="hl">toi → tes amis</span></div></div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="endw" data-g="4.0" data-fx="up"><div class="k">SI TU VEUX QUE JE TE PARRAINE</div><div class="c" style="font-size:84px">ÉCRIS-MOI</div><div class="d">en privé</div></div>''' + \
    guy(110, 830, 'bun', 'smile', 'up', 0.55) + '''</div>
  <div class="scene" data-s="5" data-in="pop">''' + title('À toi de jouer', 330, size=84) + '''
   <div class="paper cmt" data-g="5.0" data-fx="up"><div class="h">Commentaires</div><div class="q">Tu inviterais qui<br>en <span class="hl">premier</span> ?</div>
    <div class="in" data-g="5.2" data-fx="pop">Dis-le en commentaire<span class="cur"></span></div></div>''' + \
    guy(620, 960, 'none', 'smile', 'hip', 0.62, extra_svg=BOW + GLASS) + '''
   <div class="qm" style="left:520px;top:1010px" data-g="5.1" data-fx="pop">?</div>
   <div class="cond" style="top:1000px;left:110px;width:480px;font-size:27px;line-height:1.25;text-align:left;z-index:5">Offre soumise aux conditions en vigueur.<br>Parrainage Monabanq : une prime par filleul dont le compte est toujours ouvert 60 jours après l'ouverture, dans la limite fixée par la banque. Un seul niveau de parrainage.<br>Lien de parrainage : je touche une prime.</div></div>
'''
