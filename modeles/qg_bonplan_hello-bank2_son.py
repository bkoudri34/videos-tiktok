import wave,array,math,random
random.seed(4);SR=48000
# VOIX = la meme liste que dans le HTML ; voix.wav = mono 48 kHz 16 bits
REF=[0,1.6,4,8,8.8,10.1,12.2,12.9,14.1,16.4,18.9,21.1,23.2,25.6,28.2];VOIX=[0, 1.6, 4.1, 8.0, 8.9, 10.1, 11.7, 12.5, 13.7, 15.8, 18.0, 20.4, 23.5, 26.0, 28.46]
def R(t):
    i=0
    while i<len(REF)-2 and t>=REF[i+1]:i+=1
    return VOIX[i]+(t-REF[i])/(REF[i+1]-REF[i])*(VOIX[i+1]-VOIX[i])
D=VOIX[-1];N=int(SR*D)
w=wave.open('voix.wav');v=array.array('h',w.readframes(w.getnframes()));pk=max(map(abs,v))
mu=[0.0]*N;fx=[0.0]*N
def pluck(b,t,f,d,g):
    p=int(SR/f);r=[random.uniform(-1,1) for _ in range(p)]
    for i in range(p):r[i]=(r[i]+r[i-1]+r[i-2])/3
    o=int(t*SR);n=int(d*SR)
    for i in range(n):
        if o+i>=N:break
        x=r[i%p];r[i%p]=.4975*(x+r[(i+1)%p]);b[o+i]+=x*g*min(1,(n-i)/2000)
C,D4,E,F,GG,A,B=261.6,293.7,329.6,349.2,392,440,493.9
ch=[(C,E,GG),(A/2,C,E),(F/2*1,A/2,C),(GG/2,B/2,D4)]
bt=60/112
k=0;t=R(1.6)
while t<R(25.4):
    c=ch[(k//4)%4]
    pluck(mu,t,c[0],.6,.5) if k%4==0 else [pluck(mu,t+.012*i,n*2 if i==2 else n,.3,.2) for i,n in enumerate(c)]
    k+=1;t+=bt
for o in(0.02,R(25.62)):   # petit générique original
    for i,(q,n) in enumerate([(0,C*2),(.16,E*2),(.32,A*2),(.55,GG*2),(.8,D4*2),(1.05,C*4)]):pluck(mu,o+q,n,.8,.6);pluck(mu,o+q,n/2,.8,.35)
def popf(t,f0=420,f1=900,d=.09,g=.35):
    o=int(t*SR);ph=0
    for i in range(int(d*SR)):
        p=i/(d*SR);ph+=2*math.pi*(f0+(f1-f0)*p)/SR
        if o+i<N:fx[o+i]+=math.sin(ph)*g*(1-p)**1.5
def whoosh(t,d=.3,g=.22):
    o=int(t*SR);y=0
    for i in range(int(d*SR)):
        p=i/(d*SR);a=.05+.25*math.sin(math.pi*p);y+=a*(random.uniform(-1,1)-y)
        if o+i<N:fx[o+i]+=y*g*math.sin(math.pi*p)*2
def thud(t,g=.7):
    o=int(t*SR);ph=0
    for i in range(int(.16*SR)):
        p=i/(.16*SR);ph+=2*math.pi*(150-90*p)/SR
        if o+i<N:fx[o+i]+=(math.sin(ph)+.3*random.uniform(-1,1)*(1-p)**6)*g*(1-p)**2
def ding(t,g=.22):
    o=int(t*SR)
    for i in range(int(.6*SR)):
        if o+i<N:e=math.exp(-i/SR*7);fx[o+i]+=(math.sin(2*math.pi*1568*i/SR)+.5*math.sin(2*math.pi*2349*i/SR))*g*e
for x in(1.5,3.85,7.8,10.0,12.0,18.7,23.0,25.5):whoosh(R(x))
for x in(2.75,5.35,12.88,14.5,14.75,15.0,16.55,16.95,17.35,23.75):popf(R(x))
for x in(4.95,6.75,10.85):ding(R(x))
thud(R(9.0));thud(R(21.05))
for i in range(int(.5*SR)):   # miaou synthétique
    p=i/(.5*SR);f=230+120*math.sin(math.pi*min(1,p*1.3));x=2*math.pi*f*i/SR
    fx[int(R(19.92)*SR)+i]+=(math.sin(x)+.4*math.sin(2*x))*.06*math.sin(math.pi*p)
out=[];env=0
for i in range(N):
    a=v[i]/pk*.86 if i<len(v) else 0
    env=max(abs(a),env*.99992);duck=1-.62*min(1,env*2.2)
    out.append(a+mu[i]*.42*duck+fx[i]*.5)
m=max(map(abs,out));g=min(1,.84/m)
o=array.array('h')
for x in out:
    y=int(x*g*32767);o.append(y);o.append(y)
z=wave.open('mix.wav','wb');z.setnchannels(2);z.setsampwidth(2);z.setframerate(SR);z.writeframes(o.tobytes());print('crete',round(20*math.log10(m*g),1),'dB')
