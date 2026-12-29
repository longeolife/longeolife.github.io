/* ฉากอนุภาคหน้าแรก: จุดชุดเดียวเรียงตัวใหม่ 6 ฉากตามการเลื่อน ไม่ใช้ไลบรารี ถ้า WebGL ใช้ไม่ได้หรือเปิดลดการเคลื่อนไหว หน้าจะเป็นข้อความเรียงปกติ */
const box=document.querySelector('.lab'),cv=box?.querySelector('canvas'),caps=[...document.querySelectorAll('.lab .cap')];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,gl=!calm&&cv?.getContext('webgl',{alpha:true,antialias:false,powerPreference:'low-power'});
if(gl)start();
function start(){
  const small=innerWidth<760,N=small?11000:20000,R=Math.random,T=Math.PI*2;
  const P=[0,1,2,3,4].map(()=>new Float32Array(N*3)),S=new Float32Array(N*3),C=new Float32Array(N*3);
  const put=(k,i,x,y,z)=>{P[k][i*3]=x;P[k][i*3+1]=y;P[k][i*3+2]=z},G=()=>(R()+R()+R()-1.5)*.8;
  const edges=[];for(const a of[-1,1])for(const b of[-1,1])edges.push([0,a,b],[1,a,b],[2,a,b]);
  for(let i=0;i<N;i++){
    S[i*3]=R();S[i*3+1]=.75+R()*R()*2.1;S[i*3+2]=i%4?1:0;
    // 0 เกลียวดีเอ็นเอเป็นวงแหวน
    {const n=12,rung=R()<.34,a=rung?(Math.floor(R()*96)+.5)/96*T+G()*.004:R()*T,h=R()<.5?0:Math.PI,w=a*n/2+h,q=rung?(R()*2-1)*.2:.205,tb=rung?.004:.021*Math.sqrt(R()),ta=R()*T,rr=1.12+q*Math.cos(w)+tb*Math.cos(ta);put(0,i,rr*Math.cos(a),rr*Math.sin(a),q*Math.sin(w)+tb*Math.sin(ta))}
    // 1 ห้องหนึ่งห้องกับฝุ่นที่ลอยอยู่
    if(i%4==0){const e=edges[i/4%12|0],u=R()*2-1,v=[0,0,0];v[e[0]]=u;v[(e[0]+1)%3]=e[1];v[(e[0]+2)%3]=e[2];put(1,i,v[0]*1.12,v[1]*.8,v[2]*.85)}else put(1,i,(R()*2-1)*1.05,(R()*2-1)*.74,(R()*2-1)*.8);
    // 2 หน้าตัดเส้นผม 70 ไมครอน เทียบกับ PM2.5 ในสเกลเดียวกัน
    {const hr=1.12;if(i<N*.985){const a=R()*T,k=R(),r=k<.34?hr+G()*.012:k<.5?hr*.2+G()*.03:hr*Math.sqrt(R()*.93);put(2,i,r*Math.cos(a)-.12,r*Math.sin(a),G()*.05)}else{const a=R()*T,r=.04*Math.sqrt(R());put(2,i,1.2+r*Math.cos(a),r*Math.sin(a),0)}}
    // 3 แผ่นกรองจีบ ฝุ่นค้างอยู่ฝั่งซ้าย
    {const k=R();if(k<.5){const u=(R()*2-1)*1.05,z=(R()*2-1)*.75,f=Math.abs(((z*7)%1+1)%1-.5)*.34;put(3,i,.12+f,u,z)}else{const d=Math.pow(R(),2.2)*1.75;put(3,i,.06-d+G()*.03,(R()*2-1)*1.02*(1-d*.12),(R()*2-1)*.75)}}
    // 4 จาน 2:1:1 ผัก ข้าว โปรตีน
    {const k=R();let a,r,h=0,c=[.03,.16,.15];if(k<.2){a=R()*T;r=1.22+G()*.012}else if(k<.27){a=R()*T;r=.93+G()*.01}else{const m=R();const m0=m<.5?[Math.PI*.5+.07,Math.PI*1.5-.07]:m<.75?[-Math.PI*.5+.07,-.05]:[.05,Math.PI*.5-.07];a=m0[0]+R()*(m0[1]-m0[0]);r=.12+.76*Math.sqrt(R());const b=Math.sin(a*9+r*8)*Math.cos(r*11-a*4);h=(m<.5?.13+.1*b:m<.75?.2*(1-r*r)+.03:.1+.07*Math.abs(b))*R();c=m<.5?[.10,.52,.27]:m<.75?[.80,.60,.20]:[.86,.36,.25]}put(4,i,r*Math.cos(a),r*Math.sin(a),h);C.set(c,i*3)}
  }
  const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o},pg=gl.createProgram();
  gl.attachShader(pg,sh(gl.VERTEX_SHADER,`attribute vec3 a0,a1,a2,a3,a4,ac;attribute vec3 as;uniform float s,t,dpr,asp,zoom;uniform vec2 off;uniform mat3 m;varying vec4 v;
float st(float k){float d=as.x*.3;return smoothstep(d,d+.7,clamp(s-k,0.,1.));}
void main(){float w1=st(0.),w2=st(1.),w3=st(2.),w4=st(3.),w5=st(4.);vec3 p=mix(mix(mix(mix(mix(a0,a1,w1),a2,w2),a3,w3),a4,w4),a0,w5);
float mv=0.;mv+=w1*(1.-w1);mv+=w2*(1.-w2);mv+=w3*(1.-w3);mv+=w4*(1.-w4);mv+=w5*(1.-w5);
float h=as.x*61.;vec3 n=vec3(sin(p.y*2.3+h+t*.5),sin(p.z*2.1+h*1.7+t*.43),cos(p.x*1.9+h*.7+t*.37));float room=w1*(1.-w2);p+=n*(mv*.95+room*.075*as.z+.004);
p.x+=w3*(1.-w4)*step(p.x,.0)*fract(as.x*7.+t*.06)*.16;
p=m*p;float z=3.6/(3.6-p.z);vec2 q=p.xy*z*zoom;gl_Position=vec4(q.x/max(asp,1.)*1.+off.x,q.y*min(asp,1.)/1.+off.y,0.,1.);
float ring=1.-w1+w5;gl_PointSize=clamp(as.y*z*dpr*mix(1.5,1.95,ring),1.2,11.);float f=clamp(.7+p.z*.4,.22,1.);vec3 ink=mix(vec3(.04,.17,.16),vec3(.05,.50,.45),fract(as.x*13.));v=vec4(mix(ink,ac,w4*(1.-w5*.8)),mix(f,max(f,.5+p.z*.45),ring)*(.95-mv*.75));}`));
  gl.attachShader(pg,sh(gl.FRAGMENT_SHADER,`precision mediump float;varying vec4 v;void main(){float d=length(gl_PointCoord-.5);float a=smoothstep(.5,.32,d)*v.a;gl_FragColor=vec4(v.rgb*a,a);}`));
  gl.linkProgram(pg);if(!gl.getProgramParameter(pg,gl.LINK_STATUS)){console.warn(gl.getProgramInfoLog(pg));return}
  gl.useProgram(pg);[...P.map((d,i)=>['a'+i,d,3]),['ac',C,3],['as',S,3]].forEach(([n,d,k])=>{gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,d,gl.STATIC_DRAW);const l=gl.getAttribLocation(pg,n);gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,k,gl.FLOAT,false,0,0)});
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);const U=n=>gl.getUniformLocation(pg,n),u={};['s','t','dpr','asp','zoom','off','m'].forEach(n=>u[n]=U(n));
  box.classList.add('on');
  // มุมกล้องแต่ละฉาก: เอียงหน้า หันข้าง หมุนตามเวลา
  const TX=[-.35,.22,0,.16,-.98,-.35],TY=[.35,.5,0,-.62,0,.35],SZ=[.09,0,0,0,.035,.09],SY=[0,.12,0,0,0,0],L=(A,s)=>{const i=Math.min(4,Math.floor(s)),f=s-i,e=f*f*(3-2*f);return A[i]+(A[i+1]-A[i])*e};
  let pw=0,goal=0,first=true,vel=0,zm=.6,oy=0,W,H,D,want=0,cur=0,on=true,mx=0,my=0,az=0,ay=0,last=0,wide;
  const size=()=>{D=Math.min(devicePixelRatio||1,2);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*D;cv.height=H*D;gl.viewport(0,0,cv.width,cv.height);wide=W>=900;const vh=innerHeight,A=vh-68-84-Math.max(...caps.map(c=>c.offsetHeight));zm=wide?.63:Math.max(.36,Math.min(.68,A/(W*1.26)));oy=wide?-.03:1-2*(72+Math.max(A,W*zm*1.1)/2)/H;read()};
  const read=()=>{const r=box.getBoundingClientRect();want=Math.max(0,Math.min(1,-r.top/(r.height-H)))*5;if(Math.abs(want-pw)>.004){const dn=want>pw;goal=Math.max(0,Math.min(5,dn?Math.max(goal,Math.ceil(want-.06)):Math.min(goal,Math.floor(want+.06))));pw=want}if(first){goal=Math.round(want);first=false}};
  const show=()=>caps.forEach((c,i)=>{const d=cur-i,o=Math.max(0,Math.min(1,1.25-Math.pow(Math.abs(d)/.46,2)*1.25));c.style.opacity=o;c.style.transform=`translate3d(0,${-d*(wide?90:34)}px,0)`;c.inert=o<.3;c.style.visibility=o?'visible':'hidden'});
  const frame=n=>{if(!on)return;const dt=Math.min(.05,(n-last)/1000||0);last=n;
    {const gap=goal-cur,mx=Math.max(1,Math.abs(gap))*1.55;vel+=(Math.max(-mx,Math.min(mx,gap*5))-vel)*Math.min(1,dt*14);cur=Math.abs(gap)<.002?goal:cur+vel*dt}const s=cur;
    az+=L(SZ,s)*dt;ay+=L(SY,s)*dt;const x=L(TX,s)+my*.12,y=L(TY,s)+ay*L([0,1,0,0,0,0],s)+mx*.16,z=az*L([1,0,0,0,1,1],s),cx=Math.cos(x),sx=Math.sin(x),cy=Math.cos(y),sy=Math.sin(y),cz=Math.cos(z),sz=Math.sin(z);
    // R = Rx*Ry*Rz แบบเรียงคอลัมน์
    gl.uniformMatrix3fv(u.m,false,[cy*cz,sx*sy*cz+cx*sz,-cx*sy*cz+sx*sz,-cy*sz,-sx*sy*sz+cx*cz,cx*sy*sz+sx*cz,sy,-sx*cy,cx*cy]);
    gl.uniform1f(u.s,s);gl.uniform1f(u.t,n/1000);gl.uniform1f(u.dpr,D);gl.uniform1f(u.asp,W/H);gl.uniform1f(u.zoom,zm);gl.uniform2f(u.off,wide?.46:0,oy);
    gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.drawArrays(gl.POINTS,0,N);show();requestAnimationFrame(frame)};
  addEventListener('scroll',read,{passive:true});let lw=innerWidth,lh=innerHeight;addEventListener('resize',()=>{if(innerWidth!=lw||Math.abs(innerHeight-lh)>180){lw=innerWidth;lh=innerHeight;size()}});if(matchMedia('(hover:hover)').matches)addEventListener('pointermove',e=>{mx+=((e.clientX/innerWidth*2-1)-mx)*.2;my+=((e.clientY/innerHeight*2-1)-my)*.2},{passive:true});
  new IntersectionObserver(([e])=>{const was=on;on=e.isIntersecting;if(on&&!was){last=performance.now();requestAnimationFrame(frame)}}).observe(box);
  cv.addEventListener('webglcontextlost',()=>{on=false;box.classList.remove('on');caps.forEach(c=>{c.removeAttribute('style');c.inert=false})});
  size();cur=goal;requestAnimationFrame(frame);
}
