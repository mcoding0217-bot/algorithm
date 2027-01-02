const $=s=>document.querySelector(s),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),cl=x=>JSON.parse(JSON.stringify(x));
const KEY='aice-future2';let st={view:'home',set:0,q:0,mode:'',ans:[],end:0,done:false},pick=null,slot=null,out='',timer=0;
// ===== 블록 그리기 =====  path가 있으면 고칠 수 있는 블록
function dd(n,k,path,q){const v=n[k];return path?`<select data-p="${path}" data-k="${k}" aria-label="고르기">${opts(n.t,k,q).map(o=>`<option${o===v?' selected':''}>${esc(o)}</option>`).join('')}</select>`:`<span class="dd">${esc(v)}<i>▾</i></span>`}
function val(n,path,q,f,live){if(n)return blk(n,path,q,f,live);return path?`<button class="hole${slot===path?' on':''}" data-slot="${path}" data-sh="v" aria-label="블록 안 빈 구멍"></button>`:'<span class="hole"></span>'}
function blk(n,path,q,f,live){
 if(n.t==='?'){const x=f[n.id];if(x)return`<span class="fill ${live===2?'good':''}"><b class="no">${NUM[n.id-1]}</b>${blk(x,live===1?'b'+n.id:'',q,f,live)}</span>`;
  const t=`<b class="no">${NUM[n.id-1]}</b> ${live===1?'여기에 끼워요':'이 블록을 바꾸세요'}`;return live===1?`<button class="blank ${n.sh}${slot==='b'+n.id?' on':''}" data-slot="b${n.id}" data-sh="${n.sh}">${t}</button>`:`<span class="blank ${n.sh}">${t}</span>`}
 const C=(k,h)=>`<div class="cb ${k}">${h}</div>`,ro=(l,b)=>`<div class="arm"><em>${l}</em><div class="st">${b.map(x=>blk(x,'',q,f,live)).join('')}</div></div>`,hd=h=>`<div class="hd">${h}</div>`,v=x=>val(x,'',q,f,live);
 if(n.t==='wake')return C('wake',hd('“ <span class="dd">지니야</span> ” 호출어 감지시 반복 실행')+ro('',n.b));
 if(n.t==='if')return C('flow',hd('만약 '+v(n.c))+ro('하기',n.a)+(n.c2?hd('다른 경우 '+v(n.c2))+ro('하기',n.a2):'')+(n.e?ro('아니라면',n.e):''));
 if(n.t==='while')return C('flow',hd('조건이 '+v(n.c)+' 이라면 반복하기')+ro('실행',n.b));
 if(n.t==='rep')return C('flow',hd(v(n.n)+' 회 반복')+ro('하기',n.b));
 const sp=SPEC[n.t],h=sp.slice(2).map(p=>typeof p==='string'?(p[0]==='['?`<span class="dd">${p.slice(1,-1)}<i>▾</i></span>`:`<span>${p}</span>`):p.d?dd(n,p.d,path,q):p.v?val(n[p.v],path&&path+'/'+p.v,q,f,live):path?`<input data-p="${path}" data-k="${p.i}" value="${esc(n[p.i])}" aria-label="${n.t==='num'?'숫자':'글자'} 쓰기" ${n.t==='num'?'inputmode="numeric"':''} size="${Math.max(3,String(n[p.i]).length*1.6|0)}">`:`<span class="tx">${esc(n[p.i])||'&nbsp;'}</span>`).join(' ');
 return`<span class="bk ${sp[0]} ${sp[1]}${n.t==='tr'?' two':''}">${h}${path?`<button class="del" data-del="${path}" aria-label="이 블록 빼기">✕</button>`:''}</span>`}
const prog=(q,f,live)=>`<div class="prog"><span class="bk start s">시작버튼을 클릭했을 때</span>${q.prog.map(n=>blk(n,'',q,f,live)).join('')}</div>`;
const tray=(q,live)=>`<div class="tray">${q.tray.map((n,i)=>live?`<div class="chip${pick===i?' on':''}" data-chip="${i}" role="button" tabindex="0">${blk(n,'',q,{},0)}</div>`:`<div class="chip">${blk(n,'',q,{},0)}</div>`).join('')}</div>`;
// ===== 문제 자료 =====
const pic=(q,x)=>q.pics?q.pics[x]:`<span class="emo">${x}</span>`;
function info(q){let h='';
 for(const k in q.lists||{})h+=`<table><caption>리스트 이름: <b>${k}</b></caption>${q.lists[k].map((x,i)=>`<tr><th>${i+1}</th><td>${x}</td></tr>`).join('')}</table>`;
 for(const k in q.sets||{})h+=`<table><caption>데이터 세트 이름: <b>${k}</b></caption><tr><th>키</th><th>값</th></tr>${Object.entries(q.sets[k]).map(([a,b])=>`<tr><td>${a}</td><td>${b}</td></tr>`).join('')}</table>`;
 for(const k in q.models||{})h+=`<table><caption>AI 모델 이름: <b>${k}</b></caption><tr><th>클래스</th><th>배운 것</th></tr>${Object.entries(q.models[k].cls).map(([a,b])=>`<tr><td><b>${a}</b></td><td>${q.make==='img'?b.map(x=>pic(q,x)).join(' '):b.join(', ')}</td></tr>`).join('')}</table>`;
 if(q.api)h+=`<table><caption>날씨 정보 <small>(연습용으로 만든 값)</small></caption><tr><th>지역</th><th>하늘</th><th>기온</th></tr>${Object.entries(q.api).map(([a,b])=>`<tr><td>${a}</td><td>${b.하늘}</td><td>${b.기온}</td></tr>`).join('')}</table>`;
 return h&&`<div class="info">${h}</div>${q.make?`<p class="make"><b>진짜 시험에서는</b> 이것도 직접 만들어요: ${MAKE[q.make]}</p>`:''}`}
const head=(q,i)=>`<h2 class="qt"><b>${i+1}</b> <span>${q.title} <small>${PT[i]}점</small></span></h2>`;
const conds=q=>q.cond?`<ol class="cond">${q.cond.map(c=>`<li>${c}</li>`).join('')}</ol>`:'';
const who=q=>!q.tests?'':q.make==='img'?'<p class="who">▶ 를 누르면 사진을 <b>컴퓨터가 대신</b> 하나씩 넣어 봐요.</p>':`<p class="who">▶ 를 누르면 <b>컴퓨터가 대신</b> ${q.tests.map(x=>`“${x}”`).join(', ')} 하고 말해 봐요. 마이크는 필요 없어요.</p>`;
const sol=(q,ans)=>`<div class="sol"><h3>정답</h3>${q.mc?`<p class="big">${NUM[q.a]} ${q.mc[q.a]}</p>`:prog(q,q.ans,2)}<h3>쉬운 풀이</h3><ul>${q.ex.map(x=>`<li>${x}</li>`).join('')}</ul></div>`;
// ===== 채점 · 저장 =====
const right=(q,a)=>q.mc?a===q.a:!!a&&same(q,a);
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}};
const Q=()=>EXAMS[st.set].qs[st.q];
const hollow=n=>!n||Object.values(n).some(v=>v===null||typeof v==='object'&&hollow(v));
const filled=(q,a)=>q.mc?a!=null:Object.keys(q.ans).every(k=>a&&!hollow(a[k]));
const lack=(q,a)=>{if(q.mc)return'먼저 답을 골라 주세요.';const k=Object.keys(q.ans),e=k.filter(i=>!a[i]).map(i=>NUM[i-1]),h=k.filter(i=>a[i]&&hollow(a[i])).map(i=>NUM[i-1]);return e.length?`빨간 빈칸 ${e.join(', ')}번이 아직 비어 있어요.`:`${h.join(', ')}번에 끼운 블록 안에 하얀 구멍이 남아 있어요. 구멍에도 블록을 넣어 주세요.`};
function go(v){Object.assign(st,v);pick=slot=null;out='';save();draw();scrollTo(0,st.view==='home'?0:$('#app').offsetTop)}
const busy=()=>st.mode&&!st.done&&st.ans.some((a,i)=>a!=null&&(typeof a==='number'||Object.keys(a).length));
// 지우기 전에 한 번 더 물어봄. 처음 누르면 글자가 바뀌고 false
const sure=(t,word,msg)=>{if(t.dataset.sure)return true;t.dataset.sure=1;t.textContent=word;t.classList.add('ask');toast(msg);return false};
function begin(set,mode){go({view:'test',set,mode,q:0,ans:EXAMS[set].qs.map(q=>q.mc?null:{}),done:false,end:mode==='exam'?Date.now()+36e5:0})}
// ===== 화면 =====
function home(){return`<section class="hero"><h1>에이스 퓨처 2급<br>모의고사</h1><p>빈칸에 블록을 끼워 넣고, 진짜로 실행해 봐요!</p>
 <ul class="facts"><li><b>8문제</b>고르기 1 + 블록 7</li><li><b>60분</b>시험 시간</li><li><b>60점</b>이상이면 합격</li></ul></section>
 ${st.view==='home'&&st.ans.length&&!st.done&&st.mode?`<div class="again"><button class="btn wide" data-a="resume">풀던 ${EXAMS[st.set].name} 이어서 하기 <small>(${st.mode==='exam'?'시험':'연습'} ${st.q+1}번${st.mode==='exam'?', 시간은 계속 가고 있어요':''})</small></button><button class="btn line" data-a="restart">↺ 처음부터 다시 시작하기</button></div>`:''}
 <div class="sets">${EXAMS.map((e,i)=>`<section class="card" style="--c:${e.c}"><h2>${e.name}<small>${e.sub}</small></h2><p>${e.qs.map(q=>q.kind).slice(1).join(', ')}</p><button class="btn" data-a="prac" data-i="${i}">연습하기</button><button class="btn line" data-a="exam" data-i="${i}">시험 보기 (60분)</button></section>`).join('')}</div>
 <section class="how"><h2>이렇게 풀어요</h2><ol><li>아래에 있는 <b>주어진 블록</b>을 눌러요.</li><li>빨간 <b>빈칸</b>을 누르면 쏙 들어가요. 끌어다 놓아도 돼요.</li><li>블록 안의 <b>▼ 이름</b>과 <b>숫자</b>, <b>글자</b>도 알맞게 바꿔요.</li><li><b>실행해 보기</b>로 잘 되는지 확인해요.</li></ol></section>
 <section class="ideas"><h2>시험 전에 꼭 기억할 10가지</h2><div>${IDEAS.map(([t,d,b])=>`<article><h3>${t}</h3><p>${d}</p><div class="sc">${blk(b,'',{},{},0)}</div></article>`).join('')}</div></section>
 <p class="note">공식 시험의 문제 수·시간·배점표에 맞춰 새로 만든 연습 문제예요. 진짜 시험 문제와는 달라요. 문제마다의 점수는 연습용으로 나눈 거예요.</p>`}
function test(){const e=EXAMS[st.set],q=Q(),a=st.ans[st.q],ex=st.mode==='exam',show=st.done;
 const nav=e.qs.map((x,i)=>`<button data-go="${i}" class="${i===st.q?'on ':''}${show?(right(x,st.ans[i])?'ok':'no'):filled(x,st.ans[i])?'did':''}" aria-label="${i+1}번 문제">${i+1}</button>`).join('');
 const main=q.mc?`<div class="mc">${q.mc.map((m,i)=>`<button data-mc="${i}" class="${a===i?'on':''}${show?(i===q.a?' ok':a===i?' no':''):''}" ${show?'disabled':''}><b>${NUM[i]}</b><span>${m}</span></button>`).join('')}</div>`
  :`<div class="work"><div class="sc">${prog(q,a,show?0:1)}</div></div>${show?'':`<h3 class="tt">주어진 블록 <small>여러 번 써도 돼요</small></h3>${tray(q,1)}`}`;
 return`<div class="bar"><button class="btn line sm" data-a="home">처음으로</button><b>${e.name} ${show?'다시 보기':ex?'시험':'연습'}</b>${ex&&!show?'<span id="clock"></span>':''}<button class="btn line sm" data-a="restart">↺ 처음부터 다시 시작하기</button></div><nav>${nav}</nav>
 <article class="q"><p class="kind">${q.kind}</p>${head(q,st.q)}<div class="${q.mc?'':'two-col'}">${q.mc?'':`<div>${conds(q)}${info(q)}${show?'':who(q)}</div>`}<div>${main}
 <div class="acts">${q.mc||show?'':'<button class="btn" data-a="run">▶ 실행해 보기</button><button class="btn line" data-a="clear">모두 빼기</button>'}${ex||show?'':'<button class="btn green" data-a="check">정답 확인</button><button class="btn line" data-a="hint">힌트</button><button class="btn line" data-a="sol">풀이 보기</button>'}${!q.mc&&(show||!ex)?'<button class="btn code" data-a="real">🖥️ 실제 코디니에서 해 보기</button>':''}</div><div id="out" aria-live="polite">${show?`<p class="msg ${right(q,a)?'ok':'no'}">${right(q,a)?'맞았어요!':'아쉬워요. 풀이를 보고 다시 해 봐요.'}</p>`+(out||sol(q)):out}</div></div></div>
 <div class="acts end"><button class="btn line" data-go="${st.q-1}" ${st.q?'':'disabled'}>이전 문제</button>${st.q<7?`<button class="btn" data-go="${st.q+1}">다음 문제</button>`:show?'<button class="btn" data-a="result">점수 보기</button>':`<button class="btn green" data-a="${ex?'submit':'finish'}">${ex?'다 풀었어요! 내기':'점수 보기'}</button>`}</div></article>`}
function result(){const e=EXAMS[st.set],ok=e.qs.map((q,i)=>right(q,st.ans[i])),s=ok.reduce((t,o,i)=>t+(o?PT[i]:0),0);
 return`<section class="hero"><h1>${s}점</h1><p>${s===100?'만점이에요! 정말 대단해요!':s>=60?'합격이에요! 잘했어요!':'60점까지 '+(60-s)+'점 남았어요. 틀린 문제를 다시 보면 꼭 할 수 있어요!'}</p></section>
 <div class="res">${e.qs.map((q,i)=>`<button data-go="${i}" class="${ok[i]?'ok':'no'}"><b>${i+1}</b><span>${q.kind}</span><em>${ok[i]?'○ '+PT[i]+'점':'✕ 다시 보기'}</em></button>`).join('')}</div>
 <div class="acts end"><button class="btn line" data-a="home">처음으로</button><button class="btn" data-a="prac" data-i="${st.set}">${e.name} 연습으로 다시 풀기</button><button class="btn green" data-a="restart">↺ 처음부터 다시 시작하기</button></div>`}
function draw(){const y=scrollY;$('#app').innerHTML=st.view==='test'?test():st.view==='result'?result():home();scrollTo(0,y);clearInterval(timer);if(st.view==='test'&&st.mode==='exam'&&!st.done){const t=()=>{const s=Math.max(0,Math.ceil((st.end-Date.now())/1000)),c=$('#clock');if(c){c.textContent=`남은 시간 ${s/60|0}분 ${String(s%60).padStart(2,'0')}초`;c.className=s<300?'hurry':''}if(!s){go({view:'result',done:true,q:0});toast('60분이 다 됐어요! 지금까지 푼 것으로 점수를 매겼어요.')}};timer=setInterval(t,1000);t()}}
const chatLog=(q,log)=>`<div class="chat">${lines(q,log)}</div>`;
const lines=(q,log)=>log.slice(0,60).map(l=>`<p class="${l.w}">${l.w==='al'?'<small>알림창</small>':l.l&&l.l!=='한국어'?`<small>${l.l} 음성</small>`:''}${l.w==='pic'?pic(q,l.x):esc(l.w==='me'&&q.pics&&q.pics[l.x]?'':l.x)||'(아무 말도 없어요)'}</p>`).join('');
function runView(q,a){const r=run(q,a);return`<div class="chat"><h3>실행 결과</h3>${lines(q,r.log)}${r.err?`<p class="er">멈췄어요! ${r.err}</p>`:''}</div>`}
// ===== 블록 끼우기 =====
function place(path,i){const q=Q(),f=st.ans[st.q],n=cl(q.tray[i]),sh=SPEC[n.t][1],b=$(`[data-slot="${path}"]`);
 if(!b)return;if(b.dataset.sh!==sh){toast(sh==='s'?'이 블록은 위아래로 끼우는 블록이에요. 줄이 비어 있는 빈칸에 넣어요.':'이 빈칸에는 위아래로 끼우는 블록(설정, 말하기 등)이 들어가요.');return}
 if(sh==='v'){const m=fitAt(q,f,path,n.t);if(m){toast(m);return}}
 const p=path.split('/'),id=p[0].slice(1);if(p.length===1)f[id]=n;else{let o=f[id];for(const k of p.slice(1,-1))o=o[k];o[p[p.length-1]]=n}pick=slot=null;out='';$('#toast').className='';save();draw()}
function at(path){const p=path.split('/');let o=st.ans[st.q][p[0].slice(1)];for(const k of p.slice(1))o=o[k];return o}
let tt;function toast(m){const t=$('#toast');t.textContent=m;t.className='on';clearTimeout(tt);tt=setTimeout(()=>t.className='',3200)}
document.addEventListener('click',ev=>{const t=ev.target.closest('button,[data-chip]');if(!t)return;const d=t.dataset;
 if(d.del){const p=d.del.split('/'),id=p[0].slice(1);if(p.length===1)delete st.ans[st.q][id];else at(p.slice(0,-1).join('/'))[p[p.length-1]]=null;out='';save();draw();return}
 if(d.slot){if(pick!==null)place(d.slot,pick);else{slot=slot===d.slot?null:d.slot;draw();if(slot)toast('이제 넣고 싶은 블록을 눌러요.')}return}
 if(d.chip!==undefined){if(dragged){dragged=false;return}const i=+d.chip;if(slot)place(slot,i);else{pick=pick===i?null:i;draw();if(pick!==null)toast('이제 빈칸을 눌러요.')}return}
 if(d.mc!==undefined){st.ans[0]=+d.mc;out='';save();draw();return}
 if(d.go!==undefined){go({view:'test',q:+d.go});return}
 const q=st.view==='test'?Q():null,a=q&&st.ans[st.q];
 const set_=h=>{out=h;draw();$('#out').scrollIntoView({block:'nearest',behavior:'smooth'})};
 switch(d.a){
  case'home':go({view:'home'});break;case'resume':go({view:'test'});break;
  case'prac':case'exam':if(busy()&&!sure(t,'새로 시작할래요',`풀던 ${EXAMS[st.set].name} 답이 지워져요. 괜찮으면 한 번 더 눌러요.`))break;begin(+d.i,d.a);break;
  case'restart':if(!st.done&&!sure(t,'네, 다시 시작할래요','지금까지 쓴 답이 모두 지워져요. 괜찮으면 한 번 더 눌러요.'))break;$('#toast').className='';begin(st.set,st.mode);break;
  case'real':set_(realPanel(q,x=>pic(q,x),l=>chatLog(q,l)));break;
  case'run':set_(runView(q,a));break;case'clear':st.ans[st.q]={};out='';pick=slot=null;save();draw();break;
  case'hint':set_(`<div class="hintbox"><h3>힌트</h3><ul>${q.hint.map(h=>`<li>${h}</li>`).join('')}</ul></div>`);break;
  case'sol':set_(sol(q));break;
  case'check':if(!filled(q,a)){set_(`<p class="msg no">${lack(q,a)}</p>`);break}
   set_(right(q,a)?`<p class="msg ok">딩동댕! 맞았어요!</p>${sol(q)}`:`<p class="msg no">조금만 더! ${q.mc?'힌트를 보고 다시 골라 봐요.':'실행 결과를 보고 어디가 이상한지 찾아봐요.'}</p>${q.mc?'':runView(q,a)+`<div class="want"><h3>이렇게 나와야 해요</h3>${chatLog(q,run(q,q.ans).log)}</div>`}`);break;
  case'submit':{const n=EXAMS[st.set].qs.filter((x,i)=>!filled(x,st.ans[i])).length;if(n&&!t.dataset.sure){t.dataset.sure=1;t.textContent='그래도 낼래요';toast(`아직 ${n}문제를 다 채우지 않았어요. 그래도 내려면 한 번 더 눌러요.`);break}go({view:'result',done:true});break}
  case'finish':case'result':go({view:'result',done:true});break}
});
document.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.dataset.chip!==undefined){e.preventDefault();e.target.click()}});
document.addEventListener('change',e=>{const d=e.target.dataset;if(d.p){at(d.p)[d.k]=e.target.value.trim();out='';save();redraw()}});
let held=false,late=false;const redraw=()=>{if(held){late=true;return}setTimeout(draw,30)};
document.addEventListener('pointerdown',()=>{held=true},true);for(const k of['pointerup','pointercancel'])document.addEventListener(k,()=>{held=false;if(late){late=false;setTimeout(draw,30)}},true);
// 끌어다 놓기
let drag=null,dragged=false;
document.addEventListener('pointerdown',e=>{dragged=false;const c=e.target.closest('[data-chip]');if(c&&e.button===0)drag={i:+c.dataset.chip,x:e.clientX,y:e.clientY,c,g:null}});
document.addEventListener('pointermove',e=>{if(!drag)return;if(!drag.g){if(Math.hypot(e.clientX-drag.x,e.clientY-drag.y)<7)return;drag.g=drag.c.cloneNode(true);drag.g.classList.add('ghost');document.body.append(drag.g)}drag.g.style.transform=`translate(${e.clientX-24}px,${e.clientY-22}px)`;
 document.querySelectorAll('.over').forEach(x=>x.classList.remove('over'));const s=document.elementFromPoint(e.clientX,e.clientY)?.closest('[data-slot]');if(s)s.classList.add('over')});
const drop=e=>{if(!drag)return;const g=drag.g,i=drag.i;drag=null;if(!g)return;g.remove();dragged=true;setTimeout(()=>dragged=false,50);const s=e.type==='pointerup'&&document.elementFromPoint(e.clientX,e.clientY)?.closest('[data-slot]');if(s)place(s.dataset.slot,i)};
document.addEventListener('pointerup',drop);document.addEventListener('pointercancel',drop);
// ===== 종이용 (주소 끝에 #paper 또는 #answer) =====
function paper(k){document.documentElement.classList.add('paper');const A=k==='answer';
 $('#app').innerHTML=EXAMS.map(e=>`<section class="sheet"><header><h1>에이스 퓨처 2급 모의고사 ${e.name}</h1><p>${A?'정답과 쉬운 풀이':'이름 <u></u> 날짜 <u></u> 점수 <u></u> &nbsp; 시간 60분 · 60점 이상 합격'}</p></header>
 ${A?`<table class="pts"><tr><th>번호</th>${PT.map((p,i)=>`<td>${i+1}번</td>`).join('')}</tr><tr><th>점수</th>${PT.map(p=>`<td>${p}점</td>`).join('')}</tr></table>`:''}
 ${e.qs.map((q,i)=>`<article class="q"><p class="kind">${q.kind}</p>${head(q,i)}${A?sol(q):q.mc?`<div class="mc">${q.mc.map((m,j)=>`<div><b>${NUM[j]}</b><span>${m}</span></div>`).join('')}</div>`:`${conds(q)}${info(q)}${prog(q,{},0)}<h3 class="tt">주어진 블록 <small>여러 번 써도 되고, ▼ 이름과 숫자, 글자는 바꿀 수 있어요</small></h3>${tray(q,0)}<div class="write">${Object.keys(q.ans).map(n=>`<p><b>${NUM[n-1]}</b></p>`).join('')}</div>`}</article>`).join('')}</section>`).join('')}
if(/^#(paper|answer)$/.test(location.hash))paper(location.hash.slice(1));
else{try{const s=JSON.parse(localStorage.getItem(KEY));if(s&&EXAMS[s.set]&&Array.isArray(s.ans))st=s}catch(e){}draw()}
