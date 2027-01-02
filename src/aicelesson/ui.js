const $=s=>document.querySelector(s),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),cl=x=>JSON.parse(JSON.stringify(x));
const KEY='aice-lesson2';let st={view:'home',l:0,s:0,ans:{},ok:{},fin:{},qz:{},tr:{},snd:true},pick=null,slot=null,open='',out=null,help=false,playing=0,card=0;
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}};
const les=()=>L[st.l],steps=l=>[...[['배우기','cards']],...(l.tour?[['화면 구경','tour']]:[]),...(l.train?[['AI 가르치기','train']]:[]),...l.ms.map((m,i)=>[i?'미션 '+i:'따라 하기','m'+i]),['퀴즈','quiz'],['진짜 코디니','real']];
const cur=()=>steps(les())[st.s][1],mi=()=>{const c=st.view==='les'?cur():'';return c[0]==='m'?+c.slice(1):-1},Q=()=>les().ms[mi()],mk=()=>st.l+'-'+mi(),F=()=>st.ans[mk()]||(st.ans[mk()]={});
// ===== 로로 =====
const robo=(c='')=>`<svg class="robo ${c}" viewBox="0 0 120 130" role="img" aria-label="로봇 로로"><path d="M60 22V8" stroke="#5b8def" stroke-width="5"/><circle cx="60" cy="8" r="7" fill="#ffc933"/><rect x="16" y="22" width="88" height="62" rx="26" fill="#7db4ff"/><rect x="27" y="34" width="66" height="38" rx="18" fill="#fff"/><g class="eyes" fill="#26324b"><circle cx="46" cy="50" r="6"/><circle cx="74" cy="50" r="6"/></g><path class="mouth" d="M50 60q10 8 20 0" fill="none" stroke="#e2557b" stroke-width="4" stroke-linecap="round"/><circle cx="35" cy="61" r="4.5" fill="#ffc0cf"/><circle cx="85" cy="61" r="4.5" fill="#ffc0cf"/><rect x="34" y="86" width="52" height="30" rx="13" fill="#a8ceff"/><path d="M34 96q-16 2-15 16M86 96q16 2 15 16" stroke="#7db4ff" stroke-width="9" fill="none" stroke-linecap="round"/><rect x="40" y="114" width="14" height="13" rx="5" fill="#5b8def"/><rect x="66" y="114" width="14" height="13" rx="5" fill="#5b8def"/></svg>`;
// ===== 블록 그리기 =====
function dd(n,k,path,q){const v=n[k],o=opts(n.t,k,q);return path?`<select data-p="${path}" data-k="${k}" aria-label="고르기" class="${hot('set',path,k)}">${o.map(x=>`<option${x===v?' selected':''}>${esc(x)}</option>`).join('')}</select>`:`<span class="dd">${esc(v||o[0]||'변수')}<i>▾</i></span>`}
function val(n,path,q,f,live){if(n){const h=blk(n,path,q,f,live);return path&&n.sd?`<span class="sdw ${hot('slot',path)}${slot===path?' on':''}" data-slot="${path}" data-sh="v">${h}</span>`:h}return path?`<button class="hole${slot===path?' on':''} ${hot('slot',path)}" data-slot="${path}" data-sh="v" aria-label="블록 안 빈 구멍"></button>`:'<span class="hole"></span>'}
function blk(n,path,q,f,live){
 if(n.t==='?'){const x=f[n.id];if(x)return`<span class="fill ${live===2?'good':''}"><b class="no">${NUM[n.id-1]}</b>${blk(x,live===1?'b'+n.id:'',q,f,live)}</span>`;
  const t=`<b class="no">${NUM[n.id-1]}</b> ${live===1?'여기에 끼워요':'빈칸'}`;return live===1?`<button class="blank ${n.sh}${slot==='b'+n.id?' on':''} ${hot('slot','b'+n.id)}" data-slot="b${n.id}" data-sh="${n.sh}">${t}</button>`:`<span class="blank ${n.sh}">${t}</span>`}
 const C=(k,h)=>`<div class="cb ${k}">${h}</div>`,ro=(l,b)=>`<div class="arm"><em>${l}</em><div class="st">${b.map(x=>blk(x,'',q,f,live)).join('')}</div></div>`,hd=h=>`<div class="hd">${h}</div>`,v=x=>val(x,'',q,f,live);
 if(n.t==='wake')return C('wake',hd('“ <span class="dd">지니야</span> ” 호출어 감지시 반복 실행')+ro('',n.b));
 if(n.t==='if')return C('flow',hd('만약 '+v(n.c))+ro('하기',n.a)+(n.e?ro('아니라면',n.e):''));
 if(n.t==='while')return C('flow',hd('조건이 '+v(n.c)+' 이라면 반복하기')+ro('실행',n.b));
 if(n.t==='rep')return C('flow',hd(v(n.n)+' 회 반복')+ro('하기',n.b));
 const sp=SPEC[n.t],h=sp.slice(2).map(p=>typeof p==='string'?(p[0]==='['?`<span class="dd">${p.slice(1,-1)}<i>▾</i></span>`:`<span>${p}</span>`):p.d?dd(n,p.d,path,q):p.v?val(n[p.v],path&&path+'/'+p.v,q,f,live):path?`<input data-p="${path}" data-k="${p.i}" class="${hot('set',path,p.i)}" value="${esc(n[p.i])}" aria-label="${n.t==='num'?'숫자':'글자'} 쓰기" ${n.t==='num'?'inputmode="numeric"':''} size="${Math.max(3,String(n[p.i]).length*1.7|0)}">`:`<span class="tx">${esc(n[p.i])||'&nbsp;'}</span>`).join(' ');
 return`<span class="bk ${sp[0]} ${sp[1]}${n.t==='tr'?' two':''} ${path?hot('del',path):''}">${h}${path&&!n.sd?`<button class="del" data-del="${path}" aria-label="이 블록 빼기">✕</button>`:''}</span>`}
const prog=(q,f,live)=>`<div class="prog"><span class="bk start s">시작버튼을 클릭했을 때</span>${q.prog.map(n=>blk(n,'',q,f,live)).join('')}</div>`;
// ===== 다음에 할 일 찾기 (반짝이는 길잡이) =====
const J=w=>{const c=String(w).charCodeAt(String(w).length-1);if(c>=48&&c<=57)return'013678'.includes(String.fromCharCode(c));return c>=0xAC00&&c<=0xD7A3&&(c-0xAC00)%28>0},RO=w=>{const s=String(w),c=s.charCodeAt(s.length-1);if(c>=48&&c<=57)return'036'.includes(s.at(-1))?'으로':'로';const b=(c-0xAC00)%28;return c>=0xAC00&&c<=0xD7A3&&b&&b!==8?'으로':'로'};
const NAME={say:'음성합성(TTS)',stt:'음성 인식(STT)',tr:'번역하기',img:'이미지 삽입하기',icls:'모델로 이미지 분류하기',ires:'모델의 분류 결과',tcls:'텍스트 분류하기',tres:'텍스트 분류 결과',look:'데이터 세트에서 조회',api:'기온 지역',cmp:'□ = □',nul:'빈 값(NULL)',set:'□를 □로 설정',get:'변수 이름',str:'“ ” 글자',join:'덧붙이기',inc:'포함 여부',item:'번째 항목',len:'항목수',has:'포함되어 있는가?',num:'숫자 0',tonum:'숫자로 변환',math:'□ + □',mod:'나머지',alert:'알림창에 표시',chat:'채팅창에 전송',move:'이동방향으로 이동'};
function diff(h,w,p){
 if(!h||(h.t!==w.t&&h.sd))return{k:'need',t:w.t,path:p}; if(h.t!==w.t)return{k:'del',path:p};
 for(const x of SPEC[w.t].slice(2)){if(x.d&&h[x.d]!==w[x.d])return{k:'set',path:p,f:x.d,v:w[x.d]};
  if(x.i&&(w.any?!String(h.s).trim():String(h[x.i])!==String(w[x.i])))return{k:'set',path:p,f:x.i,v:w[x.i],inp:1,any:w.any,num:w.t==='num'};
  if(x.v){const r=diff(h[x.v],w[x.v],p+'/'+x.v);if(r)return r}}
 return null}
const todo=(q,f)=>{for(const i in q.ans){const r=diff(f[i],q.ans[i],'b'+i);if(r)return r}return null};
let G_=null; // 지금 반짝일 곳
function guide(q,f){const r=todo(q,f);if(!r)return{h:'다 됐어요! <b>▶ 실행하기</b>를 눌러요.',run:1};
 if(r.k==='need'){const d=PAL[r.t][0],pr=NAME[r.t];
  if(pick===r.t)return{h:'반짝이는 <b>빈 자리</b>를 눌러서 쏙 끼워요.',slot:r.path};
  if(open!==d)return{h:`<b>${d}</b> 서랍을 열어요.`,draw:d};
  return{h:`<b>${pr}</b> 블록을 눌러요.`,chip:r.t}}
 if(r.k==='del')return{h:'이 블록은 여기에 안 맞아요. <b>✕</b>를 눌러서 빼요.',del:r.path};
 return{h:r.any?`하고 싶은 말을 써요. <small>예: ${esc(r.v)}</small>`:r.inp?`${r.num?'숫자를':'“ ” 안을'} <b>${esc(r.v)}</b>${RO(r.v)} 바꿔 써요.`:`▼ 를 눌러 <b>${esc(r.v)}</b>${J(r.v)?'을':'를'} 골라요.`,set:r.path,f:r.f}}
function hot(k,p,f){const g=G_;return g&&(k==='slot'?g.slot===p:k==='del'?g.del===p:g.set===p&&g.f===f)?'hot':''}
// ===== 화면 =====
const top3=(a,b)=>`<div class="bar">${a}<b>${b}</b><button class="btn line sm" data-a="snd" aria-pressed="${st.snd}">${st.snd?'🔊 소리 켜짐':'🔇 소리 꺼짐'}</button></div>`;
function home(){const n=L.filter((l,i)=>st.fin[i]).length,nx=L.findIndex((l,i)=>!st.fin[i]);
 return`<section class="hero"><div>${robo('wave')}</div><div><h1>에이스 퓨처 2급<br>준비 수업</h1><p>코디니가 처음이어도 괜찮아요. 로로와 함께 하나씩 눌러 봐요!</p><button class="btn big" data-l="${nx<0?0:nx}">${n?nx<0?'처음부터 다시 보기':(nx+1)+'번째 수업 이어서 하기':'첫 번째 수업 시작하기'}</button></div></section>
 <h2 class="sec">수업 10개 <small>스티커 ${n}개 모았어요</small>${Object.keys(st.ok).length||n?'<button class="btn line sm" data-a="wipe">↺ 처음부터 다시 시작하기</button>':''}</h2>
 <ol class="path">${L.map((l,i)=>`<li><button class="les" style="--c:${l.c}" data-l="${i}"><span class="em">${l.e}</span><span><b>${i+1}. ${l.n}</b><small>${l.big}</small></span>${st.fin[i]?'<i class="stk" aria-label="스티커 받음">⭐</i>':''}</button></li>`).join('')}</ol>
 <section class="how"><h2>다 배웠나요?</h2><p>이제 모의고사에 도전해요. 여기서 끼운 블록이 그대로 나와요!</p><a class="btn green" href="${MOCK}">모의고사 풀러 가기</a></section>
 <p class="note">에이스(AICE) 퓨처 2급 시험 범위에 맞춰 새로 만든 연습이에요. 날씨와 AI 모델은 연습용으로 미리 만든 값이고, 진짜 코디니에서는 직접 만들어요.</p>`}
function cards(l){const c=l.cards[card];return`<section class="learn"><div class="talk">${robo()}<div class="say"><span class="pic">${c[2]}</span><h2>${c[0]}</h2><p>${c[1]}</p></div></div><div class="dots">${l.cards.map((x,i)=>`<i class="${i===card?'on':''}"></i>`).join('')}</div>
 <div class="acts mid">${card?'<button class="btn line" data-a="cb">앞으로</button>':''}${card<2?'<button class="btn" data-a="cn">다음 이야기</button>':'<button class="btn green" data-a="nx">알겠어요! 해 볼래요</button>'}</div></section>`}
const SPOT=[['run','시작 버튼 ▶','프로그램을 움직이게 하는 단추예요.'],['stage','실행 화면','로로가 움직이는 무대예요.'],['draw','블록 서랍','블록이 종류별로 들어 있어요.'],['work','작업 공간','블록을 끌어다 쌓는 곳이에요.'],['trash','쓰레기통','필요 없는 블록을 버려요.'],['prop','속성 탭','리스트와 데이터 세트를 만드는 곳이에요.'],['shape','모양추가','새 친구나 물건을 무대에 불러와요.'],['stop','멈춤 버튼 ■','움직이는 프로그램을 멈춰요.']];
let sp=0,spm='';
function tour(){const d=sp>=SPOT.length,s=SPOT[sp]||SPOT[0],b=(k,h,c='')=>`<button class="z ${c}" data-z="${k}">${h}</button>`;
 return`<section class="learn"><h2>${d?'화면을 다 알았어요!':`<small>${sp+1} / ${SPOT.length}</small> ‘${s[1]}’${J(s[1].replace(/[^가-힣]/g,''))?'은':'는'} 어디 있을까요?`}</h2><p class="sub">${d?'진짜 코디니도 이렇게 생겼어요.':s[2]+' 그림에서 눌러 봐요.'}</p>
 <div class="mock"><div class="mt"><b>코디니 화면</b><span>새로 만들기</span><span>불러오기</span><span>저장하기</span></div><div class="ml">${b('stage',robo(),'zs')}<div class="mr">${b('stop','■')}${b('run','▶')}</div><div class="mo"><span>모양 · 채팅</span><div>${b('bg','배경추가')}${b('shape','모양추가')}</div></div></div>
 <div class="mw"><div class="tabs"><span class="on">블록</span>${b('ai','AI 학습')}${b('snd','소리')}${b('prop','속성')}</div><div class="mb">${b('draw',DRAW.map(x=>`<span><i style="background:${x[2]}">${x[1]}</i>${x[0]}</span>`).join(''),'zd')}${b('work','<span class="bk start s">시작버튼을 클릭했을 때</span><span class="bk move s">이동방향으로 <span class="tx">50</span> 만큼 이동</span>','zw')}${b('trash','🗑️','zt')}</div></div></div>
 <p class="msg ${spm?spm[0]==='!'?'no':'ok':'calm'}" aria-live="polite">${spm.replace('!','')||'천천히 찾아봐요.'}</p><div class="acts mid">${d?'<button class="btn line" data-a="sp0">한 번 더</button><button class="btn green" data-a="nx">이제 블록을 끼워요</button>':'<button class="btn line" data-a="sphint">어디 있는지 알려 줘요</button>'}</div></section>`}
function train(l){const t=l.train,a=st.tr[st.l]||(st.tr[st.l]={}),i=t.items.findIndex((x,i)=>a[i]==null),d=i<0,
  ask=k=>{let n=[0,0];t.items.forEach((x,j)=>{if(x[1]===k)n[a[j]]++});return n[0]===n[1]?-1:n[1]>n[0]?1:0},res=d?t.test.map(x=>ask(x[1])):[];
 return`<section class="learn"><h2>${d?'로로가 공부를 마쳤어요!':'로로에게 정답을 알려 주세요'}</h2><p class="sub">${d?'처음 보는 것도 알아맞히는지 볼까요?':'이름표를 골라 주면 로로가 하나씩 배워요. 이것이 지도학습이에요.'}</p>
 <div class="boxes">${t.cls.map((c,k)=>`<div><b>${c}</b><p>${t.items.map((x,j)=>a[j]===k?`<span>${x[0]}</span>`:'').join('')||'아직 없어요'}</p></div>`).join('')}</div>
 ${d?`<div class="tests">${t.test.map((x,j)=>`<p><span class="pic">${x[0]}</span> 로로의 답: <b>${res[j]<0?'헷갈려요':t.cls[res[j]]}</b> ${res[j]===x[1]?'⭕ 맞았어요!':'❌ 틀렸어요'}</p>`).join('')}</div><p class="msg ${res.every((r,j)=>r===t.test[j][1])?'ok':'no'}">${res.every((r,j)=>r===t.test[j][1])?'바르게 가르쳐서 바르게 배웠어요!':'이름표를 틀리게 붙이면 로로도 틀리게 배워요. 다시 가르쳐 볼까요?'}</p><div class="acts mid"><button class="btn line" data-a="tr0">다시 가르치기 <small>(일부러 틀려 봐도 재미있어요)</small></button><button class="btn green" data-a="nx">이제 블록으로!</button></div>`
  :`<div class="one"><span class="pic">${t.items[i][0]}</span><p>이것은 무엇일까요? <small>${i+1} / ${t.items.length}</small></p><div class="acts mid">${t.cls.map((c,k)=>`<button class="btn" data-tr="${i}" data-k="${k}">${c}</button>`).join('')}</div></div>`}</section>`}
function info(q){let h='';const T=(c,b)=>h+=`<table><caption>${c}</caption>${b}</table>`;
 for(const k in q.lists||{})T(`리스트 <b>${k}</b>`,q.lists[k].map((x,i)=>`<tr><th>${i+1}</th><td>${x}</td></tr>`).join(''));
 for(const k in q.sets||{})T(`데이터 세트 <b>${k}</b>`,'<tr><th>키</th><th>값</th></tr>'+Object.entries(q.sets[k]).map(([a,b])=>`<tr><td>${a}</td><td>${b}</td></tr>`).join(''));
 for(const k in q.models||{})T(`AI 모델 <b>${k}</b>`,Object.entries(q.models[k].cls).map(([a,b])=>`<tr><th>${a}</th><td class="${q.make==='img'?'emo':''}">${b.join(q.make==='img'?' ':', ')}</td></tr>`).join(''));
 if(q.api)T('날씨 <small>(연습용)</small>','<tr><th>지역</th><th>하늘</th><th>기온</th></tr>'+Object.entries(q.api).map(([a,b])=>`<tr><td>${a}</td><td>${b.하늘}</td><td>${b.기온}</td></tr>`).join(''));
 return h&&`<div class="info">${h}</div>`}
const tmpl=(t,q)=>{const n=cl(PAL[t][2]);if('n'in n&&(t==='set'||t==='get'))n.n=(q.vars||[])[0]||'';return n};
const avail=(d,q)=>Object.keys(PAL).filter(t=>PAL[t][0]===d&&PAL[t][1]<=q.l&&!((t==='set'||t==='get')&&!q.vars)&&!(/^(icls|ires)$/.test(t)&&q.make!=='img')&&!(/^(tcls|tres)$/.test(t)&&q.make!=='txt')&&!(/^(item|len|has)$/.test(t)&&!q.lists)&&!(t==='look'&&!q.sets)&&!(t==='api'&&!q.api)&&!(t==='tr'&&!q.dict));
function mission(){const q=Q(),f=F(),i=mi(),on=!i||help,g=G_=on&&!playing&&!(out&&out.ok)?guide(q,f):null,done=st.ok[mk()],lst=open?avail(open,q):[];
 const h=`<section class="mis"><div class="goal"><div><h2><span class="kind">${i?'미션 '+i:'따라 하기'}</span> ${q.t}</h2><p>${q.go}</p>${!q.tests?'':q.make==='img'?'<p class="who">▶ 를 누르면 사진을 컴퓨터가 대신 넣어 봐요.</p>':`<p class="who">▶ 를 누르면 컴퓨터가 대신 ${q.tests.map(x=>`“${x}”`).join(', ')} 하고 말해 봐요.</p>`}</div>${info(q)}</div>
 ${g?`<div class="guide">${robo('sm')}<p aria-live="polite">${g.h}</p></div>`:out&&out.ok?'':`<div class="guide soft">${robo('sm')}<p>${playing?'움직이고 있어요. 잘 봐요!':q.tip||'스스로 해 봐요!'}</p>${i&&!playing?'<button class="btn line sm" data-a="help">도와줘요!</button>':''}</div>`}
 <div class="lab"><div class="left"><div class="stage" id="stage">${robo('act'+(q.rocket?' rocket':''))}<div class="mark">${'<i></i>'.repeat(5)}</div></div><div class="run"><button class="btn ${g&&g.run?'hot':''}" data-a="run">▶ 실행하기</button>${playing?'<button class="btn line" data-a="stop">■ 멈추기</button>':''}</div><div class="chat" id="chat" aria-live="polite">${out&&out.html||'<p class="em0">여기에 로로의 말이 나와요.</p>'}</div></div>
 <div class="right"><div class="drawers" role="group" aria-label="블록 서랍">${DRAW.map(d=>{const a=avail(d[0],q).length;return`<button data-d="${d[0]}" class="${open===d[0]?'on ':''}${g&&g.draw===d[0]?'hot':''}" ${a?'':'disabled'} style="--c:${d[2]}"><i>${d[1]}</i>${d[0]}</button>`}).join('')}</div>
 <div class="bench"><div class="tray">${lst.length?lst.map(t=>`<div class="chip${pick===t?' on':''}${g&&g.chip===t?' hot':''}" data-chip="${t}" role="button" tabindex="0">${blk(tmpl(t,q),'',q,{},0)}</div>`).join(''):'<p class="em0">서랍을 누르면 블록이 나와요.</p>'}</div>
 <div class="work"><div class="sc">${prog(q,f,1)}</div><button class="btn line sm" data-a="clear">모두 빼기</button></div></div></div></div>
 <div id="end">${out&&out.end||''}${done&&!(out&&out.ok)?'<div class="acts end"><span>이미 성공한 미션이에요 ⭐</span><button class="btn code" data-a="real">🖥️ 실제 코디니에서 해 보기</button><button class="btn" data-a="nx">다음으로</button></div><div id="realbox"></div>':''}</div></section>`;G_=null;return h}
function quiz(l){const a=st.qz[st.l]||(st.qz[st.l]={}),all=l.quiz.every((q,i)=>a[i]===q[2]);
 return`<section class="learn"><h2>깜짝 퀴즈!</h2><p class="sub">틀려도 괜찮아요. 다시 고르면 돼요.</p>${l.quiz.map((q,i)=>`<article class="qz"><h3>${i+1}. ${q[0]}</h3><div>${q[1].map((o,j)=>`<button data-q="${i}" data-o="${j}" class="${a[i]===j?(j===q[2]?'ok':'no'):''}">${o}</button>`).join('')}</div>${a[i]!=null?`<p class="${a[i]===q[2]?'yes':'nope'}">${a[i]===q[2]?'딩동댕! '+q[3]:'조금만 더 생각해 봐요.'}</p>`:''}</article>`).join('')}<div class="acts mid"><button class="btn green" data-a="nx" ${all?'':'disabled'}>${all?'다음으로':'모두 맞히면 열려요'}</button></div></section>`}
function real(l){return`<section class="learn"><h2>진짜 코디니에서 해 봐요</h2><p class="sub">선생님과 함께 컴퓨터로 해 보는 시간이에요.</p><ol class="todo">${l.real.map(x=>`<li>${x}</li>`).join('')}</ol><div class="acts mid"><a class="btn line" href="https://aicodiny.com/codex" target="_blank" rel="noopener">코디니 열기</a><button class="btn green" data-a="fin">${st.fin[st.l]?'수업 마치기':'스티커 받기 ⭐'}</button></div></section>`}
function fin(l){const nx=L[st.l+1];return`<section class="learn finz"><div class="bigst" style="--c:${l.c}">${l.e}<i>⭐</i></div><h2>${st.l+1}번째 수업을 마쳤어요!</h2><p class="sub">“${l.n}” 스티커를 받았어요.</p><div class="acts mid"><button class="btn line" data-a="home">처음 화면</button>${nx?`<button class="btn green" data-l="${st.l+1}">다음 수업: ${nx.n}</button>`:`<a class="btn green" href="${MOCK}">모의고사에 도전하기</a>`}</div></section>`}
function draw(){const l=les(),y=scrollY;let h;
 if(st.view==='home')h=home();else if(st.view==='fin')h=top3('<button class="btn line sm" data-a="home">처음으로</button>',l.n)+fin(l);
 else{const c=cur(),S=steps(l);h=top3('<button class="btn line sm" data-a="home">처음으로</button>',(st.l+1)+'. '+l.n)+`<nav aria-label="수업 차례">${S.map((s,i)=>`<button data-s="${i}" class="${i===st.s?'on ':''}${s[1][0]==='m'&&st.ok[st.l+'-'+s[1].slice(1)]?'did':''}">${s[0]}</button>`).join('')}</nav>`+(c==='cards'?cards(l):c==='tour'?tour():c==='train'?train(l):c==='quiz'?quiz(l):c==='real'?real(l):mission())}
 $('#app').innerHTML=h;scrollTo(0,y);const t=$('.lab .hot');if(t){const r=t.getBoundingClientRect(),g=$('.guide').getBoundingClientRect();if(r.bottom>innerHeight-6||r.top<g.bottom)scrollBy(0,r.bottom>innerHeight-6?r.bottom-innerHeight+30:r.top-g.height-40);t.scrollIntoView({block:'nearest',inline:'nearest'})}}
function go(v){stopPlay();Object.assign(st,v);pick=slot=null;open='';out=null;help=false;card=0;save();draw();scrollTo(0,st.view==='home'?0:$('#app').offsetTop)}
// ===== 실행: 하나씩 보여 주고 소리 내기 =====
const SP=/[?&]fast/.test(location.search)?0:1,wait=ms=>new Promise(r=>setTimeout(r,ms*SP)),LC={한국어:'ko-KR',영어:'en-US',일본어:'ja-JP',중국어:'zh-CN'};
function speak(t,lang,me){return new Promise(r=>{const ms=Math.min(6000,700+t.length*170);if(!st.snd||!SP||!window.speechSynthesis)return setTimeout(r,ms*.8*SP);
 const u=new SpeechSynthesisUtterance(t);u.lang=LC[lang]||'ko-KR';u.pitch=me?1:1.35;u.onend=u.onerror=()=>r();speechSynthesis.speak(u);setTimeout(r,ms+1500)})}
function stopPlay(){playing=0;try{speechSynthesis.cancel()}catch(e){}}
const chatWant=log=>`<div class="chat want">${log.slice(0,14).map(l=>`<p class="${l.w==='mv'?'sys':l.w==='ch'?'ai':l.w==='pic'?'me':l.w}">${l.w==='mv'?'앞으로 '+l.x+'만큼 이동':esc(l.x)}</p>`).join('')}</div>`;
async function play(q,f,mine){stopPlay();const id=playing=Math.random(),r=run(mine?{...q,tests:[mine]}:q,f);out=null;pick=slot=null;draw();const ch=$('#chat'),sg=$('#stage');ch.innerHTML='';let x=0;
 const add=(c,h)=>{ch.insertAdjacentHTML('beforeend',`<p class="${c}">${h}</p>`);ch.scrollTop=1e6};
 for(const l of r.log.slice(0,60)){if(playing!==id)return;const a=sg.querySelector('.act');
  if(l.w==='mv'){x+=+l.x;a.style.setProperty('--x',Math.max(-60,Math.min(300,x))/300);add('sys','앞으로 '+l.x+'만큼 이동');await wait(800)}
  else if(l.w==='ai'){add('ai',(l.l!=='한국어'?`<small>${l.l}</small>`:'')+(esc(l.x)||'(아무 말도 없어요)'));a.classList.add('talking');await speak(l.x,l.l);a.classList.remove('talking');await wait(200)}
  else if(l.w==='al'){add('al','<small>알림창</small>'+esc(l.x));await wait(900)}else if(l.w==='ch'){add('ai','<small>채팅창</small>'+esc(l.x));await wait(900)}
  else if(l.w==='pic'){add('me','<span class="emo">'+l.x+'</span>');await wait(900)}else{add('me',esc(l.x));await wait(900)}}
 if(playing!==id)return;playing=0;const good=!mine&&same(q,f);let end='';
 if(r.err)add('er',r.err);
 if(mine){end=out_ok(q)}
 else if(good){st.ok[mk()]=1;save();end=out_ok(q)}
 else{const w=q.ok?null:run(q,q.ans);end=`<div class="msg no">${r.err?'아직 다 안 됐어요. 괜찮아요, 천천히 해요!':'거의 다 왔어요! 이렇게 나와야 해요.'}</div>${w&&!r.err?chatWant(w.log):''}`}
 out={ok:good||!!mine,html:ch.innerHTML,end};const X=a=>a;draw();const a=$('#stage .act');a.style.transition='none';a.style.setProperty('--x',Math.max(-60,Math.min(300,x))/300);if(good)a.classList.add('joy');
 if(SP)$('#end').scrollIntoView({block:'nearest',behavior:'smooth'})}
const out_ok=q=>`<div class="msg ok">성공! 정말 잘했어요! ⭐</div><p class="why">${q.ex}</p>${q.me?`<form class="mine" data-mine><label>내가 하고 싶은 말도 해 볼까요?<input name="t" maxlength="30" placeholder="${/점수/.test(q.vars[0])?'예: 77':'여기에 써요'}"></label><button class="btn line">말하기</button></form>`:''}<div class="acts end"><button class="btn code" data-a="real">🖥️ 실제 코디니에서 해 보기</button><button class="btn green" data-a="nx">다음으로</button></div><div id="realbox"></div>`;
// ===== 블록 끼우기 =====
const at=p=>{p=p.split('/');let o=F()[p[0].slice(1)];for(const k of p.slice(1))o=o[k];return o},shape=t=>SPEC[t][1];
function put(path,n){const p=path.split('/');if(p.length===1){if(n)F()[p[0].slice(1)]=n;else delete F()[p[0].slice(1)]}else at(p.slice(0,-1).join('/'))[p.at(-1)]=n}
function place(path,t){const b=$(`[data-slot="${path}"]`);if(!b)return;if(b.dataset.sh!==shape(t)){toast(shape(t)==='s'?'이 블록은 한 줄을 차지하는 블록이에요. 줄이 비어 있는 빈칸에 넣어요.':'이 자리에는 한 줄짜리 블록(말하기, 설정, 이동)이 들어가요.');return}
 if(shape(t)==='v'){const m=fitAt(Q(),F(),path,t);if(m){toast(m);return}}
 put(path,tmpl(t,Q()));pick=slot=null;out=null;$('#toast').className='';save();draw()}
let tt;function toast(m){const t=$('#toast');t.textContent=m;t.className='on';clearTimeout(tt);tt=setTimeout(()=>t.className='',3200)}
document.addEventListener('click',ev=>{const t=ev.target.closest('button,[data-chip],[data-slot]');if(!t||t.closest('form'))return;const d=t.dataset;
 if(playing&&(d.del||d.slot||d.chip||d.d))return;
 if(d.del){const p=d.del.split('/');let n=null;if(p.length>1){const par=at(p.slice(0,-1).join('/'));n=cl(PAL[par.t][2][p.at(-1)]||null)}put(d.del,n);out=null;save();draw();return}
 if(d.slot){if(pick)place(d.slot,pick);else if(t.tagName==='BUTTON'){slot=slot===d.slot?null:d.slot;draw();if(slot)toast('이제 서랍에서 넣고 싶은 블록을 눌러요.')}return}
 if(d.chip){if(dragged){dragged=false;return}if(slot)place(slot,d.chip);else{pick=pick===d.chip?null:d.chip;draw();if(pick&&mi()&&!help)toast('이제 빈칸을 눌러요.')}return}
 if(d.d){open=open===d.d?'':d.d;pick=null;draw();return}
 if(d.l!==undefined){go({view:'les',l:+d.l,s:0});return}if(d.s!==undefined){go({s:+d.s});return}
 if(d.q!==undefined){(st.qz[st.l]||(st.qz[st.l]={}))[d.q]=+d.o;save();draw();return}
 if(d.tr!==undefined){st.tr[st.l][d.tr]=+d.k;save();draw();return}
 if(d.z){if(sp>=SPOT.length)return;if(d.z===SPOT[sp][0]){spm='맞아요! '+SPOT[sp][1]+'! '+SPOT[sp][2];sp++}else spm='!거기는 아니에요. 다시 찾아봐요.';draw();return}
 switch(d.a){
  case'home':go({view:'home'});break;
  case'wipe':if(!t.dataset.sure){t.dataset.sure=1;t.textContent='네, 모두 지울래요';t.classList.add('ask');toast('스티커와 만든 것이 모두 지워져요. 괜찮으면 한 번 더 눌러요.');break}$('#toast').className='';Object.assign(st,{l:0,s:0,ans:{},ok:{},fin:{},qz:{},tr:{}});sp=0;spm='';go({view:'home'});break;
  case'real':{const b=$('#realbox');b.innerHTML=b.innerHTML?'':realPanel(Q(),x=>x,chatWant);if(b.innerHTML)b.scrollIntoView({block:'start',behavior:'smooth'});break}case'cn':card++;draw();break;case'cb':card--;draw();break;
  case'nx':go({s:Math.min(st.s+1,steps(les()).length-1)});break;case'fin':st.fin[st.l]=1;go({view:'fin'});break;
  case'snd':st.snd=!st.snd;if(!st.snd)try{speechSynthesis.cancel()}catch(e){}save();if(playing){t.textContent=st.snd?'🔊 소리 켜짐':'🔇 소리 꺼짐'}else draw();break;
  case'help':help=true;draw();break;case'run':play(Q(),F());break;case'stop':stopPlay();out=null;draw();break;
  case'clear':stopPlay();st.ans[mk()]={};out=null;pick=slot=null;save();draw();break;
  case'tr0':st.tr[st.l]={};save();draw();break;case'sp0':sp=0;spm='';draw();break;
  case'sphint':{const z=$(`[data-z="${SPOT[sp][0]}"]`);z.classList.add('hot');z.scrollIntoView({block:'nearest'});break}}
});
document.addEventListener('submit',e=>{e.preventDefault();const v=e.target.t.value.trim();if(v)play(Q(),F(),v)});
document.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.dataset.chip){e.preventDefault();e.target.click()}});
document.addEventListener('change',e=>{const d=e.target.dataset;if(d.p){const n=at(d.p);n[d.k]=e.target.tagName==='SELECT'?e.target.value:n.t==='num'?e.target.value.trim():e.target.value;out=null;save();
 // 바로 다른 단추를 누른 경우에도 그 누름이 사라지지 않게 잠깐 뒤에 다시 그림
 redraw()}});
let held=false,late=false;const later=()=>setTimeout(()=>{if(!playing&&mi()>=0&&!document.querySelector('.ghost'))draw()},30),redraw=()=>{if(held)late=true;else later()};
document.addEventListener('pointerdown',()=>{held=true},true);for(const k of['pointerup','pointercancel'])document.addEventListener(k,()=>{held=false;if(late){late=false;later()}},true);
// 끌어다 놓기
let drag=null,dragged=false;
document.addEventListener('pointerdown',e=>{dragged=false;const c=e.target.closest('[data-chip]');if(c&&e.button===0&&!playing)drag={t:c.dataset.chip,x:e.clientX,y:e.clientY,c,g:null}});
document.addEventListener('pointermove',e=>{if(!drag)return;if(!drag.g){if(Math.hypot(e.clientX-drag.x,e.clientY-drag.y)<7)return;drag.g=drag.c.cloneNode(true);drag.g.classList.add('ghost');document.body.append(drag.g)}drag.g.style.transform=`translate(${e.clientX-24}px,${e.clientY-22}px)`;
 document.querySelectorAll('.over').forEach(x=>x.classList.remove('over'));const s=document.elementFromPoint(e.clientX,e.clientY)?.closest('[data-slot]');if(s)s.classList.add('over')});
const drop=e=>{if(!drag)return;const{g,t}=drag;drag=null;if(!g)return;g.remove();dragged=true;setTimeout(()=>dragged=false,50);const s=e.type==='pointerup'&&document.elementFromPoint(e.clientX,e.clientY)?.closest('[data-slot]');if(s)place(s.dataset.slot,t)};
document.addEventListener('pointerup',drop);document.addEventListener('pointercancel',drop);
if(!window.TEACHER){try{const s=JSON.parse(localStorage.getItem(KEY));if(s&&L[s.l]&&s.ans&&s.tr){st={...st,...s};if(!steps(les())[st.s])st.s=0}}catch(e){}draw()}
