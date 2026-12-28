// 정렬을 끝까지 해 보며 단계를 모아요. s.at(표시, 설명, {c:비교, m:움직임, p:기준, r:[처음,끝]})이 한 단계예요
function sorting(run,nums){const st=[],s={a:nums.map((v,id)=>({v,id})),dn:[],vars:{},aux:[],tree:null,hold:null,
 swap(i,j){[s.a[i],s.a[j]]=[s.a[j],s.a[i]]},take(i){s.hold=s.a[i];s.a[i]=null},put(i){s.a[i]=s.hold;s.hold=null},shift(i,j){s.a[j]=s.a[i];s.a[i]=null},
 fin(...x){s.dn.push(...x)},range(l,r){return Array.from({length:Math.max(0,r-l+1)},(_,i)=>l+i)},
 at(t,h,o={}){st.push(JSON.parse(JSON.stringify({t,h,o,a:s.a,dn:s.dn,vars:s.vars,aux:s.aux,tree:s.tree,hold:s.hold})))}};
 s.at('in',`숫자 ${nums.length}개를 배열 a에 저장했어요. 이제 작은 수부터 차례대로 줄을 세워요.`);
 run(s,nums.length,i=>s.a[i].v);s.dn=s.range(0,nums.length-1);s.vars={};s.aux=[];s.tree=null;s.hold=null;
 s.at('out',`다 됐어요! 차례대로 출력해요. <b>${s.a.map(x=>x.v).join(' ')}</b>`);return st}
// 배열로 만든 나무(힙): 0번이 꼭대기이고, i번의 아래는 2i+1번과 2i+2번이에요
const heapTree=(a,size,now=[])=>a.slice(0,size).map((x,i)=>{const d=Math.floor(Math.log2(i+1)),w=2**d;return {v:x.v,x:(i+1-w+.5)/w,y:d,up:i?(i-1)>>1:-1,c:now.includes(i)?'#ffd84d':'#fff'}});
function sorter(id,run,opt){const el=$(id),lo=opt.lo||1,hi=opt.hi||99,max=opt.max||10,def=opt.def,q=x=>el.querySelector(x);let st,k=0,tm=null,L='cpp';
 const pre=opt.pre||[['섞인 순서',def],['거꾸로 된 순서',[...def].sort((a,b)=>b-a)],['이미 맞는 순서',[...def].sort((a,b)=>a-b)]];
 el.classList.add('sv');el.innerHTML=`<div class="pk" role="group" aria-label="숫자 고르기">${pre.map((p,i)=>`<button class="btn b" type="button" aria-pressed="${!i}">${p[0]}</button>`).join('')}</div>
 <div class="st" aria-live="polite"></div><div class="btns"><button class="btn pl">저절로 보기</button><button class="btn pv">이전</button><button class="btn nx">다음</button><button class="btn b fs">처음부터</button></div>
 <div class="tr"><div class="code"><div class="btns lang" role="group" aria-label="언어 고르기" style="margin-top:0"><button class="btn b" type="button" data-l="cpp">C++</button><button class="btn b" type="button" data-l="py">파이썬</button></div><pre tabindex="0"><code></code></pre><div class="btns"><button class="btn b cp">코드 복사하기</button></div></div>
 <div><div class="bars" role="img"></div><div class="ix" aria-hidden="true"></div><p class="key"><span style="--k:#ffd84d">보는 중</span><span style="--k:#ff9d7a">움직였어요</span><span style="--k:#7fd19a">자리가 정해졌어요</span>${opt.pivot?`<span style="--k:#c9a7ff">${opt.pivot}</span>`:''}</p><div class="xt"></div><div class="ax vr"></div></div></div>
 <form class="own"><label><span>내 숫자로 해 보기: ${lo}부터 ${hi}까지의 수를 ${opt.ns?opt.ns.join('개나 ')+'개':`2개부터 ${max}개까지`} 띄어 써요.</span><input autocomplete="off" inputmode="text"></label><button class="btn">이 숫자로 보기</button></form><p class="err" role="alert"></p>`;
 const draw=()=>{const s=st[k],n=s.a.length,w=100/n,o=s.o,top=Math.max(...st[0].a.map(x=>x.v)),B=q('.bars'),old=new Map([...B.children].map(e=>[e.dataset.i,e]));
  s.a.forEach((x,i)=>{if(!x)return;let e=old.get(''+x.id);if(!e){e=document.createElement('div');e.dataset.i=x.id;e.innerHTML='<b></b><i></i>';e.firstChild.textContent=x.v;e.lastChild.style.height=22+158*x.v/top+'px';B.append(e)}old.delete(''+x.id);
   e.style.width=w+'%';e.style.left=i*w+'%';const has=z=>(z||[]).includes(i);e.className=(has(o.m)?'m':has(o.p)?'p':has(o.c)?'c':s.dn.includes(i)?'d':'')+(o.r&&(i<o.r[0]||i>o.r[1])?' off':'')});
  old.forEach(e=>e.remove());B.setAttribute('aria-label','배열 a: '+s.a.map(x=>x?x.v:'빈칸').join(', '));q('.ix').innerHTML=s.a.map((_,i)=>`<span style="left:${i*w}%;width:${w}%">${i}</span>`).join('');
  q('.st').innerHTML=`<p><b>${k+1} / ${st.length}</b></p><p>${s.h}</p>`;q('.pv').disabled=q('.fs').disabled=!k;q('.nx').disabled=k===st.length-1;
  let h=s.hold?`<div class="ax"><p>${opt.hand||'손에 든 수'}</p><div class="rw"><span class="now">${s.hold.v}</span></div></div>`:'';
  s.aux.forEach(r=>{h+=`<div class="ax"><p>${r.name}</p>`+(r.boxes?`<div class="boxes">${r.boxes.map((b,i)=>`<div class="${r.now===i?'now':''}"><small>${r.label?r.label(i):b.l??i}</small>${b.v.map(x=>`<b>${x}</b>`).join('')}</div>`).join('')}</div>`:`<div class="rw">${r.cells.map(c=>`<span class="${c.c||''}">${c.v}${c.l!=null?`<small>${c.l}</small>`:''}</span>`).join('')||'<span class="no">비어 있어요</span>'}</div>`)+'</div>'});
  if(s.tree){const D=Math.max(...s.tree.map(t=>t.y),0),X=t=>20+480*t.x,Y=t=>28+t.y*62;h+=`<svg class="tree" viewBox="0 0 520 ${D*62+58}" role="img" aria-label="나무 모양으로 그린 수">${s.tree.map(t=>t.up<0?'':`<path d="M${X(t)} ${Y(t)}L${X(s.tree[t.up])} ${Y(s.tree[t.up])}" stroke="#9fbccd" stroke-width="4"/>`).join('')}${s.tree.map(t=>`<circle cx="${X(t)}" cy="${Y(t)}" r="22" fill="${t.c}" stroke="#1c2b3a" stroke-width="3"/><text x="${X(t)}" y="${Y(t)+7}" text-anchor="middle" font-size="20" font-weight="700" fill="#1c2b3a">${t.v}</text>`).join('')}</svg>`}
  q('.xt').innerHTML=h;const V=Object.entries(s.vars);q('.vr').innerHTML=V.length?`<p>변수</p><div class="vars">${V.map(([a,v])=>`<span>${a} = <b>${v}</b></span>`).join('')}</div>`:'';line()};
 const line=()=>{const i=CODE[L].at[st[k].t],P=q('pre');el.querySelectorAll('.ln').forEach((x,j)=>x.classList.toggle('on',i===j));const e=el.querySelectorAll('.ln')[i];if(e)P.scrollTop=e.offsetTop-P.offsetTop-P.clientHeight/2};
 const lang=(l,save)=>{L=l;q('pre code').innerHTML=CODE[l].html;document.querySelectorAll('[data-l]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l));document.querySelectorAll('.onlycpp,.onlypy').forEach(e=>e.hidden=!e.classList.contains('only'+l));if(save)try{localStorage.setItem('lang',l)}catch(e){}if(st)line()};
 const stop=()=>{clearInterval(tm);tm=null;q('.pl').textContent='저절로 보기'},load=a=>{stop();st=sorting(run,a);k=0;q('.bars').innerHTML='';q('.own input').value=a.join(' ');q('.err').textContent='';draw()};
 q('.pl').onclick=()=>{if(tm)return stop();if(k===st.length-1)k=0;draw();q('.pl').textContent='멈추기';tm=setInterval(()=>{if(k<st.length-1)k++;draw();if(k===st.length-1)stop()},1300)};
 q('.pv').onclick=()=>{stop();k--;draw()};q('.nx').onclick=()=>{stop();k++;draw()};q('.fs').onclick=()=>{stop();k=0;draw()};
 const P=[...el.querySelectorAll('.pk button')];P.forEach((b,i)=>b.onclick=()=>{P.forEach(x=>x.setAttribute('aria-pressed',x===b));load(pre[i][1])});
 q('.own').onsubmit=e=>{e.preventDefault();const t=q('.own input').value.trim().split(/[\s,]+/),ok=t.every(v=>/^\d{1,3}$/.test(v)&&+v>=lo&&+v<=hi)&&(opt.ns?opt.ns.includes(t.length):t.length>1&&t.length<=max);if(!ok){q('.err').textContent=`${lo}부터 ${hi}까지의 수를 ${opt.ns?opt.ns.join('개나 ')+'개':`2개부터 ${max}개까지`} 써 주세요.`;return}P.forEach(x=>x.setAttribute('aria-pressed',false));load(t.map(Number))};
 document.querySelectorAll('[data-l]').forEach(b=>b.onclick=()=>lang(b.dataset.l,1));
 q('.cp').onclick=async()=>{const b=q('.cp'),t=[...el.querySelectorAll('.ln')].map(x=>x.textContent).join('\n')+'\n';let ok=true;try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();ok=document.execCommand('copy');a.remove()}b.textContent=ok?'복사했어요!':'직접 선택해 주세요';setTimeout(()=>b.textContent='코드 복사하기',2000)};
 let l0='cpp';try{if(localStorage.getItem('lang')==='py')l0='py'}catch(e){}load(def);lang(l0)}
