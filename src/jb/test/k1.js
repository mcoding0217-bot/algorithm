const LS=['jblog','jbvar','jbprompt','jbif','jbfor','jbwhile','jbfor2','jbarray','jbarray2','jbstring','jbfunction','jbrecursion','jbobject','jbclass'];
const open=(p,w=1200)=>new Promise(r=>{const f=document.createElement('iframe');f.style.cssText=`width:${w}px;height:800px;position:absolute;left:0;top:0`;f.src='/'+p+'/index.html';f.onload=()=>r(f);document.body.append(f)});
const pool=async(a,fn,n=8)=>{const q=a.map((x,i)=>[x,i]),o=[];await Promise.all([...Array(n)].map(async()=>{while(q.length){const [x,i]=q.shift();o[i]=await fn(x,i)}}));return o};
const bad=[];let cnt={};const inc=k=>cnt[k]=(cnt[k]||0)+1;
const R=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pick=a=>a[R(0,a.length-1)];
const fs=await Promise.all(LS.map(p=>open(p)));const jobs=[];
fs.forEach((f,k)=>{const w=f.contentWindow,name=LS[k];const P=w.eval('PROGS'),Q=w.eval('QUIZ');if(!P.length||Q.length!==5)bad.push(name+' 비어 있음 '+P.length+' '+Q.length);
 for(const p of P){const ins=new Set([p.inp||'']);if(p.inp)for(let t=0;t<4000&&ins.size<14;t++){
   let s=p.inp;const hi=pick([1,3,8,20,99,999]);s=s.split('\n').map(l=>l.split(' ').map(x=>/^-?\d+$/.test(x)?(Math.random()<.25?x:R(-hi,hi)):Math.random()<.3?x:[...Array(R(1,8))].map(()=>pick([...'abanml'])).join('')).join(' ')).join('\n');
   if(/table|행과 열/.test(p.ask)||name==='jbarray2'){const n=R(1,4),m=R(1,4);s=[n+' '+m,...[...Array(n)].map(()=>[...Array(m)].map(()=>R(-99,99)).join(' '))].join('\n')}
   if(/개수\(1/.test(p.ask)){const n=R(1,8);s=n+'\n'+[...Array(n)].map(()=>R(-99,99)).join(' ')}
   if(/마지막은 0/.test(p.ask))s=[...[...Array(R(0,7))].map(()=>pick([-1,1])*R(1,99)),0].join('\n');
   if(!p.check(s.trim().split(/\s+/)))ins.add(s)}
  for(const i of ins)jobs.push([name,w,p.name,p.code,i,()=>{const st=w.eval('trace')(p,i);cnt.steps=(cnt.steps||0)+st.length;st.forEach((x,n)=>{if(/undefined|NaN|\[object|\$\{|함수 /.test(x.h.replace(/함수 (안|밖|add)/g,'')))bad.push(name+' '+p.name+' 설명: '+x.h)});if(/을\(|를\(/.test(JSON.stringify(st)))bad.push('조사');return st[st.length-1].out},'추적'])}
 Q.forEach((q,n)=>{if(q[5]==null)return;jobs.push([name,w,'퀴즈'+(n+1),q[1],q[5],()=>q[2][q[3]]+'\n','퀴즈'])})});
await pool(jobs,async([n,w,t,c,i,want,kind])=>{const r=await w.eval('runJS')(c,i);inc(kind);let e;try{e=want()}catch(x){bad.push(n+' '+t+' 추적 오류 '+x.stack.slice(0,300));return}const g=r.out.length?r.out.join('\n')+'\n':'';if(r.err)bad.push(n+' '+t+' 실행 오류 '+JSON.stringify(r.err)+c);else if(g!==e)bad.push(`${n} ${t} [${i}] 실제 ${JSON.stringify(g)} / 우리 ${JSON.stringify(e)}`)});
return {cnt,n:bad.length,bad:[...new Set(bad)].slice(0,40)}
