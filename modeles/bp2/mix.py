# usage : python3 modeles/bp2/mix.py DOSSIER  (lit voix.wav, q.json, plan.json ; ecrit mix.wav stereo)
# plan.json "sons" : [["pop","b1",0.72,0.3],["hourra","c2",0.55,0.18,0.9],...] = bruit, repere, decalage (s), volume, [duree max]
# automatiques : bruits des 5 questions, banderole, crayon du titre, jingle du debut et de la fin, fond tres bas
import json,wave,glob,os,sys,numpy as np
W=sys.argv[1];HERE=os.path.dirname(os.path.abspath(__file__));S=48000;Q=json.load(open(W+'/q.json'));pl=json.load(open(W+'/plan.json'));N=int(Q['DUR']*S)
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(10**9),'<i2').astype(float)/32768
v=rd(W+'/voix.wav')[:N];v=np.pad(v,(0,N-len(v)));m=np.zeros(N);fx=np.zeros(N);jg=rd(HERE+'/jingle.wav');jg/=np.abs(jg).max()
def mu(a,b,off,g,fi=.05,fo=.25):
    i=int(a*S);x=jg[int(off*S):int((off+b-a)*S)].copy();k=int(fi*S);x[:k]*=np.linspace(0,1,k);k=int(fo*S);x[-k:]*=np.linspace(1,0,k);x=x[:N-i];m[i:i+len(x)]+=x*g
L=Q['logo']-.2;mu(0,L,2.,.10);mu(L,Q['logo_']+.45,0,.42,.01,.35)
t=Q['titre_']+.42;d=Q['z']-.25
while t<d:e=min(d,t+12);mu(t,e,0,.05,.4,.4);t=e
mu(Q['z']-.2,Q['DUR'],15.-(Q['DUR']-Q['z']+.2),.42,.03,.05)
B={os.path.basename(f)[:-4]:rd(f) for f in glob.glob(HERE+'/sons/*.wav')}
def p(n,t,g=.3,mx=9):
    i=int(max(0,t)*S);y=B[n][:int(mx*S)].copy();k=min(960,len(y));y[-k:]*=np.linspace(1,0,k);y=y[:N-i];fx[i:i+len(y)]+=y*min(g,.55)
for n,k in zip(pl.get('sons_questions',['feuille','pop','boing','whoosh','pop']),('q1','q2','q3','q4','q5')):p(n,Q[k]-.12,.32)
p('whoosh',L-.1,.4);p('tampon',L+.12,.5);p('ailes',L+.3,.25);p('crayon',Q['titre']-.18,.42,1.25)
p('whoosh',Q['z']-.25,.35);p('ailes',Q['z']+.15,.25);p('clochette',Q['DUR']-.75,.25)
for s in pl['sons']:p(s[0],Q[s[1]]+s[2],*s[3:])
h=int(.02*S);e=np.repeat([np.abs(v[i:i+h]).max() for i in range(0,N,h)],h)[:N];e=np.convolve(e,np.ones(4800)/4800,'same');duck=1-.45*np.clip(e*2.2,0,1)
f=(m+fx)*duck;o=v+f;o*=.86/np.abs(o).max()
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);sp=np.concatenate([np.arange(int(Q[k]*S),int(Q[k+'_']*S)) for k in Q if k+'_' in Q])
a,b=r(v[sp]),r(f[sp]);print('voix',round(a,1),'dB ; fond et bruits sous la voix',round(b,1),'dB ; crete',round(20*np.log10(np.abs(o).max()),1),'dB',"" if a-b>10 else "ATTENTION : bruits trop forts, baisse les volumes")
w=wave.open(W+'/mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(S);w.writeframes(np.repeat((o*32767).astype('<i2'),2).tobytes());w.close()
