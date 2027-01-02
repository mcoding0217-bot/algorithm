const $=i=>document.getElementById(i),esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
// 파이썬 켜기: 처음에는 몇 초 걸려서 페이지를 열 때 미리 켜요. 대답이 없으면 멈추고 새로 켜요
let P=null,LINE=Promise.resolve();const note=t=>document.querySelectorAll('.ready').forEach(e=>e.textContent=t);
const boot=()=>P=P||new Promise(ok=>{note('파이썬을 준비하고 있어요. 처음에는 몇 초 걸려요.');const w=new Worker('../pyadv/py.js?v={{VER}}'),no=()=>{w.terminate();P=null;note('파이썬을 켜지 못했어요. 인터넷을 확인하고 실행하기를 다시 눌러 주세요.');ok(null)};w.onerror=e=>{e.preventDefault();no()};w.onmessage=({data:d})=>{if(d.ready){note('파이썬 준비 완료!');ok(w)}else no()};w.postMessage({init:['https://cdn.jsdelivr.net/pyodide/v0.26.4/full/',new URL('/classroom-ai-tools/pyodide/v0.26.4/',location.href).href]})});
async function one(code,inp){const w=await boot();if(!w)return{st:'off',o:''};return new Promise(ok=>{const stop=r=>{w.terminate();P=null;boot();ok(r)},t=setTimeout(()=>stop({st:'slow',o:''}),12000);w.onmessage=({data:r})=>{clearTimeout(t);r.st==='dead'?stop(r):ok(r)};w.onerror=e=>{e.preventDefault();clearTimeout(t);stop({st:'dead',o:''})};w.postMessage({c:code,i:inp})})}
// 한 번에 하나씩 차례대로 실행해요
const py=(c,i='')=>LINE=LINE.then(()=>one(c,i),()=>one(c,i));
const same=(a,b)=>{const f=s=>s.split('\n').map(x=>x.trimEnd()).join('\n').trimEnd();return f(a)===f(b)};
function why(r,code){const l=r.line?code.split('\n')[r.line-1]:'';
 return r.st==='err'?`<p><b>${r.line?r.line+'번째 줄을 봐요.':'프로그램이 멈췄어요.'}</b> ${r.type==='FileNotFoundError'?'그런 이름의 파일이 없어요. 파일 이름을 확인해 보세요.':r.html}</p>${l&&l.trim()?`<p><code>${esc(l.trim())}</code></p>`:''}<p>파이썬이 한 말: <code>${esc(r.type+': '+r.msg)}</code></p>`
 :r.st==='input'?'<p><b>입력이 모자라요.</b> 입력 칸에 한 줄을 더 써 주세요.</p>':r.st==='slow'?'<p><b>너무 오래 걸려서 멈췄어요.</b> 끝나지 않는 반복이 있는지 확인해 보세요.</p>':r.st==='long'?'<p><b>화면에 나오는 것이 너무 많아서 멈췄어요.</b></p>':r.st==='off'?'<p><b>파이썬을 켜지 못했어요.</b> 인터넷을 확인하고 다시 눌러 주세요.</p>':r.st==='dead'?'<p><b>실행기가 멈췄어요.</b> 한 번 더 눌러 주세요.</p>':''}
// 코드 쓰는 칸: Tab은 4칸, Enter는 들여쓰기를 이어 줘요. Esc를 누르면 Tab으로 밖에 나갈 수 있어요
function editor(ta,go){let free=false;const ins=t=>{if(!document.execCommand('insertText',false,t)){ta.setRangeText(t,ta.selectionStart,ta.selectionEnd,'end');ta.oninput&&ta.oninput()}};
 ta.onkeydown=e=>{if(e.isComposing)return;const l=ta.value.slice(0,ta.selectionStart).split('\n').pop();
  if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();go()}
  else if(e.key==='Enter'){e.preventDefault();ins('\n'+l.match(/^ */)[0]+(/:\s*(#.*)?$/.test(l)?'    ':''))}
  else if(e.key==='Tab'&&!free){e.preventDefault();if(e.shiftKey){const s=ta.value.lastIndexOf('\n',ta.selectionStart-1)+1,n=/^ {0,4}/.exec(ta.value.slice(s))[0].length,a=ta.selectionStart;if(n){ta.setSelectionRange(s,s+n);document.execCommand('delete');ta.setSelectionRange(Math.max(s,a-n),Math.max(s,a-n))}}else ins('    ')}
  else if(e.key==='Backspace'&&ta.selectionStart===ta.selectionEnd&&/^( {4})+$/.test(l)){e.preventDefault();ta.setSelectionRange(ta.selectionStart-4,ta.selectionStart);document.execCommand('delete')}
  if(e.key==='Escape')free=true;else if(e.key!=='Tab'&&e.key!=='Shift')free=false}}
function runner(el,code,inp,label){el.innerHTML=`<div class="run"><div><p class="lb">${label}</p><textarea class="cd" spellcheck="false" autocapitalize="off" autocomplete="off" wrap="off" aria-label="파이썬 코드"></textarea><div class="btns"><button class="btn go">실행하기</button><button class="btn b rs">처음 코드로</button></div><p class="ready"></p></div><div><label class="ip"><span class="lb">입력</span><textarea rows="2" spellcheck="false"></textarea></label><p class="lb">화면</p><div class="out" aria-live="polite" tabindex="0"> </div><div class="er" role="alert"></div><div class="fl"></div></div></div>`;
 const q=s=>el.querySelector(s),ta=q('.cd'),ip=q('.ip textarea');const fit=()=>{ta.rows=Math.max(4,ta.value.split('\n').length+1);q('.ip').hidden=!/input|stdin/.test(ta.value)};
 const clear=()=>{q('.out').textContent=' ';q('.er').innerHTML=q('.fl').innerHTML=''};
 const go=async()=>{const c=ta.value;clear();q('.go').disabled=true;q('.out').textContent='실행하고 있어요...';const r=await py(c,ip.value);q('.go').disabled=false;q('.out').textContent=r.o||(r.st==='done'?'(화면에 나온 것이 없어요. print를 썼나요?)':' ');q('.er').innerHTML=why(r,c);q('.fl').innerHTML=Object.entries(r.files||{}).map(([n,t])=>`<p class="lb">만들거나 바꾼 파일: ${esc(n)}</p><pre>${esc(t)||'(빈 파일)'}</pre>`).join('')};
 q('.go').onclick=go;editor(ta,go);ta.oninput=()=>{fit();el.onedit&&el.onedit(ta.value)};
 el.set=(c,i)=>{ta.value=c;ip.value=i;clear();fit()};el.code=()=>ta.value;q('.rs').onclick=()=>{el.reset?el.reset():el.set(code,inp)};el.set(code,inp)}
EX.forEach((x,i)=>runner($('ex'+i),x.c,x.i,'코드를 바꿔서 실행해 봐도 돼요'));
// 명령어 카드: 결과를 가리고 먼저 맞혀 봐요
$('hide').onclick=()=>{const on=$('s1').classList.toggle('guess');$('hide').textContent=on?'결과 모두 보기':'결과 가리고 맞혀 보기';document.querySelectorAll('.res').forEach(e=>{e.classList.remove('open');if(on){e.tabIndex=0;e.setAttribute('role','button')}else{e.removeAttribute('tabindex');e.removeAttribute('role')}})};
document.querySelectorAll('.res').forEach(e=>{e.onclick=()=>e.classList.add('open');e.onkeydown=k=>{if(k.key==='Enter'||k.key===' '){k.preventDefault();e.classList.add('open')}}});
// 문제: 푼 기록(1 맞힘, 2 정답 봄)과 쓰던 코드는 창을 닫을 때까지 남아요
let S={},W={},k=0;try{S=JSON.parse(sessionStorage.getItem(NAME))||{};W=JSON.parse(sessionStorage.getItem(NAME+'w'))||{}}catch(e){}
const save=()=>{try{sessionStorage.setItem(NAME,JSON.stringify(S));sessionStorage.setItem(NAME+'w',JSON.stringify(W))}catch(e){}};
const named=u=>`<code>${esc(/\w\($/.test(u)?u+')':u)}</code>`;
const nm=i=>QS[i].m?'미션':i+1+'번',R=$('qr');runner(R,'','','내 코드');
function board(){const n=QS.filter((q,i)=>S[i]===1).length;$('sc').textContent=n===QS.length?'문제와 미션을 모두 해냈어요! 정말 대단해요!':`${QS.length}개 중 ${n}개를 해냈어요.`;
 [...$('ns').children].forEach((b,i)=>{b.className=S[i]===1?'ok':S[i]===2?'see':'';b.setAttribute('aria-label',nm(i)+(S[i]===1?' 맞힘':S[i]===2?' 정답을 봄':''));if(i===k)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})}
function show(i,move){k=i;const q=QS[i],[a,b]=q.v[0];board();$('qs').classList.toggle('fin',q.m);$('qn').textContent=`${nm(i)}. ${q.t}`;$('qq').innerHTML=q.q+(q.use.length?`<br><small>꼭 쓰기: ${q.use.map(named).join(' ')}</small>`:'');
 $('qi').innerHTML=(a?`<div><p class="lb">입력 예</p><pre>${esc(a)}</pre></div>`:'')+`<div><p class="lb">${a?'출력 예':'나와야 하는 결과'}</p><pre>${esc(b)}</pre></div>`;
 R.reset=()=>{delete W[k];save();R.set(q.s,a)};R.onedit=c=>{W[k]=c;save()};R.set(W[i]??q.s,a);
 $('hb').hidden=$('ab').hidden=$('pb').hidden=true;$('mix').hidden=rows(q).length<3||rows(q).length>20;$('hb').innerHTML=`<p><b>힌트</b> ${q.h}</p>`;$('ab').innerHTML=`<p><b>정답 코드</b> 다르게 써도 결과가 같으면 맞아요.</p><pre><code>${esc(q.a)}</code></pre>`;$('ans').disabled=true;$('fb').hidden=true;$('pv').disabled=!i;$('nx').disabled=i===QS.length-1;
 if(move)$('qs').scrollIntoView({block:'start'})}
$('hint').onclick=()=>{$('hb').hidden=false;$('ans').disabled=false};
// 줄 맞추기: 정답 코드의 줄을 섞어 놓고 차례대로 골라요. 직접 쓰기가 어려울 때의 징검다리예요
const rows=q=>q.a.split('\n').filter(l=>l.trim());
$('mix').onclick=()=>{const L=rows(QS[k]),box=$('pb');let n=0,left=L.map((l,i)=>[l,(i*7+3)%11+i/100]).sort((a,b)=>a[1]-b[1]).map(x=>x[0]);if(left.join()===L.join())left.reverse();box.hidden=false;
 box.innerHTML='<p><b>줄 맞추기</b> <span aria-live="polite"></span></p><pre></pre><div></div>';const [msg,pre,list]=[box.querySelector('span'),box.querySelector('pre'),box.querySelector('div')];msg.textContent='맨 처음에 올 줄부터 눌러요. 앞의 빈칸도 잘 봐요.';
 const draw=()=>{pre.textContent=L.slice(0,n).join('\n');list.innerHTML='';left.forEach((l,i)=>{const b=document.createElement('button');b.type='button';b.textContent=l.trim();b.dataset.l=l;b.style.paddingLeft=`calc(12px + ${l.search(/\S/)}ch)`;b.onclick=()=>{if(l!==L[n]){b.className='x';msg.textContent=/^ +/.test(l)&&!n?'들여쓴 줄은 맨 처음에 올 수 없어요.':'그 줄보다 먼저 올 줄이 있어요. 다시 골라 봐요.';return}n++;left.splice(i,1);msg.textContent=n===L.length?'다 맞췄어요! 이제 위의 "내 코드" 칸에 직접 써 보세요.':'좋아요! 다음 줄은?';draw()};list.append(b)})};draw()};
$('ans').onclick=()=>{$('ab').hidden=false;if(S[k]!==1){S[k]=2;save();board()}};
$('pv').onclick=()=>show(k-1,true);$('nx').onclick=()=>show(k+1,true);
const say=(c,h)=>{$('fb').hidden=false;$('fb').className=c;$('fb').innerHTML=h};
const YAY=['맞았어요!','대단해요!','멋진 코드예요!','바로 그거예요!','파이썬이 기뻐해요!'];
// 결과가 다를 때 어디가 다른지 알려 줘요
function differ(c,o,w){const f=s=>s.trimEnd().split('\n').map(x=>x.trimEnd()),a=f(o),b=f(w);if(!o.trim())return '화면에 나온 것이 없어요. <code>print</code>를 썼나요? 함수를 만들기만 하고 부르지 않은 것은 아닌가요?';
 if(/input\(\s*[rf]?["']/.test(c))return '<code>input</code> 괄호 안에 쓴 글자도 화면에 나와요. 채점할 때는 <code>input()</code>처럼 비워 주세요.';
 if(o.replace(/\s/g,'')===w.replace(/\s/g,''))return '거의 다 됐어요! 글자는 똑같고 <b>띄어쓰기나 줄 바꿈</b>만 달라요.';
 const i=b.findIndex((x,j)=>x!==a[j]);return i<0?`필요한 줄은 다 나왔는데, 그 뒤에 <b>${a.length-b.length}줄이 더</b> 나왔어요.`:a[i]===undefined?`${i}번째 줄까지는 맞아요. <b>그다음 줄이 안 나왔어요.</b>`:`<b>${i+1}번째 줄</b>이 달라요. <code>${esc(b[i])||'(빈 줄)'}</code> 대신 <code>${esc(a[i])||'(빈 줄)'}</code>이 나왔어요.`}
// 채점: 준비한 입력을 모두 넣어 보고 결과를 견줘요
$('mark').onclick=async()=>{const at=k,q=QS[k],c=R.code(),bare=c.replace(/#.*/g,'');if(!c.trim())return say('','<p>코드를 먼저 써 주세요.</p>');
 const tidy=s=>s.replace(/\s/g,'').replace(/'/g,'"'),miss=q.use.filter(u=>!tidy(bare).includes(tidy(u)));if(miss.length)return say('x',`<p><b>아직이에요.</b> 이 문제는 ${miss.map(named).join(' ')} 꼭 써서 풀어요.</p>`);
 $('mark').disabled=true;say('','<p>채점하고 있어요...</p>');let bad=null;
 for(const [i,w] of q.v){const r=await py(c,i);if(r.st!=='done'||!same(r.o,w)){bad=[i,w,r];break}}
 $('mark').disabled=false;if(at!==k)return;
 if(!bad){S[k]=1;save();board();return say('ok',`<div class="ok1"><img src="../pyadv/pai_yay.png" alt=""><p><b>${YAY[at%YAY.length]} 별 하나를 얻었어요 ★</b><br> ${q.v.length>1?`서로 다른 입력 ${q.v.length}개를 모두 통과했어요.`:'결과가 똑같아요.'}</p></div>`)}
 const [i,w,r]=bad;if(r.st==='off')return say('x',why(r,c));
 say('x',`<p><b>아쉬워요.</b> ${r.st==='done'?differ(c,r.o,w):''}</p>${why(r,c)}<div class="io">${i?`<div><p class="lb">이 입력에서</p><pre>${esc(i)}</pre></div>`:''}<div><p class="lb">나와야 하는 것</p><pre>${esc(w)}</pre></div><div><p class="lb">내 결과</p><pre>${esc(r.o)||' '}</pre></div></div>`)};
$('keep').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([R.code()],{type:'text/x-python'}));a.download=NAME+'_'+(QS[k].m?'mission':k+1)+'.py';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)};
QS.forEach((q,i)=>{const b=document.createElement('button');b.type='button';b.textContent=q.m?'미션':i+1;b.onclick=()=>show(i);$('ns').append(b)});
show(Math.max(0,QS.findIndex((q,i)=>S[i]!==1)));boot();
