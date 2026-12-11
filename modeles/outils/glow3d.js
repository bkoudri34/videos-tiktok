// Style « Glow up 3D » : un personnage façon pâte à modeler dans sa chambre la nuit (Three.js), et son « avatar » bien habillé
// qui peut apparaître à côté de lui. Déterministe : tout dépend uniquement de t (renderAt(t) -> extra(t)).
// La config (avant ce fichier) définit GLOW = {lines:[{shot:'close'|'mid'|'wide'|'duo'|'desk', J:'pose', A:'pose'|null}...]}
// Poses : idle, sad, think, talk, point, shrug, cool, wave.
(function(){
const W=1080,H=1920;
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
R.setPixelRatio(1);R.setSize(W,H,false);
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
R.outputEncoding=THREE.sRGBEncoding;
document.getElementById('three').appendChild(R.domElement);
const sc=new THREE.Scene();sc.background=new THREE.Color(0x1a1230);
const cam=new THREE.PerspectiveCamera(30,W/H,0.1,60);

function mat(c,o){return new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:0.9,metalness:0},o||{}))}
function M(geo,m){const x=new THREE.Mesh(geo,m);x.castShadow=true;x.receiveShadow=true;return x}
function cap(r,len,m){return M(new THREE.CapsuleGeometry(r,len,8,16),m)}
function sph(r,m){return M(new THREE.SphereGeometry(r,32,24),m)}
function box(w,h,d,m){return M(new THREE.BoxGeometry(w,h,d),m)}

// lumières : ambiance nuit violette + lueur bleue de l'écran
sc.add(new THREE.HemisphereLight(0xc9b8ff,0x1a1028,0.45));
const key=new THREE.DirectionalLight(0xffe6f0,0.55);key.position.set(2.5,4.5,4);key.castShadow=true;
key.shadow.mapSize.set(1024,1024);key.shadow.camera.left=-3;key.shadow.camera.right=3;key.shadow.camera.top=3;key.shadow.camera.bottom=-1;key.shadow.radius=6;key.shadow.bias=-0.0005;
sc.add(key);
const scr=new THREE.PointLight(0x8fc8ff,1.4,4.5,1.6);scr.position.set(-0.95,1.35,-0.2);sc.add(scr);
const rim=new THREE.DirectionalLight(0xff7ac8,0.35);rim.position.set(-3,3,-3);sc.add(rim);

// chambre : sol, mur du fond, mur de gauche, poster, bureau, écran, lampe
const floor=M(new THREE.PlaneGeometry(14,14),mat(0x2b2140));floor.rotation.x=-Math.PI/2;sc.add(floor);
const back=M(new THREE.PlaneGeometry(14,8),mat(0x6a4c9c));back.position.set(0,4,-1.6);sc.add(back);
const left=M(new THREE.PlaneGeometry(10,8),mat(0x8b4f86));left.rotation.y=Math.PI/2;left.position.set(-2.3,4,1);sc.add(left);
const poster=box(0.9,1.2,0.02,mat(0xf2b8d8));poster.position.set(0.9,2.0,-1.58);sc.add(poster);
const poster2=box(0.6,0.6,0.02,mat(0xffd166));poster2.position.set(1.75,2.35,-1.58);sc.add(poster2);
const desk=box(1.1,0.06,0.6,mat(0x3d2f52));desk.position.set(-1.25,0.78,-0.9);sc.add(desk);
for(const dx of [-0.5,0.5])for(const dz of [-0.25,0.25]){const lg=box(0.05,0.78,0.05,mat(0x2a2038));lg.position.set(-1.25+dx,0.39,-0.9+dz);sc.add(lg)}
const mon=box(0.62,0.4,0.04,mat(0x111018));mon.position.set(-1.25,1.12,-1.08);sc.add(mon);
const monS=M(new THREE.PlaneGeometry(0.56,0.34),new THREE.MeshBasicMaterial({color:0x9fd4ff}));monS.position.set(-1.25,1.12,-1.055);sc.add(monS);
const stand=box(0.06,0.14,0.06,mat(0x111018));stand.position.set(-1.25,0.88,-1.08);sc.add(stand);
const chair=box(0.5,0.08,0.5,mat(0x2a2038));chair.position.set(-1.1,0.48,-0.25);sc.add(chair);
const chairB=box(0.5,0.6,0.07,mat(0x2a2038));chairB.position.set(-1.1,0.8,-0.02);sc.add(chairB);

// personnage
function seg(r,len,m){const p=new THREE.Group();const c=cap(r,len,m);c.position.y=-(len/2+r*0.6);p.add(c);p.userData.len=len+r*1.2;return p}
function guy(o){
 const skin=mat(o.skin),top=mat(o.top),bot=mat(o.bottom),shoe=mat(o.shoe||0x1b1b22),hairM=mat(o.hair||0x2b211c);
 const thin=o.thin||0;
 const root=new THREE.Group(),body=new THREE.Group();root.add(body);
 const hipY=0.93;
 const legs=[];
 for(const s of [-1,1]){
  const th=seg(0.072-thin*0.012,0.36,bot);th.position.set(s*0.095,hipY,0);
  const sh=seg(0.056-thin*0.01,0.34,bot);sh.position.y=-th.userData.len;th.add(sh);
  const ft=cap(0.05,0.12,shoe);ft.rotation.x=Math.PI/2;ft.position.set(0,-sh.userData.len-0.02,0.06);sh.add(ft);
  body.add(th);legs.push({th,sh});
 }
 const pel=sph(0.16,bot);pel.scale.set(1.1,0.75,0.85);pel.position.y=hipY+0.04;body.add(pel);
 const torso=new THREE.Group();torso.position.y=hipY+0.05;body.add(torso);
 const ab=cap(0.14-thin*0.02,0.16,top);ab.scale.set(1.05,1,0.72);ab.position.y=0.2;torso.add(ab);
 const ch=sph(0.19-thin*0.02,top);ch.scale.set(1.22,0.95,0.7);ch.position.y=0.44;torso.add(ch);
 if(o.suit){
  const shirt=box(0.09,0.2,0.02,mat(0xf5f5f0));shirt.position.set(0,0.46,0.135);shirt.rotation.x=-0.12;torso.add(shirt);
  const tie=box(0.035,0.17,0.02,mat(0xc8243a));tie.position.set(0,0.44,0.148);tie.rotation.x=-0.12;torso.add(tie);
  for(const s of [-1,1]){const lap=box(0.07,0.2,0.02,mat(o.top));lap.position.set(s*0.075,0.46,0.14);lap.rotation.set(-0.12,0,s*0.35);torso.add(lap)}
  const pocket=box(0.05,0.012,0.01,mat(0xf5f5f0));pocket.position.set(0.11,0.52,0.13);torso.add(pocket);
 } else if(o.hood!==false){
  const hood=sph(0.12,top);hood.scale.set(1.3,0.55,1.0);hood.position.set(0,0.6,-0.06);torso.add(hood);
  const pouch=box(0.18,0.07,0.02,mat(o.top));pouch.position.set(0,0.2,0.105);torso.add(pouch);
  for(const s of [-1,1]){const str=cap(0.006,0.09,mat(0xdddddd));str.position.set(s*0.04,0.5,0.14);torso.add(str)}
 } else if(o.overshirt){
  // surchemise ouverte sur un t-shirt (couleur o.tee, blanc par défaut) : bande du t-shirt devant, revers et poches poitrine
  const tee=box(0.1,0.42,0.02,mat(o.tee||0xf2f2ee));tee.position.set(0,0.33,0.125);tee.rotation.x=-0.06;torso.add(tee);
  const neckT=box(0.11,0.03,0.02,mat(o.tee||0xf2f2ee));neckT.position.set(0,0.58,0.09);torso.add(neckT);
  for(const s of [-1,1]){
   const lap=box(0.05,0.15,0.02,mat(o.top));lap.position.set(s*0.065,0.54,0.12);lap.rotation.set(-0.15,0,s*0.3);torso.add(lap);
   const pk=box(0.075,0.065,0.012,mat(o.top));pk.position.set(s*0.12,0.43,0.135);torso.add(pk);
   const fl=box(0.08,0.014,0.014,mat(0x2a2f22));fl.position.set(s*0.12,0.465,0.14);torso.add(fl);
  }
 }
 const shY=0.55,shX=0.24-thin*0.03;
 for(const s of [-1,1]){const d=sph(0.08-thin*0.01,top);d.position.set(s*shX,shY,0);torso.add(d)}
 const neck=cap(0.045,0.06,skin);neck.position.y=shY+0.1;torso.add(neck);
 const head=new THREE.Group();head.position.y=shY+0.17;torso.add(head);
 const hd=sph(0.115,skin);hd.scale.set(0.92,1.12,1.0);hd.position.y=0.11;head.add(hd);
 const jaw=sph(0.08,skin);jaw.scale.set(1.0,0.8,1.0);jaw.position.set(0,0.04,0.025);head.add(jaw);
 const nose=sph(0.024,skin);nose.position.set(0,0.1,0.117);head.add(nose);
 for(const s of [-1,1]){const ear=sph(0.025,skin);ear.scale.set(0.5,1,0.8);ear.position.set(s*0.105,0.1,0);head.add(ear)}
 // yeux + paupières (lids = paupières lourdes, l'air fatigué)
 const eyeM=mat(0x17131c);const lidM=mat(o.skin);const lids=[];
 for(const s of [-1,1]){
  const e=sph(0.017,eyeM);e.position.set(s*0.04,0.135,0.1);head.add(e);
  const lid=sph(0.024,lidM);lid.scale.set(1,0.55,0.75);lid.position.set(s*0.04,0.155,0.1);head.add(lid);lids.push(lid);
  const brow=box(0.05,0.009,0.01,hairM);brow.position.set(s*0.042,0.178,0.105);brow.rotation.z=s*(o.sad?-0.25:0.12);head.add(brow);
 }
 const mouth=box(o.sad?0.04:0.05,0.007,0.01,mat(0x6b2b35));mouth.position.set(0,0.055,0.098);if(!o.sad)mouth.rotation.z=0;head.add(mouth);
 // cheveux
 if(o.messy){
  for(let k=0;k<11;k++){const a=k/11*Math.PI*2;const hb=sph(0.045,hairM);hb.position.set(Math.cos(a)*0.07,0.22+0.02*Math.sin(k*2.3),Math.sin(a)*0.06-0.01);head.add(hb)}
  const top2=sph(0.1,hairM);top2.scale.set(1,0.45,1);top2.position.set(0,0.21,-0.005);head.add(top2);
 } else {
  const cut=sph(0.112,hairM);cut.scale.set(0.95,0.5,1.0);cut.position.set(0,0.2,-0.01);head.add(cut);
  const quiff=sph(0.05,hairM);quiff.scale.set(1.6,0.6,1);quiff.position.set(0.02,0.24,0.06);head.add(quiff);
 }
 // boutons
 if(o.acne){const red=mat(0xc8465a);const pts=[[0.06,0.08],[-0.07,0.06],[0.045,0.16],[-0.05,0.18],[0.08,0.12],[-0.02,0.03],[0.02,0.2],[-0.085,0.12]];
  for(const [x,y] of pts){const p=sph(0.009,red);const z=Math.sqrt(Math.max(0.0001,0.0125-x*x*0.9))*0.92;p.position.set(x,y,z);head.add(p)}}
 // barbe de 3 jours
 if(o.stubble){const st=mat(0x3a2f2a);for(let k=0;k<26;k++){const a=-1.1+k/25*2.2;const d=sph(0.0045,st);d.position.set(Math.sin(a)*0.075,0.045+0.03*Math.cos(a*1.4),Math.cos(a)*0.075+0.02);head.add(d)}}
 // casque de gamer
 if(o.headset){const hm=mat(0x15151c);const band=M(new THREE.TorusGeometry(0.125,0.014,10,32,Math.PI),hm);band.position.set(0,0.11,0);head.add(band);
  for(const s of [-1,1]){const cup=M(new THREE.CylinderGeometry(0.045,0.045,0.035,20),hm);cup.rotation.z=Math.PI/2;cup.position.set(s*0.118,0.1,0);head.add(cup)}
  const mic=cap(0.006,0.11,hm);mic.rotation.set(0,0,-1.2);mic.position.set(0.09,0.04,0.07);head.add(mic)}
 const arms={};
 for(const s of [-1,1]){
  const ua=seg(0.048-thin*0.01,0.24,top);ua.position.set(s*shX,shY,0);
  const fa=seg(0.04-thin*0.008,0.22,top);fa.position.y=-ua.userData.len;ua.add(fa);
  const hn=sph(0.046,skin);hn.scale.set(0.85,1.15,0.6);hn.position.y=-fa.userData.len-0.02;fa.add(hn);
  torso.add(ua);arms[s]={ua,fa};
 }
 return {root,body,torso,head,arms,legs,lids};
}

// tenues réglables par épisode : GLOW.J / GLOW.A remplacent les valeurs par défaut (top, bottom, shoe, hair, thin, acne, stubble, headset, messy, sad, suit, hood:false, overshirt + tee)
const J=guy(Object.assign({skin:0xead9c6,top:0x8c8f98,bottom:0x7c808a,shoe:0xf0f0f0,hair:0x2d221c,thin:1,acne:true,stubble:true,headset:true,messy:true,sad:true},GLOW.J||{}));
const A=guy(Object.assign({skin:0xead9c6,top:0x1f2b47,bottom:0x23293a,shoe:0x15151a,hair:0x2d221c,suit:true},GLOW.A||{}));
J.root.position.set(0,0,0);sc.add(J.root);
A.root.position.set(0.62,0,0.15);A.root.rotation.y=-0.35;sc.add(A.root);
const glow=M(new THREE.RingGeometry(0.3,0.42,48),new THREE.MeshBasicMaterial({color:0xffd166,transparent:true,opacity:0.0,side:THREE.DoubleSide}));
glow.rotation.x=-Math.PI/2;glow.position.set(0.62,0.01,0.15);sc.add(glow);

// poses : {L:[uz,ux,fz,fx], O:[...] , hy, hp, lean, jump}
function pose(n,t){
 const w=Math.sin(t*7.3),w2=Math.sin(t*4.1+1);
 switch(n){
  case 'sad':return {L:[0.06,0.08,0,0.1],O:[0.06,0.08,0,0.1],hy:0.04*Math.sin(t*0.8),hp:0.32,lean:0.2,jump:0};
  case 'talk':return {L:[0.25,-0.55+0.28*w,0,1.1+0.25*w2],O:[0.15,-0.1,0,0.3],hy:0.1*w2,hp:0.05*w,lean:0.04,jump:0};
  case 'point':return {L:[1.35,-0.35,0,0.05],O:[0.14,0,0,0.25],hy:0.15,hp:-0.05,lean:0.06,jump:0};
  case 'shrug':return {L:[0.55,-0.6,0,1.6],O:[0.55,-0.6,0,1.6],hy:0.15*w2,hp:0.12,lean:-0.02,jump:0.02};
  case 'cool':return {L:[2.5,0,-0.4,0],O:[2.5,0,-0.4,0],hy:0,hp:-0.12,lean:0,jump:0.05*Math.abs(Math.sin(t*6))};
  case 'think':return {L:[0.2,-0.9,0,2.3],O:[0.2,-0.5,0,1.5],hy:0.2,hp:-0.12,lean:0,jump:0};
  case 'wave':return {L:[2.2,-0.2,-0.6+0.4*Math.sin(t*9),0],O:[0.12,0,0,0.15],hy:0.1,hp:-0.05,lean:0,jump:0};
  case 'hand':return {L:[0.3,-0.7,0,1.3],O:[0.12,0,0,0.15],hy:-0.05,hp:-0.05,lean:-0.02,jump:0};
  default:return {L:[0.12,0,0,0.15],O:[0.12,0,0,0.15],hy:0.05*Math.sin(t*1.3),hp:0,lean:0,jump:0};
 }
}
function mixP(a,b,k){const f=(x,y)=>x+(y-x)*k;return {L:a.L.map((v,i)=>f(v,b.L[i])),O:a.O.map((v,i)=>f(v,b.O[i])),hy:f(a.hy,b.hy),hp:f(a.hp,b.hp),lean:f(a.lean,b.lean),jump:f(a.jump,b.jump)}}
function apply(g,p,inner,t,talking){
 for(const s of [-1,1]){const a=s===inner?p.L:p.O;const Q=g.arms[s];Q.ua.rotation.set(a[1],0,s*a[0]);Q.fa.rotation.set(-a[3],0,s*a[2])}
 g.head.rotation.set(p.hp+(talking?0.05*Math.sin(t*11):0),p.hy,0);
 g.torso.rotation.set(p.lean,0,0);
 const br=Math.sin(t*2.2)*0.008;g.body.position.y=p.jump+br;g.torso.scale.set(1+br,1+br,1+br);
 const blink=(Math.sin(t*1.7)>0.985)?0.4:1;for(const l of g.lids)l.scale.y=0.55*blink+0.0001;
}
function lineAt(t){let i=0;for(let k=0;k<S.length;k++)if(t>=S[k]-0.05)i=k;return i}
const SHOT={
 close:{p:[0.06,1.86,2.05],l:[0,1.79,0]},
 mid:{p:[0.25,1.45,3.6],l:[-0.1,1.25,0]},
 wide:{p:[0.2,1.5,6.4],l:[-0.35,1.05,-0.4]},
 desk:{p:[1.15,1.75,2.9],l:[-0.45,1.4,-0.45]},
 duo:{p:[0.35,1.6,4.6],l:[0.3,1.47,0]},
 avatar:{p:[0.75,1.66,2.0],l:[0.62,1.6,0.15]},
};
const v3=(a)=>new THREE.Vector3(...a);
window.extra=function(t){
 const i=lineAt(t),L=GLOW.lines[i],prev=GLOW.lines[Math.max(0,i-1)];
 const t0=S[i],k=Math.min(1,Math.max(0,(t-t0+0.05)/0.3)),ke=1-Math.pow(1-k,3);
 const lp=t-(END-0.45);
 apply(J,mixP(pose(i>0?prev.J:L.J,t),pose(L.J,t),i>0?ke:1),-1,t,!L.A);
 // avatar : apparaît avec un rebond et un halo doré, disparaît sinon
 const showA=!!L.A&&lp<=0, wasA=i>0&&!!prev.A;
 let s=showA?(wasA?1:Math.min(1,(t-t0)/0.45)):0;s=s<1?(1-Math.pow(1-s,3))*(1+0.12*Math.sin(s*Math.PI)):1;
 A.root.visible=s>0.001;A.root.scale.setScalar(Math.max(0.001,s));
 if(L.A)apply(A,pose(L.A,t),1,t,false);
 glow.material.opacity=0.65*s*(0.75+0.25*Math.sin(t*4));
 // caméra
 const sh=SHOT[L.shot||'mid'];
 const since=t-t0;const punch=since>=0&&since<0.4?(1-Math.min(1,since/0.4))**2*0.25:0;
 const drift=0.03*Math.sin(t*0.7),dz=-0.1*Math.min(1,since/3);
 const p=v3(sh.p),l=v3(sh.l);const dir=p.clone().sub(l).normalize();
 p.addScaledVector(dir,dz-punch);p.x+=drift;p.y+=0.015*Math.sin(t*1.1);
 if(lp>0){const w0=SHOT[GLOW.lines[0].shot||'close'];const q=Math.min(1,lp/0.4);p.lerp(v3(w0.p),q);l.lerp(v3(w0.l),q)}
 cam.position.copy(p);cam.lookAt(l);cam.updateMatrixWorld();
 scr.intensity=1.3+0.15*Math.sin(t*13)*Math.sin(t*3.1);
 R.render(sc,cam);
};
})();
