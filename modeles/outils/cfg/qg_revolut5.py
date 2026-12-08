import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
import json as _json, pathlib as _pl
# Vidéo QG du 08/12/2026 : Revolut, format F17 « Problème / solution » (question : « je suis déjà client, je peux être parrainé ? »).
# Style D2 « Duo dessiné » (personnages blancs au trait), variante « papier lavande à pois » : le connaisseur (M) en bonnet violet
# avec nœud papillon rouge, la curieuse (P) avec lunettes et écharpe jaune (sans chignon, sans casquette verte du 06/12).
# Source : https://help.revolut.com/fr-FR/help/referrals/more-help-with-referrals/referrals-new/what-are-the-conditions-of-the-referral-campaign/
# (consultée le 08/12/2026) : « Ce doit être la première fois que cette personne s'inscrit pour un compte Revolut » ; les inscriptions
# Kids & Teens ne donnent pas droit à la campagne ; conditions exactes de la campagne dans l'appli (Inviter des amis).
# Aucun conseil de contournement : renvoi vers les conditions et le service client. AUCUN montant (ni écrit ni dit), pas de « illimité ».
# Voix : M = Cosmo (xai, speed 1.1) ; P = Manon (cartesia sonic-3.5, speed 1.15).
NAME = 'qg_revolut5'
TITLE = 'QG Revolut F17 deja client'
LINES = [
 ("Parrainage Revolut : je suis déjà client, je peux être parrainé ?",
  [("<em>Parrainage Revolut</em>", None), ("je suis déjà <i>client</i>,", None), ("je peux être <i>parrainé&nbsp;?</i>", None)]),
 ("Selon les conditions officielles, l'invité doit s'inscrire pour la première fois chez Revolut.",
  [("Selon les <em>conditions</em>", None), ("officielles,", None), ("l'invité s'inscrit", None), ("pour la <em>1re fois</em>.", None)]),
 ("Donc avec un compte existant, c'est non ?",
  [("Donc avec", None), ("un compte <i>existant</i>,", None), ("c'est <i>non&nbsp;?</i>", None)]),
 ("Ce n'est pas prévu. Pour ton cas, lis les conditions dans l'appli ou écris au service client.",
  [("Ce n'est <em>pas prévu</em>.", None), ("Pour ton cas,", None), ("lis les <em>conditions</em>", None), ("dans l'appli", None), ("ou écris au", None), ("<em>service client</em>.", None)]),
 ("Pas encore client ? Si tu veux que je te parraine, écris-moi en privé.",
  [("Pas encore client ?", None), ("Si tu veux", None), ("que je te parraine,", None), ("écris-moi en <em>privé</em>.", None)]),
 ("Et toi, tu as déjà eu un compte Revolut ? Dis-le en commentaire.",
  [("Et toi,", None), ("tu as déjà eu", None), ("un compte <i>Revolut&nbsp;?</i>", None), ("Dis-le en <em>commentaire</em>.", None)]),
]
SPLITS = [(0.3, 3.708), (4.208, 8.474), (8.974, 11.197), (11.697, 16.013), (16.513, 19.858), (20.358, 24.152)]
GAP = 0.16
MINLEN = 0.9
TAIL = 2.0
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P', 'lbl': False},
 {'who': 'M', 'M': 'point', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'hip', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'talk', 'shot': 'wide', 'lbl': False},
]
JS = ('const CAM=0.3;const DUO=' + _json.dumps({'lines': DUO_LINES, 'bun': False, 'hat': 'beanie', 'cap': '#7a5ae0', 'bow': '#e8505b',
      'glasses': True, 'scarf': '#f2b134'}) + ';\n' + (_pl.Path(__file__).resolve().parent.parent / 'qg_duo2d.js').read_text())

CSS = '''
html,body,#stage{background:#efe9fb}
#bgtex{background:radial-gradient(circle,rgba(122,90,224,.22) 3px,transparent 3.5px) 0 0/52px 52px,#efe9fb}
#vig{background:radial-gradient(120% 90% at 50% 45%,rgba(0,0,0,0) 60%,rgba(60,30,120,.14) 100%)}
#sub{-webkit-text-stroke:14px #efe9fb;top:1372px;font-size:78px}
#sub i{text-transform:none}
.ment{position:absolute;left:150px;top:206px;width:760px;padding:9px 16px 11px;border-radius:16px;background:#111;border:3px solid #111;text-align:center;z-index:9;line-height:1.25;box-shadow:5px 6px 0 rgba(0,0,0,.25)}
.ment b{display:block;font:800 26px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 23px 'Inter',sans-serif;color:#d9ccff;white-space:nowrap}
.hook{top:330px;left:70px;width:840px;font-size:86px}
.hook mark{display:inline-block;margin:6px 0;background:#ffe08a}
.hook small{display:block;font:700 54px 'Comic Relief','Comic Sans MS',cursive;color:#1d6fb8;text-transform:none;margin-top:14px;transform:rotate(-2deg)}
.sand{position:absolute;left:465px;top:690px;width:150px;height:150px;font-size:96px;line-height:150px;text-align:center;border-radius:50%;background:#fff;border:6px solid #111;box-shadow:7px 8px 0 #111}
.pz{position:absolute;padding:10px 22px;border:5px solid #111;border-radius:18px;background:#fff;font:900 40px 'Inter',sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.pz b{display:inline-block;width:52px;height:52px;margin-right:12px;border-radius:50%;background:#7a5ae0;color:#fff;text-align:center;line-height:52px;font-size:34px}
.small{position:absolute;font:700 40px 'Comic Relief','Comic Sans MS',cursive;color:#1d6fb8;white-space:nowrap}
.tl{position:absolute;left:70px;top:320px;width:840px;padding:18px 24px 16px;border:6px solid #111;border-radius:28px;background:#fff;box-shadow:9px 11px 0 #111}
.tl .h{font:900 30px 'Inter',sans-serif;letter-spacing:2px;margin-bottom:6px}
.tl .r{display:flex;align-items:center;margin:8px 0;font:800 32px/1.2 'Inter',sans-serif;white-space:nowrap}
.tl .r .n{flex:0 0 46px;height:46px;border-radius:50%;background:#111;color:#fff;text-align:center;line-height:46px;font-size:28px;margin-right:14px}
.tl .r .w{flex:1}
.tl .r .d{padding:4px 14px;border-radius:12px;background:#ffe08a;border:3px solid #111;font:900 30px 'Inter',sans-serif}
.tl .r.on .n{background:#7a5ae0}
.tl .src{margin-top:8px;font:600 21px 'Inter',sans-serif;color:#666}
.stamp{position:absolute;padding:8px 20px;border:5px solid #1d6fb8;border-radius:14px;color:#1d6fb8;background:rgba(255,255,255,.92);font:900 31px 'Inter',sans-serif;white-space:nowrap;transform:rotate(-3deg)}
.cmt{position:absolute;left:90px;top:340px;width:800px;padding:20px 26px;border:6px solid #111;border-radius:30px;background:#ffe08a;box-shadow:9px 11px 0 #111;font:900 46px/1.2 'Inter',sans-serif;color:#111;text-align:center}
.chat{position:absolute;left:110px;top:330px;width:780px;padding:18px 22px 16px;border:6px solid #111;border-radius:34px;background:#fff;box-shadow:9px 11px 0 #111}
.chat .hd{font:800 24px 'Inter',sans-serif;color:#777;letter-spacing:2px;text-align:center;padding-bottom:8px;border-bottom:2px solid #eee}
.chat .m{margin:12px 0 0 auto;width:max-content;padding:10px 24px;border-radius:28px 28px 8px 28px;background:#7a5ae0;color:#fff;font:900 40px 'Inter',sans-serif}
.chat .y{margin:12px auto 0 0;width:max-content;padding:10px 24px;border-radius:28px 28px 28px 8px;background:#f1ece8;color:#111;font:800 38px 'Inter',sans-serif}
'''


COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage Revolut : conditions consultées le 08/12/2026 sur help.revolut.com ; '
        'récompense du parrain selon la campagne en cours, si l\'ami remplit toutes les conditions avant la date limite. '
        '<b>Lien de parrainage : je touche une prime.</b>')

BODY = duo2d_body("LE CONNAISSEUR", "LA CURIEUSE") + '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0"><div class="hook" style="font-size:64px;top:285px">Parrainage<br><mark>Revolut</mark></div>
   <div class="cmt" style="top:560px;font-size:56px" data-g="0.1" data-fx="pop">DÉJÀ CLIENT ?<br><small style="font-size:38px">et si j'étais parrainé ?</small></div></div>
  <div class="scene" data-s="1" data-in="pop">
   <div class="tl" style="top:320px"><div class="h">CONDITION OFFICIELLE</div>
    <div class="r on"><div class="n">1</div><div class="w">1re inscription chez Revolut</div></div>
    <div class="r"><div class="n">2</div><div class="w">lien d'invitation de la campagne</div></div>
    <div class="r"><div class="n">3</div><div class="w">pas de compte Kids &amp; Teens</div></div>
    <div class="src">prime si conditions remplies · conditions Revolut lues le 08/12/2026</div></div>
   <div class="tag" style="left:70px;top:600px;font-size:44px" data-g="1.2" data-fx="stamp">INVITÉ = NOUVEAU CLIENT</div></div>
  <div class="scene" data-s="2" data-in="pop"><div class="tag" style="left:150px;top:330px;font-size:60px" data-g="2.0" data-fx="stamp">COMPTE EXISTANT ?</div>
   <div class="sand" data-g="2.2" data-fx="pop">🤔</div></div>
  <div class="scene" data-s="3" data-in="pop">
   <div class="tl" style="top:310px"><div class="h">TON CAS PRÉCIS ?</div>
    <div class="r on"><div class="n">1</div><div class="w">lis les conditions dans l'appli</div></div>
    <div class="r on"><div class="n">2</div><div class="w">écris au service client</div></div>
    <div class="src">on ne contourne pas les règles de la banque</div></div>
   <div class="stamp" style="left:140px;top:640px" data-g="3.3" data-fx="stamp">PAS PRÉVU POUR UN COMPTE EXISTANT</div></div>
  <div class="scene" data-s="4" data-in="pop">
   <div class="chat" data-g="4.0" data-fx="up"><div class="hd">message privé</div>
    <div class="m">Tu peux me parrainer ?</div>
    <div class="y" data-g="4.2" data-fx="pop">Oui, écris-moi 🤝</div></div></div>
  <div class="scene" data-s="5" data-in="pop" style="z-index:7">
   <div class="cmt" data-g="5.0" data-fx="up">💬 Déjà eu un compte Revolut ?<br><u>Dis-le en commentaire</u></div>
   <div class="small" style="left:70px;top:585px;width:840px;white-space:normal;font:600 26px/1.28 Inter;color:#333" data-g="5.1" data-fx="fade">''' + COND + '''</div></div>
'''
