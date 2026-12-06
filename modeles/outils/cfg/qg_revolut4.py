import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from duo2d import *
import json as _json, pathlib as _pl
# Vidéo QG du 06/12/2026 : Revolut, format F8 « Résultat d'abord » (la liste des conditions est cochée dès la 1re image, puis on
# explique comment y arriver). Style D2 « Duo dessiné » (personnages blancs au trait), variante « papier menthe quadrillé » :
# le connaisseur (M) en casquette verte, la curieuse (P) avec chignon et lunettes.
# Source : https://help.revolut.com/fr-FR/help/referrals/more-help-with-referrals/referrals-new/what-are-the-conditions-of-the-referral-campaign/
# (consultée le 06/12/2026) : le filleul ouvre un compte avec le lien (1re inscription), vérifie son identité, ajoute des fonds
# (carte, Apple Pay, Google Pay, virement bancaire), commande une carte physique, fait des paiements par carte (nombre selon la campagne).
# AUCUN montant (ni écrit ni dit), pas de prime filleul, pas de « illimité ». Voix : M = Etienne (cartesia, speed 1.2) ; P = Manon (smallest).
NAME = 'qg_revolut4'
TITLE = 'QG Revolut F8 liste cochee'
LINES = [
 ("Parrainage Revolut : la liste est déjà cochée ?",
  [("<em>Parrainage Revolut</em>", None), ("la liste est", None), ("déjà <i>cochée&nbsp;?</i>", None)]),
 ("Oui. Ton ami doit cocher cinq cases.",
  [("Oui.", None), ("Ton ami doit cocher", None), ("<em>5 cases</em>.", None)]),
 ("Il ouvre son compte avec le lien, vérifie son identité, ajoute des fonds et commande une carte physique.",
  [("Il ouvre son compte", None), ("vérifie son <em>identité</em>,", None), ("ajoute des <em>fonds</em>", None), ("et commande une <em>carte</em>.", None)]),
 ("Et la cinquième case ?",
  [("Et la <em>5e</em> case&nbsp;?", None)]),
 ("Des paiements par carte, dont le nombre dépend de la campagne en cours.",
  [("Des <em>paiements</em> par carte,", None), ("dont le nombre dépend", None), ("de la <em>campagne</em> en cours.", None)]),
 ("Si tu veux que je te parraine, écris-moi en privé.",
  [("Si tu veux", None), ("que je te parraine,", None), ("écris-moi en <em>privé</em>.", None)]),
 ("Et toi, il t'en manque combien, de cases ? Dis-le en commentaire.",
  [("Et toi,", None), ("il t'en manque combien,", None), ("de <i>cases&nbsp;?</i>", None), ("Dis-le en <em>commentaire</em>.", None)]),
]
SPLITS = [(0.3, 2.571), (3.071, 5.271), (5.771, 11.766), (12.266, 13.297), (13.797, 17.376), (17.876, 20.266), (20.766, 24.645)]
GAP = 0.16
MINLEN = 0.9
TAIL = 2.0
DUO_LINES = [
 {'who': 'P', 'M': 'idle', 'P': 'think', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'M', 'M': 'point', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'shrug', 'shot': 'P'},
 {'who': 'M', 'M': 'hip', 'P': 'idle', 'shot': 'wide', 'lbl': False},
 {'who': 'M', 'M': 'talk', 'P': 'idle', 'shot': 'M', 'lbl': False},
 {'who': 'P', 'M': 'idle', 'P': 'talk', 'shot': 'wide', 'lbl': False},
]
JS = ('const CAM=0.3;const DUO=' + _json.dumps({'lines': DUO_LINES, 'bun': True, 'hat': 'cap', 'cap': '#2fa37a', 'bow': '',
      'glasses': True, 'scarf': ''}) + ';\n' + (_pl.Path(__file__).resolve().parent.parent / 'qg_duo2d.js').read_text())

CSS = '''
html,body,#stage{background:#e4f3ee}
#bgtex{background:radial-gradient(circle,rgba(47,163,122,.25) 3px,transparent 3.5px) 0 0/52px 52px,#e4f3ee}
#vig{background:radial-gradient(120% 90% at 50% 45%,rgba(0,0,0,0) 60%,rgba(10,80,60,.14) 100%)}
#sub{-webkit-text-stroke:14px #e4f3ee;top:1372px;font-size:78px}
#sub i{text-transform:none}
.ment{position:absolute;left:150px;top:206px;width:760px;padding:9px 16px 11px;border-radius:16px;background:#111;border:3px solid #111;text-align:center;z-index:9;line-height:1.25;box-shadow:5px 6px 0 rgba(0,0,0,.25)}
.ment b{display:block;font:800 26px 'Inter',sans-serif;color:#fff;white-space:nowrap}
.ment span{display:block;font:700 23px 'Inter',sans-serif;color:#9be3c4;white-space:nowrap}
.hook{top:330px;left:70px;width:840px;font-size:86px}
.hook mark{display:inline-block;margin:6px 0;background:#c9f0a0}
.hook small{display:block;font:700 54px 'Comic Relief','Comic Sans MS',cursive;color:#1d6fb8;text-transform:none;margin-top:14px;transform:rotate(-2deg)}
.sand{position:absolute;left:465px;top:690px;width:150px;height:150px;font-size:96px;line-height:150px;text-align:center;border-radius:50%;background:#fff;border:6px solid #111;box-shadow:7px 8px 0 #111}
.pz{position:absolute;padding:10px 22px;border:5px solid #111;border-radius:18px;background:#fff;font:900 40px 'Inter',sans-serif;white-space:nowrap;box-shadow:6px 7px 0 #111}
.pz b{display:inline-block;width:52px;height:52px;margin-right:12px;border-radius:50%;background:#2fa37a;color:#fff;text-align:center;line-height:52px;font-size:34px}
.small{position:absolute;font:700 40px 'Comic Relief','Comic Sans MS',cursive;color:#1d6fb8;white-space:nowrap}
.tl{position:absolute;left:70px;top:320px;width:840px;padding:18px 24px 16px;border:6px solid #111;border-radius:28px;background:#fff;box-shadow:9px 11px 0 #111}
.tl .h{font:900 30px 'Inter',sans-serif;letter-spacing:2px;margin-bottom:6px}
.tl .r{display:flex;align-items:center;margin:8px 0;font:800 32px/1.2 'Inter',sans-serif;white-space:nowrap}
.tl .r .n{flex:0 0 46px;height:46px;border-radius:50%;background:#111;color:#fff;text-align:center;line-height:46px;font-size:28px;margin-right:14px}
.tl .r .w{flex:1}
.tl .r .d{padding:4px 14px;border-radius:12px;background:#c9f0a0;border:3px solid #111;font:900 30px 'Inter',sans-serif}
.tl .r.on .n{background:#2fa37a}
.tl .src{margin-top:8px;font:600 21px 'Inter',sans-serif;color:#666}
.stamp{position:absolute;padding:8px 20px;border:5px solid #1d6fb8;border-radius:14px;color:#1d6fb8;background:rgba(255,255,255,.92);font:900 31px 'Inter',sans-serif;white-space:nowrap;transform:rotate(-3deg)}
.cmt{position:absolute;left:90px;top:340px;width:800px;padding:20px 26px;border:6px solid #111;border-radius:30px;background:#c9f0a0;box-shadow:9px 11px 0 #111;font:900 46px/1.2 'Inter',sans-serif;color:#111;text-align:center}
.chat{position:absolute;left:110px;top:330px;width:780px;padding:18px 22px 16px;border:6px solid #111;border-radius:34px;background:#fff;box-shadow:9px 11px 0 #111}
.chat .hd{font:800 24px 'Inter',sans-serif;color:#777;letter-spacing:2px;text-align:center;padding-bottom:8px;border-bottom:2px solid #eee}
.chat .m{margin:12px 0 0 auto;width:max-content;padding:10px 24px;border-radius:28px 28px 8px 28px;background:#2fa37a;color:#fff;font:900 40px 'Inter',sans-serif}
.chat .y{margin:12px auto 0 0;width:max-content;padding:10px 24px;border-radius:28px 28px 28px 8px;background:#f1ece8;color:#111;font:800 38px 'Inter',sans-serif}
'''

CL_ROWS = ['compte ouvert avec le lien', 'identité vérifiée', 'fonds ajoutés', 'carte physique commandée', 'paiements par carte']


def cl(scene, on=(), top=470, g0=0):
    rows = ''
    for k, w in enumerate(CL_ROWS):
        hi = (k + 1) in on
        fx = ''
        rows += f'<div class="r{" on" if hi else ""}"{fx}><div class="n">✓</div><div class="w">{w}</div></div>'
    return (f'<div class="tl" style="top:{top}px"><div class="h">LA LISTE DU FILLEUL REVOLUT</div>{rows}'
            '<div class="src">prime si conditions remplies · conditions Revolut lues le 06/12/2026</div></div>')


COND = ('<b>Offre soumise aux conditions en vigueur.</b> Parrainage Revolut : conditions consultées le 06/12/2026 sur help.revolut.com ; '
        'récompense du parrain selon la campagne en cours, si l\'ami remplit toutes les conditions avant la date limite. '
        '<b>Lien de parrainage : je touche une prime.</b>')

BODY = duo2d_body("LE CONNAISSEUR", "LA CURIEUSE") + '''
  <div class="ment"><b>Lien de parrainage : je touche une prime</b><span>Offre soumise à conditions</span></div>
  <div class="scene" data-s="0"><div class="hook" style="font-size:64px;top:285px">Parrainage<br><mark>Revolut</mark></div>''' + cl(0, (), 425) + '''</div>
  <div class="scene" data-s="1" data-in="pop">''' + cl(1, (), 305) + '''
   <div class="tag" style="left:60px;top:730px;font-size:56px" data-g="1.2" data-fx="stamp">5 CASES</div></div>
  <div class="scene" data-s="2" data-in="pop">''' + cl(2, (1, 2, 3, 4), 305) + '''</div>
  <div class="scene" data-s="3" data-in="pop"><div class="tag" style="left:230px;top:330px;font-size:64px" data-g="3.0" data-fx="stamp">ET LA 5e ?</div></div>
  <div class="scene" data-s="4" data-in="pop">''' + cl(4, (5,), 305) + '''
   <div class="small" style="left:150px;top:735px;transform:rotate(-2deg)" data-g="4.1" data-fx="stamp">nombre de paiements : selon la campagne</div></div>
  <div class="scene" data-s="5" data-in="pop">
   <div class="chat" data-g="5.0" data-fx="up"><div class="hd">message privé</div>
    <div class="m">Tu peux me parrainer ?</div>
    <div class="y" data-g="5.2" data-fx="pop">Oui, écris-moi 🤝</div></div>
</div>
  <div class="scene" data-s="6" data-in="pop" style="z-index:7">
   <div class="cmt" data-g="6.0" data-fx="up">💬 Il t'en manque combien ?<br><u>Dis-le en commentaire</u></div>
   <div class="small" style="left:80px;top:650px;width:800px;white-space:normal;font:600 23px/1.3 Inter;color:#333" data-g="6.1" data-fx="fade">''' + COND + '''</div></div>
'''
