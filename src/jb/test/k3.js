const LS=['jblog','jbvar','jbprompt','jbif','jbfor','jbwhile','jbfor2','jbarray','jbarray2','jbstring','jbfunction','jbrecursion','jbobject','jbclass'];
const open=(p,w=1200)=>new Promise(r=>{const f=document.createElement('iframe');f.style.cssText=`width:${w}px;height:800px;position:absolute;left:0;top:0`;f.src='/'+p+'/index.html';f.onload=()=>r(f);document.body.append(f)});
const pool=async(a,fn,n=8)=>{const q=a.map((x,i)=>[x,i]),o=[];await Promise.all([...Array(n)].map(async()=>{while(q.length){const [x,i]=q.shift();o[i]=await fn(x,i)}}));return o};
const bad=[];let cnt={};const inc=k=>cnt[k]=(cnt[k]||0)+1;
const o=[];const fs=await Promise.all(LS.map(p=>open(p)));
await pool(fs,async(f,k)=>{const w=f.contentWindow,d=w.document,n=LS[k],run=w.eval('runJS');
 for(const c of d.querySelectorAll('.cmd')){const ex=c.querySelector('.cmd dd pre').textContent,r=await run(ex.replace(/([;}]) (?=\S)/g,'$1 '),'5',800);o.push(`${n} | ${ex.replace(/\n/g,'⏎')} | ${c.querySelector('dl').lastElementChild.textContent} | ${r.out.join('⏎')}${r.err?' ERR '+r.err.type+' '+r.err.msg:''}`)}
 const hp=d.querySelector('.hv pre');if(hp){const r=await run(hp.textContent.includes('score >=')?'const score=90;'+hp.textContent:hp.textContent,'민지');const h=d.querySelector('.hv .out').textContent;if(r.out.join('\n')!==h)bad.push(n+' 첫 그림 '+r.out+' / '+h+JSON.stringify(r.err))}
 const b=d.querySelector('#r1 .go');b.click();for(let i=0;i<60&&b.disabled;i++)await new Promise(r=>setTimeout(r,50));o.push(n+' 실행칸: '+d.querySelector('#r1 .out').textContent.replace(/\n/g,'⏎')+' '+d.querySelector('#r1 .er').textContent);
 const S=[...d.querySelectorAll('.ctl select')],yc=d.getElementById('yc'),yd=d.getElementById('yd');
 for(const s of S)for(const op of [...s.options]){s.value=op.value;s.oninput&&s.oninput();const c=yc.textContent;if(n==='jbrecursion'){const v=c.trim().split('\n').slice(-1)[0];if(!isFinite(v.replace('= ','')))bad.push(n+c);continue}
  let x=n==='jbclass'?'':await run(c,(d.getElementById('ya')||{}).value||'');if(!x)continue;const last=x.out[x.out.length-1]||'';inc('위젯');if(x.err||!(yd.textContent.includes(last)&&(n!=='jbfor2'||yd.textContent===x.out.map(l=>l.trim()).join('\n'))))bad.push(`${n} 위젯 ${JSON.stringify(c)} → ${JSON.stringify(x)} / ${yd.textContent}`)}
},7);
return {cnt,bad,o}
