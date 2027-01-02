// ===== 진짜 코디니에서 해 보기 (모의고사·준비 수업이 같이 씀) =====
// 서랍 이름·끼울 수 있는 자리·창 이름은 2027-01-02에 aicodiny.com/codex에서 확인
const DR={이벤트:'#8faaff',인공지능:'#b78be8','AI 학습':'#d59ae0',정보블록:'#7cc9dd',흐름:'#8cc4f0',변수:'#7fd1c4',계산:'#93d6a4',오브젝트:'#ffab8a',동작:'#84b4e6'};
const DRW={say:'인공지능',stt:'인공지능',tr:'인공지능',img:'인공지능',wake:'인공지능',icls:'AI 학습',ires:'AI 학습',tcls:'AI 학습',tres:'AI 학습',look:'정보블록',api:'정보블록',cmp:'흐름',nul:'흐름',if:'흐름',while:'흐름',rep:'흐름',set:'변수',get:'변수',str:'변수',join:'변수',inc:'변수',item:'변수',len:'변수',has:'변수',num:'계산',tonum:'계산',math:'계산',mod:'계산',alert:'오브젝트',chat:'오브젝트',sel:'오브젝트',move:'동작'};
const SAY={say:'음성합성(TTS)',stt:'음성 인식(STT)',tr:'번역하기',img:'이미지 삽입하기',wake:'지니야 호출어 감지시 반복 실행',icls:'모델로 이미지 분류하기',ires:'모델의 분류 결과',tcls:'모델로 텍스트 분류하기',tres:'모델의 텍스트 분류 결과',look:'데이터 세트에서 키 값으로 조회',api:'기온 지역 “ ” (지역을 쓰는 “ ” 칸이 있는 것)',cmp:'□ = □',nul:'빈 값(NULL)',if:'만약 / 하기',while:'조건이 참 이라면 반복하기',rep:'10 회 반복',set:'변수를 □로 설정',get:'변수 이름',str:'“ ” 글자',join:'문장 □에 글자 □(을)를 덧붙이기',inc:'문장 □에 글자 □ 포함 여부',item:'목록없음의 □번째 항목',len:'목록없음의 항목수',has:'이 포함되어 있는가?',num:'숫자 0',tonum:'을(를) 숫자로 변환',math:'0 + 0',mod:'0 ÷ 0의 나머지',alert:'알림창에 표시',chat:'채팅창에 전송',sel:'오브젝트 선택',move:'이동방향으로 50 만큼 이동'};
// 어떤 값이 어느 자리에 들어가는가 (진짜 코디니가 밀어내는 것은 여기서도 못 넣음)
const KIND=t=>/^(cmp|has|inc)$/.test(t)?'b':/^(num|math|mod|tonum|len)$/.test(t)?'n':/^(get|nul)$/.test(t)?'*':'s';
const SLOT=(t,k)=>k==='c'||k==='c2'?'b':t==='math'||t==='mod'||(t==='rep'&&k==='n')||(t==='item'&&k==='i')||t==='move'?'n':(t==='look'||t==='api'||t==='tcls')?'s':t==='inc'?'s n':'';
function blankIn(q,id){let r=null;(function w(n){if(!n||typeof n!=='object')return;for(const k in n){const v=n[k];if(v&&v.t==='?'&&v.id===id&&!Array.isArray(n))r=[n,k];w(v)}})(q.prog);return r}
function unfit(par,key,t,other){const k=KIND(t),s=par?SLOT(par.t,key):'';
 if(k!=='*'&&s&&!s.includes(k))return s==='b'?'여기에는 ‘맞나요?’ 하고 물어보는 블록(=, 포함)이 들어가요.':s==='n'?'여기는 숫자 자리예요. 글자는 ‘을(를) 숫자로 변환’에 넣거나 변수에 담아서 써요.':'여기는 글자 자리예요. “ ” 블록이나 변수를 넣어요.';
 if(par&&par.t==='cmp'&&other&&other.t!=='?'&&!other.sd){const o=KIND(other.t);if(k!=='*'&&o!=='*'&&o!==k)return '글자와 숫자는 바로 견줄 수 없어요. 둘 다 숫자이거나 둘 다 글자여야 해요.'}
 return''}
const fitAt=(q,f,path,t)=>{const p=path.split('/'),id=+p[0].slice(1);let par,key;if(p.length===1){const r=blankIn(q,id);if(!r)return'';[par,key]=r}else{par=f[id];for(const k of p.slice(1,-1))par=par[k];key=p[p.length-1]}
 let o=par.t==='cmp'?par[key==='a'?'b':'a']:null;if(o&&o.t==='?')o=f[o.id]||null;return unfit(par,key,t,o)};
function realPanel(q,pic,chat){const used=[];(function w(n){if(!n||typeof n!=='object')return;if(Array.isArray(n)){n.forEach(w);return}if(n.t==='?'){w(q.ans[n.id]);return}if(n.t&&!used.includes(n.t))used.push(n.t);for(const k in n)w(n[k])})(q.prog);
 const js=JSON.stringify(q.prog),els=js.includes('"e":[')&&!js.includes('"c2"');const L=[],wk=used.includes('wake'),hear=used.includes('stt'),T=(h,r)=>`<table>${h}${r.map(x=>`<tr>${x.map(y=>`<td>${y}</td>`).join('')}</tr>`).join('')}</table>`,vs=[];
 (function w(n){if(!n||typeof n!=='object')return;if(n.t==='?'){w(q.ans[n.id]);return}if((n.t==='set'||n.t==='get')&&n.n!=='음성인식결과'&&!vs.includes(n.n))vs.push(n.n);for(const k in n)w(n[k])})(q.prog);
 L.push(`<a class="btn line sm" href="https://aicodiny.com/codex" target="_blank" rel="noopener">코디니 열기</a> 처음부터 놓여 있는 블록은 ‘시작버튼을 클릭했을 때’만 남기고 쓰레기통에 버려요.`);
 if(q.sets||q.models)L.push('<b>먼저 로그인</b>해요. '+(q.sets?'데이터 세트는 로그인해야 만들 수 있어요.':'그래야 만든 AI 모델을 안전하게 저장할 수 있어요.'));
 if(vs.length)L.push(`<b>변수</b> 서랍 → [변수만들기]를 눌러 ${vs.map(v=>`<b>‘${v}’</b>`).join(', ')} 상자를 만들어요. <small>이미 있으면 그대로 써요.</small>`);
 if(JSON.stringify([q.prog,q.ans]).includes('음성인식결과'))L.push('<b>‘음성인식결과’</b> 상자는 처음부터 변수 서랍에 있어요. 새로 만들지 않아도 돼요.');
 for(const k in q.lists||{})L.push(`[속성] 탭 → [리스트 추가] → 리스트 변수명에 <b>${k}</b>, 아래 칸에 ${q.lists[k].map(x=>`<b>${x}</b>`).join(', ')}을 한 줄에 하나씩 쓰고 [저장]을 눌러요.`.replace(/<\/b>을 한/,'</b> 차례로, 한'));
 for(const k in q.sets||{})L.push(`[속성] 탭 → [데이터 세트 추가] → 이름은 <b>${k}</b>, 키와 값은 이렇게 써요. ${T('<tr><th>키</th><th>값</th></tr>',Object.entries(q.sets[k]))}`);
 for(const k in q.models||{})L.push(`[AI 학습] 탭 → [지도학습] → [${q.make==='img'?'이미지':'텍스트'} 분류 학습] → [클래스 추가]로 ${Object.keys(q.models[k].cls).map(x=>`<b>${x}</b>`).join(', ')}를 만들어요. ${q.make==='img'?'사진을':'말을'} 클래스마다 <b>3개 이상</b> 넣고 [학습하기] → 모델 이름 <b>${k}</b> → [모델 저장]`);
 L.push(`블록을 꺼내요. 어느 서랍에 있는지 알려 줄게요.<div class="dwl">${Object.keys(DR).map(d=>[d,used.filter(t=>DRW[t]===d)]).filter(x=>x[1].length).map(([d,t])=>`<p><b style="background:${DR[d]}">${d}</b><span>${t.map(x=>x==='if'&&els?'만약 / 하기 / 아니라면':SAY[x]).join(' · ')}</span></p>`).join('')}</div>${JSON.stringify(q.prog).includes('"c2"')?'<p><b>톱니바퀴 ⚙</b>가 있는 ‘만약 / 하기’를 꺼내요. ⚙를 누르고 ‘다른 경우’와 ‘아니라면’을 끼워 넣어요.</p>':''}`);
 L.push(wk?`▶ 를 누르고 <b>“지니야”</b> 하고 부른 다음${hear?`, ${q.tests.map(x=>`<b>“${x}”</b>`).join(', ')} 중 하나를 말해요. <small>마이크를 [허용]해야 들을 수 있어요.</small>`:q.make==='img'?' 사진을 골라 넣어요.':' 대답을 들어요.'}`:'▶ 를 눌러요.');
 if(q.api)L.push('진짜 날씨가 나오니까 결과는 날마다 달라요.');
 L.push('다 끝나도 <b>‘실행중’ 화면이 그대로</b> 있어요. 고장이 아니에요! 빨간 <b>■</b> 를 눌러 멈춰요.');
 return`<section class="real"><h3>실제 코디니에서 해 봐요</h3><ol>${L.map(x=>`<li>${x}</li>`).join('')}</ol><details><summary>완성된 블록 보기 <small>(정답이 나와요)</small></summary><div class="sc">${prog(q,q.ans,2)}</div><p><b>이렇게 나오면 성공!</b></p>${chat(run(q,q.ans).log)}</details></section>`}
