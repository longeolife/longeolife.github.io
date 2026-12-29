/* motion ตามการเลื่อนทั้งเว็บ: ใส่ค่า --p (0 ถึง 1) ให้แต่ละชิ้นตามตำแหน่งบนจอ แล้วให้ CSS วาดต่อ */
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,$=s=>[...document.querySelectorAll(s)];
if(!calm){
  document.documentElement.classList.add('mo');
  const el=$('h2:not(.lab h2),.trio li,.arts a,.j3 li,.facts>div,.why dl div,.film,.steps li,.more li,.warn,[data-p]').map(n=>({n,a:n.closest('.spec')?null:.98,b:.74})).filter(x=>x.a),
    spec=$('.spec').map(n=>({n,f:[...n.querySelectorAll('.f')],k:n.querySelectorAll('.f').length,i:0,q:0}));
  let tick=0;const see=new Set(),io=new IntersectionObserver(E=>{E.forEach(e=>e.isIntersecting?see.add(e.target):see.delete(e.target));go()},{rootMargin:'25% 0px 5% 0px'}),map=new Map(el.map(x=>[x.n,x]));el.forEach(x=>io.observe(x.n));
  const draw=()=>{tick=0;const H=innerHeight,end=scrollY+H>document.documentElement.scrollHeight-4,R=[...see].map(n=>[n,n.getBoundingClientRect().top/H]);
    R.forEach(([n,t])=>{const x=map.get(n),p=end&&t<1?1:Math.max(0,Math.min(1,(x.a-t)/(x.a-x.b)));n.style.setProperty('--p',p.toFixed(3))});
    spec.forEach(s=>{const r=s.n.getBoundingClientRect();if(r.bottom<-50||r.top>H+50)return;const h=s.n.firstElementChild.offsetHeight,p=Math.max(0,Math.min(1,(h*.3-r.top)/(r.height-h*.7))),c=p*s.k-.5;s.n.style.setProperty('--p',p.toFixed(4));
      const pp=Math.max(0,Math.min(1,-r.top/(r.height-h))),x=pp*(s.k-1);if(Math.abs(pp-s.q)>.002){const t=pp>s.q?Math.max(s.i,Math.ceil(x-.3)):Math.min(s.i,Math.floor(x+.1));s.i=Math.max(0,Math.min(s.k-1,t));s.q=pp}s.f.forEach((f,i)=>{f.style.opacity=i==s.i?1:0;f.style.setProperty('--d',Math.sign(s.i-i))})})},
    go=()=>{tick||=requestAnimationFrame(draw)};
  addEventListener('scroll',go,{passive:true});addEventListener('resize',go);go();
}
