// 직접 조작하는 문제의 틀. 문제마다 g가 종류예요
// cyc: 칸(row, grid)이나 점·선(net)을 누를 때마다 상태가 바뀐다. st는 [글, 색] 목록, val(v)는 {ok, v, m}
// place: 카드를 빈칸에 놓는다. v는 칸마다 놓인 카드 번호(없으면 null)
// act: 누른 차례를 적어 두고 do(s, a)로 되풀이한다. val(s, n)의 n은 누른 횟수. two가 있으면 두 곳을 차례로 누른다
// goal은 max나 min(가장 좋은 답일 때 만점), half는 조건만 맞았을 때 받는 비율. 가장 좋은 값과 정답 모습은 test.mjs가 구해 sol.json에 적는다
const INK='#1c2b3a',PAL=['#fff','#ffd84d','#86d9a0','#74b3ff','#ffb35c'];
const svgnet=(N,f)=>{const X=n=>N.V.find(v=>v[0]===n),W=Math.max(...N.V.map(v=>v[1]))+46,H=Math.max(...N.V.map(v=>v[2]))+42;let s='';
 N.E.forEach(([a,b,w],i)=>{const p=X(a),q=X(b),e=f.e?f.e(i):{},L=Math.hypot(q[1]-p[1],q[2]-p[2]),x2=q[1]-(q[1]-p[1])/L*(N.d?28:0),y2=q[2]-(q[2]-p[2])/L*(N.d?28:0),t=N.at||.5,mx=p[1]+(q[1]-p[1])*t,my=p[2]+(q[2]-p[2])*t;
  s+=`<g${e.a!=null?` data-a="${e.a}" role="button" tabindex="0" aria-pressed="${!!e.on}" aria-label="${a}와 ${b}를 잇는 길${w!=null?' '+w:''}"`:''}>${e.a!=null?`<path d="M${p[1]} ${p[2]}L${q[1]} ${q[2]}" stroke="#fff" stroke-opacity="0" stroke-width="30"/>`:''}<path d="M${p[1]} ${p[2]}L${x2} ${y2}" stroke="${e.c||'#8aa0ae'}" stroke-width="${e.on?10:5}"${N.d?' marker-end="url(#ar)"':''}/>${w!=null?`<rect x="${mx-16}" y="${my-14}" width="32" height="28" rx="9" fill="${e.on?'#ffd84d':'#fff'}" stroke="${INK}" stroke-width="1.5"/><text x="${mx}" y="${my+6}">${w}</text>`:''}</g>`});
 N.V.forEach(([n,x,y,l],i)=>{const e=f.v?f.v(i):{};s+=`<g${e.a!=null?` data-a="${e.a}" role="button" tabindex="0" aria-label="${n} ${e.s||''}"`:''}><circle cx="${x}" cy="${y}" r="24" fill="${e.c||'#fff7d6'}" stroke="${INK}" stroke-width="${e.b||2.5}"/><text x="${x}" y="${y+6}">${e.t!=null?e.t:l!=null?l:n}</text></g>`});
 return `<svg class="kn" style="max-width:${Math.round(W*1.3)}px" viewBox="0 0 ${W} ${H}"><defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#4a6072"/></marker></defs>${s}</svg>`};
const cells=(c,A,f,k='')=>`<div class="gd ${k}" style="grid-template-columns:repeat(${c},minmax(0,58px))">${A.map((x,i)=>{const r=f(x,i);return r[2]!=null?`<button type="button" data-a="${r[2]}" style="background:${r[1]}" aria-label="${(i/c|0)+1}째 줄 ${i%c+1}째 칸 ${r[0]}">${r[0]}</button>`:`<span style="background:${r[1]}">${r[0]}</span>`}).join('')}</div>`;
const tiles=(A,f)=>`<div class="ti">${A.map((x,i)=>{const r=f(x,i);return r[2]!=null?`<button type="button" data-a="${r[2]}" style="background:${r[1]}">${r[0]}</button>`:`<span style="background:${r[1]}">${r[0]}</span>`}).join('')}</div>`;
const num=q=>q.net?(q.net.on==='e'?q.net.E:q.net.V).length:q.mid?q.mid.length-1:(q.row||q.cell).length;
const W={
 cyc:{init:q=>q.z?[...q.z]:Array(num(q)).fill(0),val:(q,v)=>q.val(v),
  html(q,v){const S=q.st||[['','#fff'],['고름','#ffd84d']];
   if(q.net){const on=i=>({a:i,c:S[v[i]][1]==='#fff'?undefined:S[v[i]][1],on:v[i],s:S[v[i]][0]});return svgnet(q.net,q.net.on==='e'?{e:i=>({a:i,on:v[i],c:v[i]?'#1668c7':undefined})}:{v:i=>({...on(i),b:v[i]?4.5:2.5,c:S[v[i]][1]})})}
   if(q.mid)return `<div class="ti cut"><span>${q.mid[0]}</span>${v.map((x,i)=>`<button type="button" class="ct${x?' on':''}" data-a="${i}" aria-pressed="${!!x}" aria-label="${i+1}번째와 ${i+2}번째 사이 ${x?'나눔':'이어짐'}">${x?'✂':'·'}</button><span>${q.mid[i+1]}</span>`).join('')}</div>`;
   if(q.cell)return cells(q.cols,q.cell,(x,i)=>q.fix&&q.fix.includes(i)?[q.show?q.show(x,v[i],i):x,q.fc||'#e3edf3']:[q.show?q.show(x,v[i],i):x,S[v[i]][1],i],q.cls);
   return tiles(q.row,(x,i)=>[`<b>${x}</b><small>${S[v[i]][0]||'&nbsp;'}</small>`,S[v[i]][1],i])},
  hit(q,v,a){const n=[...v];n[a]=(n[a]+1)%(q.st||[0,0]).length;if(q.st&&q.st[n[a]]==null)n[a]=0;return n}},
 place:{init:q=>Array(q.pos.length).fill(null),val:(q,v)=>q.val(v.map(i=>i==null?null:q.cards[i])),
  html(q,v,sel){const W0=Math.max(...q.pos.map(p=>p[0]))+44,H=Math.max(...q.pos.map(p=>p[1]))+(q.lab?62:40);
   return `<svg class="kn" style="max-width:${Math.round(W0*1.25)}px" viewBox="0 0 ${W0} ${H}"><defs><marker id="ar2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#4a6072"/></marker></defs>${(q.lines||[]).map(([a,b])=>{const p=q.pos[a],r=q.pos[b],L=Math.hypot(r[0]-p[0],r[1]-p[1]),k=q.dir?30/L:0;return `<path d="M${p[0]} ${p[1]}L${r[0]-(r[0]-p[0])*k} ${r[1]-(r[1]-p[1])*k}" stroke="#8aa0ae" stroke-width="5"${q.dir?' marker-end="url(#ar2)"':''}/>`}).join('')}${(q.txt||[]).map(([x,y,t])=>`<text x="${x}" y="${y}" font-size="30">${t}</text>`).join('')}${q.pos.map(([x,y],i)=>`<g data-a="s${i}" role="button" tabindex="0" aria-label="${q.lab?q.lab[i]:i+1+'번째'} 칸 ${v[i]==null?'비어 있음':q.cards[v[i]]}"><rect x="${x-25}" y="${y-25}" width="50" height="50" rx="12" fill="${v[i]!=null?'#d9f3df':(q.hot||[]).includes(i)?'#fff3b8':'#fff'}" stroke="${(q.hot||[]).includes(i)?'#e0a100':INK}" stroke-width="${(q.hot||[]).includes(i)?4.5:2.5}"${v[i]==null?' stroke-dasharray="7 5"':''}/><text x="${x}" y="${y+8}" font-size="23">${v[i]==null?'':q.cards[v[i]]}</text></g>${q.lab?`<text x="${x}" y="${y+48}">${q.lab[i]}</text>`:''}`).join('')}</svg><p class="hd">남은 카드</p><div class="ti">${q.cards.map((c,i)=>v.includes(i)?'':`<button type="button" data-a="c${i}" aria-pressed="${sel===i}" style="background:${sel===i?'#ffd84d':'#dcebff'}"><b>${c}</b></button>`).join('')||'<em>모두 놓았어요</em>'}</div>`},
  hit(q,v,a,U){const i=+a.slice(1),n=[...v];if(a[0]==='c'){U.sel=U.sel===i?null:i;return v}if(U.sel!=null){n[i]=U.sel;U.sel=null}else n[i]=null;return n}},
 act:{init:()=>[],run:(q,v)=>v.reduce((s,a)=>q.do(s,a)||s,q.s0),val:(q,v)=>q.val(W.act.run(q,v),v.length),
  html(q,v,sel){const s=W.act.run(q,v),B=q.btn?q.btn(s):[];return q.draw(s,sel)+(B.length?`<div class="btns ab">${B.map(([a,t])=>`<button type="button" class="btn b" data-a="${a}"${q.do(s,a)?'':' disabled'}>${t}</button>`).join('')}</div>`:'')},
  hit(q,v,a,U){if(q.two){if(U.sel==null){U.sel=+a;return v}const p=U.sel;U.sel=null;if(p===+a)return v;a=p+','+a}const s=W.act.run(q,v);if(!q.do(s,a)){U.no=q.no||'지금은 할 수 없어요.';return v}return [...v,a]}}};
const empty=(q,v)=>JSON.stringify(v)===JSON.stringify(W[q.g].init(q));
// 0에서 1까지. best는 sol.json에서 온다
const grade=(q,v)=>{if(v==null)return 0;const r=W[q.g].val(q,v);return !r.ok?0:!q.goal||r.v===q.best?1:q.half||0};
const rule=q=>q.goal?(q.half?`조건에 맞으면 전체 점수의 ${q.half*100}%, ${q.gt||'가장 좋은 답'}이면 100%를 받아요.`:`${q.gt||'가장 좋은 답'}일 때 점수를 받아요.`):'조건에 모두 맞으면 점수를 받아요.';
// 문제를 만들 때 함께 쓰는 도구
const sum=a=>a.reduce((x,y)=>x+y,0),rng=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i),perms=a=>a.length<2?[a]:a.flatMap((x,i)=>perms([...a.slice(0,i),...a.slice(i+1)]).map(p=>[x,...p])),comb=(a,k)=>k?a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(c=>[x,...c])):[[]];
const bfs=(s,ok,nx)=>{let F=[s],n=0;const seen=new Set([JSON.stringify(s)]);while(F.length){if(F.some(ok))return n;n++;F=F.flatMap(nx).filter(y=>{const k=JSON.stringify(y);return !seen.has(k)&&seen.add(k)})}return null};
const joined=(V,E)=>{const seen=new Set([V[0]]);for(let i=0;i<V.length;i++)for(const [a,b] of E)if(seen.has(a)||seen.has(b)){seen.add(a);seen.add(b)}return V.every(v=>seen.has(v))};
const dist=(E,s)=>{const D={[s]:0};for(let i=0;i<20;i++)for(const [a,b,w=1] of E)for(const [x,y] of [[a,b],[b,a]])if(D[x]!=null&&(D[y]==null||D[y]>D[x]+w))D[y]=D[x]+w;return D};
const near=(c,n,i)=>[i%c?i-1:-1,i%c<c-1?i+1:-1,i-c,i+c].filter(j=>j>=0&&j<n);
const sorted=a=>a.every((x,i)=>!i||a[i-1]<x);
const T=(h,...r)=>`<div class="scroll"><table class="tb"><tr>${h.map(x=>`<th>${x}</th>`).join('')}</tr>${r.map(x=>`<tr>${x.map(y=>`<td>${y}</td>`).join('')}</tr>`).join('')}</table></div>`;
const big=s=>`<div class="ti">${String(s).split(' ').map(x=>`<span><b>${x}</b></span>`).join('')}</div>`;
