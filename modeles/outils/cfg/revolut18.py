import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from parraine import *
# Revolut, 04/12/2026 (seule vidéo parrainage du jour, non programmée) - style v3, univers nouveau « intérieur de jour »
# (mur chaud brun, fenêtre de jour, bureau en bois, plante, lampe), accent terracotta. Pas de mascotte, pas d'habillage caméra.
# Format F6 « le chemin de ta prime » (03/12 = F18 -> pas de F18 aujourd'hui ; dernière Revolut 27/11 = F2).
# Chemin pointillé à 4 jalons : 1 ouverture avec le lien -> 2 étapes de l'invitation dans les délais -> ! ce qui annule
# (compte fermé dans les 14 jours = seul ralenti ; carte renvoyée, achat remboursé) -> loupe sur l'invitation -> appel discret.
# Sous-titres activés (pastilles blanches contour noir), bandeau de mentions pendant toute la vidéo.
# AUCUN montant (ni écrit ni dit). Source : revolut.com/fr-FR/legal/referrals-terms (consultée le 04/12/2026) : récompense indiquée
# dans l'invitation à la promotion ; l'invité ouvre un compte Revolut Personnel à l'aide du lien de parrainage et suit les étapes de
# l'invitation dans les délais indiqués ; la récompense n'est pas versée ou peut être révoquée si l'invité ferme son compte dans les
# 14 jours suivant l'ouverture, résilie ou renvoie sa carte avant livraison, ou annule / se fait rembourser un achat éligible.
# Voix : Speko voix par défaut (gradium), speed 1.08, une synthèse par réplique ; réplique 1 refaite (« Parrainage » compris
# « Barenage ») avec « Le parrainage Revolut » ; silences internes plafonnés à 0,14 s, atempo 1.17, -19 LUFS, 0,2 s au début, 0,33 s entre.
NAME = 'revolut18'
TITLE = 'Revolut le vrai chemin interieur de jour'
ROOT = ':root{--bg:#120b08;--ac:#ff8a5c}'
LINES = [
 ("Le parrainage Revolut : le vrai chemin, étape par étape.", [("Le parrainage Revolut :", None), ("le vrai chemin,", None), ("étape par étape.", None)]),
 ("Étape un : tu ouvres ton compte Revolut Personnel avec le lien de parrainage.", [("Étape 1 :", None), ("tu ouvres ton compte", None), ("Revolut Personnel", None), ("avec le lien de parrainage.", None)]),
 ("Étape deux : tu suis les étapes de l'invitation, dans les délais indiqués.", [("Étape 2 :", None), ("tu suis les étapes", None), ("de l'invitation,", None), ("dans les délais indiqués.", None)]),
 ("Attention : si tu fermes ton compte dans les quatorze jours, ça ne compte plus.", [("Attention :", None), ("si tu fermes ton compte", None), ("dans les 14 jours,", None), ("ça ne compte plus.", None)]),
 ("Pareil si tu renvoies ta carte, ou si tu te fais rembourser ton achat.", [("Pareil si tu renvoies", None), ("ta carte,", None), ("ou si tu te fais rembourser", None), ("ton achat.", None)]),
 ("Mon conseil : lis bien l'invitation avant de commencer.", [("Mon conseil :", None), ("lis bien l'invitation", None), ("avant de commencer.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.", [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi en privé.", None)]),
]
SPLITS = [(0.2, 2.882), (3.212, 6.645), (6.975, 9.996), (10.326, 13.468), (13.798, 16.513), (16.843, 19.181), (19.511, 21.516)]
MINLEN = 1.6
GAP = 0.33 - 0.05
TAIL = 1.3

CSS = PCSS + '''
#hud{display:none}
#bgtex{background:linear-gradient(180deg,#3a2418 0%,#24160f 55%,#160d09 100%)}
#sub{display:block;position:absolute;left:90px;width:840px;top:1240px;text-align:center;font:900 60px Inter;color:#fff;line-height:1.15;z-index:7;
 -webkit-text-stroke:10px #111;paint-order:stroke fill;transform-origin:50% 50%}
.wall i{position:absolute}
.win{position:absolute;left:660px;top:700px;width:270px;height:300px;border:14px solid #5b3a26;border-radius:10px;background:linear-gradient(#9fd3f2,#d8eef7 70%,#f6e7c8);box-shadow:0 0 90px 20px rgba(255,220,160,.18)}
.win:before{content:'';position:absolute;left:114px;top:0;width:14px;height:100%;background:#5b3a26}
.win:after{content:'';position:absolute;left:0;top:130px;width:100%;height:14px;background:#5b3a26}
.sun{position:absolute;left:30px;top:30px;width:70px;height:70px;border-radius:50%;background:#ffe39a;box-shadow:0 0 40px #ffe39a}
.desk{position:absolute;left:-40px;top:1170px;width:1160px;height:760px;background:linear-gradient(#8a5a36,#5e3b22 30%,#3d2615);border-top:10px solid #b07a4c}
.plant{position:absolute;left:820px;top:930px;width:160px;height:250px}
.plant .pot{position:absolute;left:30px;top:150px;width:100px;height:90px;background:#c9623d;border-radius:8px 8px 30px 30px}
.plant .lf{position:absolute;width:46px;height:120px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#4f8a4a;transform-origin:50% 100%}
.lamp{position:absolute;left:70px;top:860px;width:200px;height:320px}
.lamp .sh{position:absolute;left:30px;top:0;width:140px;height:90px;background:#ff8a5c;clip-path:polygon(20% 0,80% 0,100% 100%,0 100%)}
.lamp .st{position:absolute;left:96px;top:90px;width:10px;height:200px;background:#2b1b12}
.lamp .ba{position:absolute;left:50px;top:286px;width:100px;height:20px;border-radius:10px;background:#2b1b12}
.lamp .cone{position:absolute;left:-40px;top:90px;width:280px;height:230px;background:radial-gradient(ellipse at 50% 0,rgba(255,200,140,.28),transparent 70%)}
.tc{color:#ffb08a;text-shadow:0 0 18px rgba(255,138,92,.5)}
.road{position:absolute;left:0;top:0}
.ms{position:absolute;width:96px;height:96px;border-radius:50%;background:#2a1a12;border:6px solid #ff8a5c;color:#ffd9c6;font:900 46px Inter;text-align:center;line-height:84px;box-shadow:0 10px 30px rgba(0,0,0,.5)}
.ms.on{background:#ff8a5c;color:#1a0f0a}
.ms.warn{border-color:#ff5a5a;color:#ff7b7b}
.flag{position:absolute;width:12px;height:150px;background:#f3efe6;border-radius:4px}
.flag:after{content:'';position:absolute;left:12px;top:0;width:90px;height:60px;background:repeating-conic-gradient(#111 0 25%,#f3efe6 0 50%) 0 0/30px 30px}
.phone{position:absolute;width:300px;height:520px;border-radius:50px;background:#151515;border:8px solid #3a3a3a;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.phone .sc{position:absolute;left:18px;top:24px;right:18px;bottom:24px;border-radius:34px;background:linear-gradient(#fff6ef,#ffe6d8);padding:40px 22px;text-align:center}
.phone .av{width:110px;height:110px;border-radius:50%;margin:20px auto 18px;background:#ff8a5c}
.phone .ln{font:800 30px Inter;color:#2a1a12;line-height:1.25}
.phone .bt{margin-top:40px;padding:18px 0;border-radius:40px;background:#2a1a12;color:#fff;font:800 28px Inter}
.chip{position:absolute;padding:16px 26px;border-radius:40px;background:#fff;color:#1a0f0a;font:800 32px Inter;white-space:nowrap;box-shadow:0 14px 40px rgba(0,0,0,.45)}
.chip b{color:#d8582c}
.paper{position:absolute;width:560px;padding:34px 40px;border-radius:18px;background:#f8f1e6;color:#2a1a12;box-shadow:0 26px 70px rgba(0,0,0,.55);transform:rotate(-2deg)}
.paper .t{font:900 36px Inter;letter-spacing:1px;color:#d8582c;white-space:nowrap}
.paper .r{font:700 32px Inter;margin-top:18px;white-space:nowrap}
.paper .r i{font-style:normal;display:inline-block;width:42px;height:42px;border-radius:50%;background:#ff8a5c;color:#fff;text-align:center;line-height:42px;font:900 26px Inter;margin-right:14px}
.cal{position:absolute;width:340px;height:360px;border-radius:24px;background:#f8f1e6;box-shadow:0 26px 70px rgba(0,0,0,.55);overflow:hidden;text-align:center}
.cal .top{height:90px;background:#ff5a5a;color:#fff;font:900 30px Inter;line-height:90px;letter-spacing:3px}
.cal .n{font:900 150px 'DejaVu Serif',serif;color:#2a1a12;line-height:190px}
.cal .u{font:800 34px Inter;color:#7a5a46;margin-top:-20px}
.lv2{position:absolute;left:0;width:1080px;text-align:center;font:900 44px Inter;color:#f3efe6;white-space:nowrap}
.lv2 span{color:#ffb08a}
.xcard{position:absolute;width:360px;height:250px;border-radius:26px;background:#2a1a12;border:4px solid rgba(255,255,255,.25);text-align:center;color:#f3efe6;font:800 34px Inter;padding-top:150px;box-sizing:border-box;white-space:nowrap}
.bcard{position:absolute;left:105px;top:30px;width:150px;height:96px;border-radius:12px;background:linear-gradient(135deg,#ff8a5c,#c9623d)}
.rcpt{position:absolute;left:130px;top:20px;width:100px;height:120px;background:#f8f1e6;clip-path:polygon(0 0,100% 0,100% 90%,85% 100%,70% 90%,55% 100%,40% 90%,25% 100%,10% 90%,0 100%)}
.rcpt:before{content:'';position:absolute;left:16px;top:22px;width:68px;height:8px;background:#c9b8a6;box-shadow:0 20px 0 #c9b8a6,0 40px 0 #c9b8a6}
.loupe{position:absolute;width:260px;height:260px;border-radius:50%;border:22px solid #ff8a5c;background:rgba(255,240,225,.12);box-shadow:0 0 40px rgba(255,138,92,.45)}
.loupe:after{content:'';position:absolute;left:210px;top:220px;width:40px;height:160px;background:#5b3a26;border-radius:14px;transform:rotate(-45deg);transform-origin:50% 0}
'''

ROOM = ('<div class="win"><div class="sun"></div></div>'
        '<div class="lamp"><div class="cone"></div><div class="sh"></div><div class="st"></div><div class="ba"></div></div>'
        '<div class="plant"><div class="lf" style="left:56px;top:20px"></div><div class="lf" style="left:20px;top:50px;transform:rotate(-28deg)"></div>'
        '<div class="lf" style="left:92px;top:50px;transform:rotate(28deg)"></div><div class="pot"></div></div>'
        '<div class="desk"></div>')


def road(top, on=0, g=None, warn=False):
    a = f' data-g="{g}" data-fx="fade"' if g else ''
    labels = ['1', '2', '!', '✓']
    xs = [110, 330, 550, 770]
    ms = ''
    for k, (x, lab) in enumerate(zip(xs, labels)):
        cls = 'ms' + (' on' if k < on else '') + (' warn' if lab == '!' and warn else '')
        ms += f'<div class="{cls}" style="left:{x}px;top:{top}px">{lab}</div>'
    line = f'<svg class="road" width="1080" height="1920" style="top:0"><path d="M158 {top+48} L878 {top+48}" stroke="#ff8a5c" stroke-width="8" stroke-dasharray="4 22" stroke-linecap="round" fill="none" opacity=".8"/></svg>'
    return f'<div class="abs" style="left:0;top:0;width:1080px;height:1920px"{a}>{line}{ms}</div>'


BODY = BANNER + '''
  <div class="scene" data-s="0">''' + ROOM + hdx(260, [('h1', 'PARRAINAGE REVOLUT', None, 'font-size:64px'), ('it tc', 'le vrai chemin', None, 'font-size:76px')]) \
    + road(560, 0) + '''
   <div class="flag" style="left:800px;top:420px"></div>
   <div class="chip" style="left:260px;top:760px" data-g="0.1" data-fx="pop">étape par <b>étape</b></div></div>
  <div class="scene" data-s="1" data-in="right">''' + ROOM + road(250, 1) + '''
   <div class="h1" style="position:absolute;left:90px;top:400px;font-size:54px" data-g="1.0" data-fx="tw">TU OUVRES TON COMPTE</div>
   <div class="phone" style="left:390px;top:470px" data-g="1.1" data-fx="up"><div class="sc"><div class="av"></div><div class="ln">Compte<br>Personnel</div><div class="bt">Ouvrir</div></div></div>
   <div class="chip" style="left:150px;top:1030px" data-g="1.3" data-fx="left">🔗 avec le <b>lien de parrainage</b></div></div>
  <div class="scene" data-s="2" data-in="up">''' + ROOM + road(250, 2) + '''
   <div class="h1" style="position:absolute;left:90px;top:400px;font-size:54px" data-g="2.0" data-fx="tw">SUIS L'INVITATION</div>
   <div class="paper" style="left:250px;top:540px" data-g="2.1" data-fx="pop"><div class="t">L'INVITATION</div>
    <div class="r" data-g="2.1" data-fx="left"><i>✓</i>Les étapes à suivre</div>
    <div class="r" data-g="2.2" data-fx="left"><i>✓</i>Les délais indiqués</div>
    <div class="r" data-g="2.3" data-fx="left"><i>✓</i>La récompense prévue</div></div>
   <div class="lv2" style="top:1000px;font-size:40px" data-g="2.3" data-fx="up">dans <span>les délais indiqués</span></div></div>
  <div class="scene" data-s="3" data-in="pop">''' + ROOM + road(250, 2, None, True) + '''
   <div class="h1" style="position:absolute;left:90px;top:400px;font-size:58px;color:#ff7b7b" data-g="3.0" data-fx="tw">ATTENTION</div>
   <div class="cal" style="left:370px;top:520px" data-g="3.1" data-fx="pop"><div class="top">COMPTE FERMÉ</div><div class="n">14</div><div class="u">jours</div></div>
   <div class="x" style="left:700px;top:380px;font-size:150px" data-g="3.2" data-fx="stamp" data-slow="3.2">✕</div>
   <div class="lv2" style="top:1000px" data-g="3.3" data-fx="up">ça <span>ne compte plus</span></div></div>
  <div class="scene" data-s="4" data-in="left">''' + ROOM + road(250, 2, None, True) + '''
   <div class="h1" style="position:absolute;left:90px;top:400px;font-size:58px" data-g="4.0" data-fx="tw">PAREIL SI…</div>
   <div class="xcard" style="left:110px;top:540px" data-g="4.1" data-fx="pop"><div class="bcard"></div>carte renvoyée</div>
   <div class="x" style="left:250px;top:560px" data-g="4.1" data-fx="stamp">✕</div>
   <div class="xcard" style="left:560px;top:540px" data-g="4.2" data-fx="pop"><div class="rcpt"></div>achat remboursé</div>
   <div class="x" style="left:700px;top:560px" data-g="4.3" data-fx="stamp">✕</div>
   <div class="lv2" style="top:880px;font-size:40px" data-g="4.3" data-fx="up">la récompense <span>peut sauter</span></div></div>
  <div class="scene" data-s="5" data-in="up">''' + ROOM + road(250, 3) + '''
   <div class="h1" style="position:absolute;left:90px;top:400px;font-size:58px" data-g="5.0" data-fx="tw">MON CONSEIL</div>
   <div class="paper" style="left:200px;top:560px;transform:rotate(3deg)" data-g="5.1" data-fx="pop"><div class="t">L'INVITATION</div>
    <div class="r">Étapes · délais · récompense</div><div class="r" style="font-size:26px;color:#7a5a46">conditions à lire en entier</div></div>
   <div class="loupe" style="left:620px;top:700px" data-g="5.1" data-fx="right"></div>
   <div class="lv2" style="top:960px" data-g="5.2" data-fx="up">lis-la <span>avant de commencer</span></div></div>
  <div class="scene" data-s="6" data-in="pop">''' + ROOM + hdx(260, [('h1', 'TU VEUX UN PARRAIN ?', '6.0', 'font-size:64px'), ('it tc', 'écris-moi en privé', '6.2', 'font-size:70px')]) \
    + road(560, 4, '6.0') + '''
   <div class="flag" style="left:800px;top:420px" data-g="6.1" data-fx="up"></div>
   <div class="chip" style="left:330px;top:760px" data-g="6.2" data-fx="pop">💬 en <b>privé</b></div></div>
'''
