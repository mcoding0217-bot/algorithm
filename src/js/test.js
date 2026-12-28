// 자바스크립트 게임 점검: 게임 칸이 있는 페이지에서 불러와 쓴다. await JT.programs(), await JT.checks(), await JT.play()
(()=>{
// 일꾼 안에서 쓰는 도구: up(번) wait(초) key(키) hold(키) click(x,y) move(x,y) cmd(종류,몇째) out()
const HELP=`;(()=>{const P=[];_game.log(s=>P.push(s));let L={c:[]};const F=(d,e=[])=>{const r=_game.frame(d,e);if(r.err){const x=Error(r.err.type+': '+r.err.msg+' ('+r.err.line+'줄)');throw x}if(r.c.length)L=r;return r};
const D=(k,v)=>Object.defineProperty(globalThis,k,{value:v,writable:true,configurable:true});
D('F',F);D('up',n=>{for(let i=0;i<n;i++)F(1/60)});D('wait',s=>{for(let i=0;i<Math.round(s*60);i++)F(1/60)});D('hold',k=>_evs.push(['kd',k]));D('click',(x,y)=>F(0,[['md',x,y,'LEFT'],['mu',x,y,'LEFT']]));D('move',(x,y)=>F(0,[['mm',x,y]]));D('cmd',(t,i=0)=>L.c.filter(c=>c[0]===t)[i]);D('out',()=>P.join('\\n'));D('_evs',[]);
const f0=_game.frame;_game.frame=(d,e)=>f0.call(_game,d,[..._evs.splice(0),...e]);
D('key',k=>{F(0,[['kd',k],['ku',k]])});
D('J',{sp:[['kd','SPACE'],['ku','SPACE']],held:new Set(),until(f,act=()=>[],n=12000){for(let i=0;i<n;i++){if(f())return i;F(1/60,act(i))}return null},
 steer(who,tx,m=8){const w=who.x>tx+m?'LEFT':who.x<tx-m?'RIGHT':null,ev=[];for(const k of[...this.held])if(k!==w){this.held.delete(k);ev.push(['ku',k])}if(w&&!this.held.has(w)){this.held.add(w);ev.push(['kd',w])}return ev}})})();`;
const run=(code,qs,ms=20000)=>new Promise(res=>{const src=PZ.JSRC+HELP,w=new Worker(URL.createObjectURL(new Blob([src],{type:'text/javascript'})));const out=[];let i=-1;
 const end=r=>{clearTimeout(t);w.terminate();res(r)},t=setTimeout(()=>end({err:'시간 초과',out}),ms);w.onerror=e=>end({err:e.message,out});
 const next=()=>++i<qs.length?w.postMessage({id:i,q:qs[i]}):end({out});
 w.onmessage=({data:d})=>{if(d.id==null)return;const r=JSON.parse(d.r);if(r.err)return end({err:`${r.err.type}: ${r.err.msg} (${r.err.line}줄)`,out});if(d.id!==-1)out.push(r.q);next()};w.postMessage({id:-1,code})});
const pool=async(list,f,n=6)=>{const it=list.entries();await Promise.all(Array.from({length:n},async()=>{for(const[i,x]of it)await f(x,i)}))};
const data=async p=>{const t=await(await fetch(`/${p}/`,{cache:'no-store'})).text(),m=t.match(/runner\('t1',(\[.*?\])\);\n/s)||t.match(/runner\('t1',(\[.*\])\)/);return(0,eval)(m[1])};
const pages=async()=>[...new Set([...(await(await fetch('/jsgame/',{cache:'no-store'})).text()).matchAll(/href="\.\.\/(js\w+)\//g)].map(m=>m[1]))].filter(p=>!/check|dict|^jsgame$/.test(p));
const JT=window.JT={run,data,pages,
 async programs(){const L=[];for(const p of await pages())(await data(p)).forEach((x,i)=>L.push({p,i,...x}));const bad=[],info=[];
  await pool(L,async x=>{const r=await run(x.code,[`up(120);JSON.stringify([cmd('f')?1:0,(()=>{let n=0;for(const t of 'factrl')n+=cmd(t)?1:0;return n})()])`,`for(const k of ['LEFT','RIGHT','UP','DOWN','SPACE','A','D']){F(1/60,[['kd',k]]);up(20);F(1/60,[['ku',k]])}for(let i=0;i<40;i++){click(i*15,i*10);move(600-i*15,i*10);up(3)}up(2100);1`]);if(r.err)bad.push([x.p,x.i+1,x.name,r.err]);else if(/function draw/.test(x.code)&&!JSON.parse(r.out[0])[1])bad.push([x.p,x.i+1,'그린 것 없음'])});return{n:L.length,bad}},
 async checks(){const L=[],bad=[];let n=0;for(const no of'12345'){const qs=(await(await fetch(`/src/checks/js${no}.txt`,{cache:'no-store'})).text()).replace(/\r/g,'').trim().split('\n---\n');qs.forEach((b,i)=>L.push([no,i+1,b]))}
  const go=async(c,T)=>{const s=T?T.split(' ;; '):['out()'];const r=await run(c,s,6000);return r.err?'오류 '+r.err:r.out.at(-1)};
  await pool(L,async([no,i,b])=>{const ls=b.split('\n'),t=ls[0][0],m={};ls.slice(1).filter(l=>l.startsWith('> ')).forEach(l=>{const k=l.indexOf(': ');m[l.slice(2,k)]=l.slice(k+2)});const c=ls.slice(1).filter(l=>!l.startsWith('> ')).join('\n'),T=m.test,o=(m.out||'').replaceAll('\\n','\n'),B=x=>bad.push([no,i,t,x]);
   if(t==='f'){if(c.split('____').length!==2)B('빈칸 수');if(!T&&!m.out)B('점검 없음');for(const a of m.ans.split(' ;; ')){n++;const v=await go(c.replace('____',()=>a),T);if(T?v!==true:v!==o)B([a,v])}}
   else if(t==='o'){n++;const v=await go(c,T);if(String(v)!==m.ans)B([m.ans,v])}
   else if(t==='e'){const[k,fix]=m.ans.split(' ;; '),l=c.split('\n');if(!T)B('점검 없음');const v0=await go(c,T);if(v0===true)B('틀린 코드인데 맞음');l[k-1]=l[k-1].match(/^ */)[0]+fix;n+=2;const v=await go(l.join('\n'),T);if(v!==true)B([fix,v])}
   else{const k=+m.ans;if(!(k>=1&&k<=m.opt.split(' ;; ').length))B('답 번호')}});return{문제:L.length,돌린것:n,bad}},
 async play(maze){const G=async k=>(await data('jsgame'+k)).at(-1).code,R=[];const S=(k,q)=>G(k).then(c=>run(c,q,60000)).then(r=>R.push([k,r.err||'',...r.out]));
  await Promise.all([S(1,[`const av=()=>{const b=bomb,a=apple;return J.steer(basket,!(b.y>200&&Math.abs(b.x-a.x)<80)?a.x:a.x<300?a.x+150:a.x-150)};J.until(()=>state==='end',av);'시간 끝 '+[score,life,timeLeft]`,`F(1/60,J.sp);'다시 '+[state,score,life,timeLeft]`,`J.held.clear();J.until(()=>state==='end',()=>J.steer(basket,bomb.x));'하트 0 '+[life,timeLeft]`]),
   S(2,[`globalThis.hit=i=>i%9?[]:[['md',mole.x,mole.y,'LEFT']];J.until(()=>timeLeft===0,hit);globalThis.s0=score;for(let i=0;i<90;i++)F(1/60,hit(i));'끝 '+[s0,score,wait]`,`F(1/60,J.sp);'다시 '+[score,timeLeft]`,`J.until(()=>timeLeft===0,hit);'둘째 판 '+score`]),
   S(3,[`J.until(()=>state==='end'||score>=25,()=>dino.bottom>=320&&cactus.left-dino.right>0&&cactus.left-dino.right<speed*9?J.sp:[]);'넘기 '+[score,speed]`,`J.until(()=>state==='end');'끝 '+[state,dino.image]`,`F(1/60,J.sp);up(30);'다시 '+[state,score,dino.image]`]),
   ...[1,2,3].map(()=>S(4,[`let off=0,most=0,runs=0;const t=J.until(()=>state!=='play',i=>{if(i%50===0)off=random.randint(-44,44);runs=ball.left<0||ball.right>600?runs+1:0;most=Math.max(most,runs);return[['mm',Math.max(0,Math.min(599,ball.centerx+off)),380]]},20000);[state,bricks.length,'초',Math.round(t/60),'벽에 낀',most].join(' ')`,`F(1/60,[['md',300,200,'LEFT']]);'다시 '+[state,bricks.length]`,`J.until(()=>state==='end',()=>[['mm',ball.x>300?0:599,380]]);'놓치면 '+state`])),
   S(5,[`J.until(()=>score>=40||life===0,i=>{const u=ufos.reduce((a,b)=>!a||b.y>a.y?b:a,null);return[...(u?J.steer(ship,u.x):[]),...(i%15?[]:J.sp)]});'막기 '+[score,life]`,`J.until(()=>life===0);'끝 '+life`,`F(1/60,J.sp);up(120);'다시 '+[life,score,ufos.length]`]),
   S(6,[`const turn=[[]];for(const a of ${JSON.stringify(maze)})a?turn.at(-1).push(a):turn.push([]);let at=[-1,null,0];const t=J.until(()=>win,()=>{const s=ghostColumn+'/'+ghostDir;if(s!==at[1])at=[at[0]+1,s,0];at[2]++;return at[2]===10&&at[0]<turn.length?turn[at[0]].flatMap(k=>[['kd',k],['ku',k]]):[]},1500);'탈출 '+[win,t&&Math.round(t/60),steps]`])]);return R.sort((a,b)=>a[0]-b[0])}};
})();
// 진짜 실행 단추로 모두 그려 보기: JT.sweep()을 부르고 JT.at, JT.bad를 본다. 마지막 예제의 화면은 JT.SH에 모인다
JT.sweep=async(only,shots=true)=>{let L=[];for(const p of await JT.pages())if(!only||only.includes(p))(await JT.data(p)).forEach((x,i,a)=>L.push({p,i,last:i===a.length-1,...x}));
 const el=document.getElementById('t1'),cv=el.querySelector('canvas'),g=cv.getContext('2d'),fr=()=>new Promise(r=>{requestAnimationFrame(r);setTimeout(r,200)});Object.assign(JT,{at:0,bad:[],SH:[],ND:[],n:L.length});
 for(const x of L){el.set(x.code);el.querySelector('.go').click();const t0=performance.now(),draws=/(function|def) draw/.test(x.code);let ok=false;
  while(performance.now()-t0<3000){await fr();if(el.querySelector('.er').textContent)break;if(el.querySelector('.go').textContent!=='다시 실행하기')continue;if(!draws){ok=!!el.querySelector('.po').textContent;if(ok)break;continue}const d=g.getImageData(0,0,cv.width,cv.height).data,s=new Set();for(let i=0;i<d.length;i+=404)s.add(d[i]*65536+d[i+1]*256+d[i+2]);if(s.size>1){ok=true;break}}
  if(!ok||el.querySelector('.er').textContent)JT.bad.push([x.p,x.i+1,x.name,el.querySelector('.er').textContent.slice(0,80)]);if(!draws)JT.ND.push(x.p+(x.i+1));
  if(shots&&x.last&&draws){const t1=performance.now();while(performance.now()-t1<1800)await fr();JT.SH.push([x.p+'.png',new Uint8Array(await(await new Promise(r=>cv.toBlob(r))).arrayBuffer())])}JT.at++}
 el.querySelector('.sp').click();JT.done=true};
