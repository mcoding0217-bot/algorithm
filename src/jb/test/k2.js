const LS=['jblog','jbvar','jbprompt','jbif','jbfor','jbwhile','jbfor2','jbarray','jbarray2','jbstring','jbfunction','jbrecursion','jbobject','jbclass'];
const open=(p,w=1200)=>new Promise(r=>{const f=document.createElement('iframe');f.style.cssText=`width:${w}px;height:800px;position:absolute;left:0;top:0`;f.src='/'+p+'/index.html';f.onload=()=>r(f);document.body.append(f)});
const pool=async(a,fn,n=8)=>{const q=a.map((x,i)=>[x,i]),o=[];await Promise.all([...Array(n)].map(async()=>{while(q.length){const [x,i]=q.shift();o[i]=await fn(x,i)}}));return o};
const bad=[];let cnt={};const inc=k=>cnt[k]=(cnt[k]||0)+1;
const f=await open('jblog'),w=f.contentWindow,run=w.eval('runJS'),lint=w.eval('lint'),show=[];
await pool([1,2,3,4,5,6,7,8,9],async n=>{const t=await(await fetch(`/jbcheck${n}/index.html`)).text(),Q=JSON.parse(t.match(/,Q=(\[.*\]),KEY=/)[1]);
 for(const [i,q] of Q.entries()){const id=`jb${n}-${i+1}`,go=async(c,ms=3000)=>{inc('실행');const l=lint(c);return l?{out:[],err:l}:run(c,q.in||'',ms)};const str=r=>r.out.join('\n').split('\n').map(x=>x.trim()).join('\n').trim();
  if(q.t==='o'){const r=await go(q.c);if(r.err||str(r)!==q.ans[0].trim())bad.push(id+' '+JSON.stringify(r)+' / '+q.ans[0])}
  if(q.t==='f'){if(!q.out)bad.push(id+' out 없음');for(const a of q.ans){const r=await go(q.c.replace('____',()=>a));if(r.err||str(r)!==(q.out||'').trim())bad.push(id+' '+a+' '+JSON.stringify(r)+' / '+q.out)}}
  if(q.t==='e'){if(!q.out)bad.push(id+' out 없음');const L=q.c.split('\n'),r0=await go(q.c,800);if(!r0.err&&str(r0)===q.out.trim())bad.push(id+' 원래 코드가 맞음');L[q.ans-1]=L[q.ans-1].match(/^ */)[0]+q.fix;const r=await go(L.join('\n'));if(r.err||str(r)!==q.out.trim())bad.push(id+' 고친 뒤 '+JSON.stringify(r)+' / '+q.out)}
  if(q.t==='c'&&!/____|\/\/ \?/.test(q.c)){const r=await go(q.c,800);show.push(id+' '+q.q+' → '+q.opt[q.ans-1]+' :: '+r.out.slice(0,2).join('|')+(r.err?' ERR '+r.err.type+' '+r.err.msg:''))}
  if(q.t==='c'&&/____/.test(q.c)){for(const [j,o] of q.opt.entries()){const r=await go(q.c.replace('____',()=>o),800);show.push(id+(j===q.ans-1?' ★':' ')+o+' :: '+r.out.slice(0,3).join('|')+(r.err?' ERR '+r.err.type:''))}}
  inc(q.t)}},9);
return {cnt,bad,show}
