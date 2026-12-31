# usage : python3 modeles/bp2/voix.py DOSSIER [page.html]
# DOSSIER/plan.json : {"K":1.15,"segments":[["q1","eve1",debut,fin,silence_avant],...],"sons":[...]}
# sources : DOSSIER/nar.wav (narratrice), eve1.wav (5 questions), eve2.wav (coupures) : mono 48 kHz 16 bits, audio BRUT
# debut et fin = temps lus dans la transcription du fichier brut ; le script les recale seul sur les silences
import json,sys,wave,re,numpy as np
S=48000;W=sys.argv[1];pl=json.load(open(W+'/plan.json'));K=pl.get('K',1.15)
PIT,TEMPO=1.18,1.65   # voix d'Eve validee par Badr : un peu plus aigue, x1,5
def rd(f):
    w=wave.open(f);assert (w.getframerate(),w.getnchannels(),w.getsampwidth())==(S,1,2),f+' : il faut du mono 48 kHz 16 bits'
    x=np.frombuffer(w.readframes(10**9),'<i2').astype(float);return x/np.abs(x).max()
def ola(x,s,sr=S):
    n=int(.04*sr);h=n//2;k=int(.012*sr);w=np.hanning(n);L=int(len(x)*s);y=np.zeros(L+2*n);g=np.zeros(L+2*n)+1e-9;p=0;o=0;prev=None
    while o<L-n:
        a=int(o/s)
        if prev is not None and prev+h+n<len(x):
            t=x[prev+h:prev+h+n];lo=max(0,a-k);seg=x[lo:min(len(x),a+k+n)]
            if len(seg)<=n:break
            d=seg[::1];a=lo+int(np.argmax(np.correlate(d,t,'valid')))
        if a+n>len(x):break
        y[o:o+n]+=x[a:a+n]*w;g[o:o+n]+=w;prev=a;o+=h
    return (y/g)[:L]
src={n:rd(f'{W}/{n}.wav') for n in{s[1] for s in pl['segments']}}
H=S//100;env={n:np.array([np.sqrt((x[i:i+H]**2).mean()) for i in range(0,len(x)-H,H)]) for n,x in src.items()}
def snap(n,a,b,lo,hi):      # cherche le silence le plus proche du mot, sans mordre sur le voisin
    e=env[n];th=e.max()*.035;i=max(0,min(len(e)-1,int(a*100)+3));m=max(lo,int(a*100)-18)
    while i>m and e[max(0,i-2):i+1].max()>th:i-=1
    j=max(0,int(b*100)-3);m=min(hi,int(b*100)+22,len(e)-1)
    while j<m and e[j:j+3].max()>th:j+=1
    return i/100,j/100
t=0;Q={};out=[];seg=pl['segments']
for k,(nm,n,a,b,g) in enumerate(seg):
    pv=[s for s in seg[:k] if s[1]==n];nx=[s for s in seg[k+1:] if s[1]==n]
    a2,b2=snap(n,a,b,int(pv[-1][3]*100) if pv else 0,int(nx[0][2]*100) if nx else 10**9)
    x=src[n][int(max(0,a2-.03)*S):int((b2+.05)*S)].copy()
    if n.startswith('eve'):x=ola(np.interp(np.arange(0,len(x)-1,PIT),np.arange(len(x)),x),PIT/TEMPO);v=TEMPO
    else:x=ola(x,1/K);v=K
    f=int(.01*S);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    t+=g;d=(b2-a2)/v;Q[nm]=round(t,3);Q[nm+'_']=round(t+d,3);out.append((t-.03/v,x));t+=d
D=round(t+1.25,2);v=np.zeros(int(D*S))
for a,x in out:
    i=max(0,int(a*S));x=x[:len(v)-i];v[i:i+len(x)]+=x*.86
Q['DUR']=D;json.dump(Q,open(W+'/q.json','w'))
o=wave.open(W+'/voix.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(S);o.writeframes((np.clip(v,-1,1)*32767).astype('<i2').tobytes());o.close()
if len(sys.argv)>2:
    h=open(sys.argv[2],encoding='utf8').read();h2=re.sub(r'(?m)^const Q=\{.*?\};$',lambda m:'const Q='+json.dumps(Q)+';',h,count=1);assert 'const Q={' in h2;open(sys.argv[2],'w',encoding='utf8').write(h2)
print('duree',D,'s ; images',int(round(D*30)));print(json.dumps(Q))
