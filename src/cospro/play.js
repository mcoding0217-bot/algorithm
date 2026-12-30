const $=i=>document.getElementById(i),KEY='{{NAME}}',KIND={{KIND}},IO={{IO}},PY={{PY}}; // IO는 3급. main 함수까지 쓰고, 입력을 받아 출력해요. PY는 파이썬
const HEAD={{HEAD}};
// S는 푼 기록(1은 맞힘, 2는 정답을 봄), C는 쓰던 코드. 새로고침해도 남고, 창을 닫으면 지워져요
// F는 틀린 적이 있는지, N은 제출한 횟수
let S=[],C=[],F=[],N=[],k=0,busy=0;try{S=JSON.parse(sessionStorage.getItem(KEY))||[];[F,N]=JSON.parse(sessionStorage.getItem(KEY+'-try'))||[[],[]];C=JSON.parse(sessionStorage.getItem(KEY+'-code'))||[]}catch(e){}
const save=()=>{try{sessionStorage.setItem(KEY,JSON.stringify(S));sessionStorage.setItem(KEY+'-code',JSON.stringify(C));sessionStorage.setItem(KEY+'-try',JSON.stringify([F,N]))}catch(e){}};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'),tick=s=>esc(s).replace(/`(.*?)`/g,'<code>$1</code>'),first=q=>HEAD+q.s+q.main;
const state=i=>S[i]===1?'ok':S[i]===2?'see':F[i]?'no':'',SAY={ok:'맞힘',see:'정답을 봄',no:'틀림','':'안 풂'};
function board0(){const n=S.filter(x=>x===1).length*100;$('sc').textContent=n===1000?'1000점! 모든 문제를 맞혔어요. 정말 대단해요!':n>=600?`${n}점 / 1000점 · 합격 점수예요!`:`${n}점 / 1000점 · 합격까지 ${600-n}점 남았어요.`;
 $('left').hidden=Q.every((_,i)=>S[i]);
 [...$('ns').children].forEach((b,i)=>{b.className=state(i);b.setAttribute('aria-label',`${i+1}번 ${SAY[state(i)]}`);if(i===k)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})}
const say=(c,h)=>{$('fb').className=c;$('fb').innerHTML=h},open=(b,p,on,t)=>{$(p).hidden=!on;$(b).setAttribute('aria-expanded',on);$(b).textContent=t+(on?' 닫기':' 보기')};
const hint=on=>open('hb','hint',on,'힌트'),sol=on=>open('sb','sol',on,'정답');
let bad=0;function lines(){const n=$('ta').value.split('\n').length;$('ln').innerHTML=Array.from({length:n},(_,i)=>i+1===bad?`<b>${i+1}</b>`:i+1).join('\n')+'\n\n';$('ln').scrollTop=$('ta').scrollTop}
const put=t=>{$('ta').value=t;bad=0;lines()};
function show(i,move){k=i;busy++;const q=Q[i];$('run').disabled=$('go').disabled=false;board0();$('tg').textContent=`${i+1}번 · ${KIND[q.k]} · ${q.t} · 100점`;$('nm').textContent=q.n;$('st').innerHTML=q.q.split('\n').map(t=>`<div>${t}</div>`).join('');
 $('pa').innerHTML=IO?q.ps.map(t=>`<li>${esc(t)}</li>`).join(''):q.ps.map(([n,d])=>`<li><code>${n}</code>: ${esc(d)}</li>`).join('')+(q.lim?`<li>${esc(q.lim)}</li>`:'');$('rt').textContent=q.ret;
 $('ex').innerHTML=q.ex.map(([a,r,w],j)=>`<div class="exb"><b>예제 ${j+1}</b>${IO?`<div class="io"><div>입력<pre>${esc(a)}</pre></div><div>출력<pre>${esc(r)}</pre></div></div>`:`<pre>${esc(a)}\nreturn ${esc(r)}</pre>`}<p>${esc(w)}</p></div>`).join('');
 $('hint').innerHTML=`<h3>힌트</h3><p>${q.h}</p>`;$('sol').innerHTML=`<h3>정답 코드</h3><pre tabindex="0" aria-label="정답 코드">${q.m}</pre><h3>풀이</h3>${q.w.split('|').map(t=>`<p>${t}</p>`).join('')}`;
 put(C[i]||first(q));$('ta').scrollTop=$('ta').scrollLeft=0;hint(false);sol(false);
 say('',S[i]===1?'맞힌 문제예요. 다시 풀어 봐도 돼요.':S[i]===2?'정답을 본 문제라서 맞혀도 점수는 없어요. 그래도 스스로 다시 풀어 봐요.':q.k==='b'?'코드에서 <code>@@@</code>를 모두 찾아 지우고, 그 자리에 알맞은 코드를 써요. 다른 곳은 고치지 않아요.':q.k==='f'?'solution 함수에서 잘못된 <b>한 줄만</b> 찾아 고쳐요. 줄을 더하거나 지우지 않아요.':IO&&PY?'프로그램을 처음부터 써요. <code>input()</code>으로 입력받고 <code>print()</code>로 답만 출력해요. <code>input("입력하세요")</code>처럼 괄호 안에 글을 넣으면 그 글도 출력되어 틀려요.':IO?'<code>main</code> 함수 안쪽을 완성해요. <code>cin</code>으로 입력받고 <code>cout</code>으로 답만 출력해요. "입력하세요" 같은 말을 출력하면 틀려요.':'solution 함수 안쪽을 완성해요. 함수의 이름과 매개변수는 바꾸지 않아요.');
 $('pv').disabled=!i;$('nx').hidden=i===Q.length-1;$('fin2').hidden=i<Q.length-1;if(move){$('card').scrollIntoView({block:'start'});$('nm').focus({preventScroll:true})}}
// 파이썬 실행기: 켜는 데 시간이 걸려서 페이지를 열 때 미리 켜요. 실행은 3초(py.js 안에서 재요), 대답이 없으면 8초에 멈추고 새로 켜요
let P=null;const boot=()=>P=P||new Promise(ok=>{const w=new Worker('../cospro/py.js?v={{VER}}'),no=()=>{w.terminate();P=null;ok(null)};w.onerror=e=>{e.preventDefault();no()};w.onmessage=({data:d})=>d.ready?ok(w):no();w.postMessage({init:['https://cdn.jsdelivr.net/pyodide/v0.26.4/full/',new URL('/classroom-ai-tools/pyodide/v0.26.4/',location.href).href]})});
const pyexec=async code=>{const w=await boot();if(!w)return{st:'dead',o:''};return new Promise(ok=>{const end=r=>{clearTimeout(t);w.onmessage=w.onerror=null;if(r.st==='dead'||r.kill){w.terminate();P=null;boot()}ok(r)},t=setTimeout(()=>end({st:'slow',o:'',kill:1}),8000);w.onmessage=e=>end(e.data);w.onerror=e=>{e.preventDefault();end({st:'dead',o:''})};w.postMessage(typeof code==='string'?{c:code,i:null}:code)})};
if(PY)boot();
// C++ 실행기: 4초 안에 끝나지 않으면 멈추고 새로 켜요
let W=null;const cppexec=code=>new Promise(ok=>{W=W||new Worker('../cospro/engine.js?v={{VER}}');const end=r=>{clearTimeout(t);if(!r.o&&r.st==='slow'||r.st==='dead'){W.terminate();W=null}ok(r)},t=setTimeout(()=>end({st:'slow',o:''}),4000);W.onmessage=e=>end(e.data);W.onerror=e=>{e.preventDefault();end({st:'dead',o:''})};W.postMessage(code)});
// 실행기는 하나라서 차례대로 돌려요. 문제를 옮긴 뒤에 바로 실행해도 앞의 결과와 섞이지 않아요
let line=Promise.resolve();const exec=code=>{const f=()=>(PY?pyexec:cppexec)(code);return line=line.then(f,f)};
function trouble(r){if(r.line){bad=r.line;lines()}const at=r.line?`<b>${r.line}번째 줄</b> `:'';
 if(PY&&r.st==='input')return IO?'<p><code>input()</code>을 주어진 입력의 줄 수보다 많이 썼어요. 한 줄에 여러 값이 있으면 <code>input().split()</code>으로 나누어요.</p>':'<p><code>input()</code>은 쓰지 않아요. 필요한 값은 매개변수로 들어와요.</p>';
 if(r.st==='slow')return `<p>${PY?3:4}초가 지나도 끝나지 않아서 멈췄어요. 반복문이 끝나는 조건을 살펴보세요.</p>`;if(r.st==='long')return '<p>출력이 너무 많아서 멈췄어요. 반복문이 끝나는 조건을 살펴보세요.</p>';
 if(r.st==='input')return '<p><code>cin</code>은 쓰지 않아요. 필요한 값은 매개변수로 들어와요.</p>';if(r.st==='dead')return '<p>실행기를 켜지 못했어요. 인터넷 연결을 확인하고 다시 눌러 보세요.</p>';
 if(r.ph==='unsup')return `<p>${at}이 코드는 이 사이트의 연습용 실행기가 읽지 못해요. 틀렸다는 뜻은 아니에요. 다른 방법으로 써 보거나 Dev-C++에서 실행해 보세요.</p>`;
 return `<p>${at}${r.html||tick(r.ko||'')}</p>`}
// 주석과 글자를 건너뛰며 살펴봐요. 주석은 지우되 줄 번호는 그대로 둬요
const bare=s=>PY?s.replace(/"""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|#[^\n]*/g,t=>t[0]==='#'?'':t):s.replace(/"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|\/\/[^\n]*|\/\*[\s\S]*?\*\//g,t=>t[0]==='/'?t.replace(/[^\n]/g,' '):t);
// main 함수를 빼요. 채점할 때는 채점용 main을 대신 붙여요
// 파이썬은 예제를 실행하는 아래쪽 코드를 빼요. 그 아래에 함수를 더 만들었으면 남겨 둬요
function notail(s){let on=false,keep=true;return s.split('\n').map(l=>{if(l.startsWith('# 예제를 실행해 보는'))on=true;if(/^\S/.test(l))keep=on?/^(def|class|import|from|@)/.test(l):!/^print\(.*\bsolution\(/.test(l);return keep?l:''}).join('\n')}
function nomain(s){if(PY)return notail(s);const b=bare(s).replace(/"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'/g,t=>t[0]+' '.repeat(t.length-2)+t[0]),m=/\b(?:int|void)\s+main\s*\(/.exec(b);if(!m)return s;let i=b.indexOf('{',m.index),d=0;if(i<0)return s.slice(0,m.index);for(;i<b.length;i++){if(b[i]==='{')d++;if(b[i]==='}'&&!--d){i++;break}}return s.slice(0,m.index)+s.slice(m.index,i).replace(/[^\n]/g,' ')+s.slice(i)}
const flat=s=>s.replace(/\s+/g,''),rows=s=>bare(s).split('\n').map(l=>flat(l)&&(PY?/^\s*/.exec(l)[0].replace(/\t/g,'    '):'')+flat(l)).filter(Boolean),all=s=>PY?rows(s).join('\n'):flat(bare(s));
// 시험의 규칙: 빈칸 문제는 빈칸만, 한 줄 고치기는 한 줄만 바꿨는지 봐요
function rule(q,code){const mine=IO?code:nomain(code);if(/@@@/.test(mine))return `<p>빈칸 <code>@@@</code>가 ${mine.split('@@@').length-1}개 남아 있어요. 모두 채운 다음 제출해요.</p>`;if(IO){if(!PY&&!/\bmain\s*\(/.test(bare(mine)))return '<p><code>main</code> 함수가 없어요. 지웠는지 확인해 보세요.</p>'}else if(!/\bsolution\s*\(/.test(bare(mine)))return '<p><code>solution</code> 함수가 없어요. 함수의 이름을 바꾸거나 지웠는지 확인해 보세요.</p>';
 if(q.k==='b'){const re=all(HEAD+q.s).split('@@@').map(x=>x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join(PY?'[^\\n]*?':'[\\s\\S]*?');if(!new RegExp('^'+re+'$').test(all(mine)))return '<p>빈칸이 아닌 곳이 바뀌었어요. 빈칸 자리만 채워야 해요. 어디가 바뀌었는지 모르겠으면 <b>처음 코드로</b>를 눌러 다시 시작해요.</p>'}
 if(q.k==='f'){const a=rows(HEAD+q.s),b=rows(mine),n=a.filter((x,i)=>x!==b[i]).length;if(a.length!==b.length)return '<p>줄의 수가 달라졌어요. 줄을 더하거나 지우지 말고 한 줄의 내용만 고쳐야 해요.</p>';if(!n)return '<p>아직 고친 곳이 없어요. 잘못된 한 줄을 찾아 고쳐 보세요.</p>';if(n>1)return `<p>${n}줄이 바뀌었어요. 한 줄만 고쳐야 해요.</p>`}
 return ''}
const trim=s=>IO?s.replace(/[ \t]+$/gm,'').trim():s.trim();
const test=(q,code,d)=>IO?{c:code,i:d}:PY?{c:nomain(code),i:null,call:`solution(${d})`,w:q.v[q.d.indexOf(d)]}:nomain(code)+'\nint main() { '+d+' '+q.show+' return 0; }\n';
const WAIT=PY?'처음 한 번은 파이썬을 준비하느라 조금 걸려요. ':'';async function task(f){const id=++busy;$('run').disabled=$('go').disabled=true;bad=0;lines();try{await f(()=>id!==busy)}finally{if(id===busy)$('run').disabled=$('go').disabled=false}}
$('run').onclick=()=>task(async gone=>{const code=$('ta').value,n=code.split('@@@').length-1;if(n)return say('x',`<h3>아직 실행할 수 없어요</h3><p>빈칸 <code>@@@</code>가 ${n}개 남아 있어요.</p>`);say('',WAIT+'실행하는 중이에요...');if(IO)return tryio(code,gone);const r=await exec(code);if(gone())return;const o=r.o?`<pre>${esc(r.o.trimEnd())}</pre>`:'';
 if(r.st==='done')say('',`<h3>실행 결과</h3>${o||'<p>화면에 나온 것이 없어요.</p>'}<p>예제의 return 값과 같은지 견주어 보고 제출해요.</p>`);else say('x','<h3>실행하다가 멈췄어요</h3>'+o+trouble(r))});
// 3급: 예제의 입력을 하나씩 넣어 보고, 나와야 할 답과 나란히 보여 줘요
async function tryio(code,gone){let h='',c='';for(const [i,[a,w]] of Q[k].ex.entries()){const r=await exec({c:code,i:a});if(gone())return;const o=r.o.trimEnd(),ok=r.st==='done'&&trim(r.o)===w;
  if(r.st!=='done')c='x';h+=r.ph==='compile'||r.ph==='unsup'||r.st==='dead'?`<h3>실행하지 못했어요</h3>${trouble(r)}`:`<h3>예제 ${i+1} ${ok?'결과가 같아요':'결과가 달라요'}</h3><div class="io"><div>나와야 할 출력<pre>${esc(w)}</pre></div><div>내 출력<pre class="my">${esc(o||'(없음)')}</pre></div></div>${r.st==='done'?'':trouble(r)}`;if(r.st!=='done')break}
 say(c,h+(c?'':'<p>예제의 결과가 같으면 제출해요.</p>'))}
$('go').onclick=()=>task(async gone=>{const q=Q[k],code=$('ta').value,no=rule(q,code);if(no)return say('x','<h3>아직 채점할 수 없어요</h3>'+no);say('',WAIT+'채점하는 중이에요...');const R=[];
 for(let i=0;i<q.d.length;i++){const r=await exec(test(q,code,q.d[i]));if(gone())return;r.ok=r.st==='done'&&trim(r.o)===q.v[i];R.push(r);if(r.ph==='compile'||r.ph==='unsup'||r.st==='dead'||r.st==='slow')break}
 const f=R.find(r=>!r.ok);if(!f||f.ph!=='unsup'&&f.st!=='dead')N[k]=(N[k]||0)+1;if(f&&f.ph!=='unsup'&&f.st!=='dead'){F[k]=1;save();board0()}if(!f){if(!S[k])S[k]=1;save();board0();say('ok',`<h3>${S[k]===2?'모두 맞았어요!':'정답이에요! 100점'}</h3><p>채점 자료 ${R.length}개를 모두 통과했어요.${S[k]===2?' 정답을 본 문제라서 점수는 더하지 않아요.':''} 풀이도 읽어 봐요.</p>`);hint(false);sol(true);if(S.filter(x=>x===1).length===Q.length)finish();return}
 if(f.ph==='compile'||f.ph==='unsup'||f.st==='dead')return say('x','<h3>채점하지 못했어요</h3>'+trouble(f));
 const i=R.indexOf(f),li=R.map((r,j)=>`<li${r.ok?'':' class="n"'}>${j+1}번 ${r.ok?'통과':'실패'}</li>`).join('');
 say('x',`<h3>아쉬워요. 채점 자료 ${q.d.length}개 가운데 ${R.filter(r=>r.ok).length}개를 통과했어요</h3><ul class="tc">${li}</ul>`+(i<q.ex.length?`<p>예제 ${i+1}에서 틀렸어요.</p>`:'<p>예제에 없는 값에서 틀렸어요. 가장 작은 값이나 값이 하나뿐일 때도 생각해 보세요.</p>')+(f.st==='done'?i<q.ex.length?`<pre>바른 답: ${esc(q.v[i])}\n내 답: ${esc(f.o.trim()||'(없음)')}</pre>${PY&&!IO&&f.o==='None'?'<p><code>None</code>은 돌려준 값이 없다는 뜻이에요. <code>return</code>을 썼는지 확인해 보세요.</p>':''}`:'':trouble(f)))});
$('rs').onclick=()=>{if($('ta').value!==first(Q[k])&&!confirm('지금까지 쓴 코드를 지우고 처음 코드로 돌아갈까요?'))return;busy++;$('run').disabled=$('go').disabled=false;C[k]=null;save();put(first(Q[k]));say('','처음 코드로 돌아왔어요.')};
const ta=$('ta');let out=false;ta.oninput=()=>{bad=0;C[k]=ta.value;save();lines()};ta.onscroll=()=>{$('ln').scrollTop=ta.scrollTop};ta.onblur=()=>{out=false};
const type=t=>{if(!document.execCommand('insertText',false,t)){ta.setRangeText(t,ta.selectionStart,ta.selectionEnd,'end');ta.oninput()}};
ta.onkeydown=e=>{if(e.isComposing)return;if(e.key==='Escape'){out=true;return}
 if(e.key==='Tab'&&!out&&!e.ctrlKey&&!e.altKey){e.preventDefault();const a=ta.selectionStart,s=ta.value,l=s.lastIndexOf('\n',a-1)+1;if(e.shiftKey){const n=/^ {0,4}/.exec(s.slice(l))[0].length;if(n){ta.setSelectionRange(l,l+n);document.execCommand('delete');ta.setSelectionRange(Math.max(l,a-n),Math.max(l,a-n))}}else type('    ')}
 else if(e.key==='Enter'&&!e.ctrlKey){e.preventDefault();const a=ta.selectionStart,s=ta.value,l=s.lastIndexOf('\n',a-1)+1,b=s.slice(l,a);type('\n'+/^ */.exec(b)[0]+((PY?/:\s*(#.*)?$/:/\{\s*$/).test(b)?'    ':''))}
 else if(PY&&e.key==='Backspace'&&!e.ctrlKey&&ta.selectionStart===ta.selectionEnd){const a=ta.selectionStart,b=ta.value.slice(ta.value.lastIndexOf('\n',a-1)+1,a);if(/^ {2,}$/.test(b)){e.preventDefault();ta.setSelectionRange(a-((b.length-1)%4+1),a);document.execCommand('delete')}}
 else if(!PY&&e.key==='}'&&ta.selectionStart===ta.selectionEnd){const a=ta.selectionStart,l=ta.value.lastIndexOf('\n',a-1)+1;if(/^ {4,}$/.test(ta.value.slice(l,a))){e.preventDefault();ta.setSelectionRange(a-4,a);type('}')}}
 if(e.key!=='Tab'&&e.key!=='Shift')out=false};
$('hb').onclick=()=>hint($('hint').hidden);$('sb').onclick=()=>{const on=$('sol').hidden;if(on&&!S[k]){if(!confirm('정답을 보면 이 문제는 점수를 받을 수 없어요. 정답을 볼까요?'))return;S[k]=2;save();board0()}sol(on)};
$('pv').onclick=()=>show(k-1,true);$('nx').onclick=()=>show(k+1,true);
$('left').onclick=()=>{for(let d=1;d<=Q.length;d++){const j=(k+d)%Q.length;if(!S[j])return show(j,true)}};
$('again').onclick=()=>{if(!S.some(Boolean)&&!C.some(Boolean)||confirm('푼 기록과 쓴 코드를 지우고 처음부터 다시 풀까요?')){S=[];C=[];F=[];N=[];save();show(0,true)}};
Q.forEach((q,i)=>{const b=document.createElement('button');b.type='button';b.textContent=i+1;b.onclick=()=>show(i,true);$('ns').append(b)});
show(Math.max(0,Q.findIndex((q,i)=>!S[i])));
