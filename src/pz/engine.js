// 게임 실행기: 파이썬(Pyodide)이나 자바스크립트를 따로 돌리고, 그리기 명령을 받아 캔버스에 그려요
(()=>{
const PRELUDE={{PRELUDE}},IMGS={{IMGS}},SNDS={{SNDS}},VER='{{VER}}',JS={{JSMODE}};
const HERE=new URL('.',document.currentScript.src).href,BASE=new URL('../pgzero/',HERE).href;
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
// jsDelivr가 막힌 곳에서는 같은 주소에 올려 둔 사본을 써요
const PYS=['https://cdn.jsdelivr.net/pyodide/v0.26.4/full/',new URL('/classroom-ai-tools/pyodide/v0.26.4/',location.href).href];
const WSRC=`let F={},ready;onmessage=async({data:d})=>{if(d.init){ready=(async()=>{let py,er;for(const b of d.init){try{if(typeof loadPyodide!=='function')importScripts(b+'pyodide.js');py=await loadPyodide({indexURL:b});break}catch(e){er=e}}
if(!py)throw er;const out=s=>postMessage({print:s});py.setStdout({batched:out});py.setStderr({batched:out});py.runPython(d.prelude);F.start=py.globals.get('_start');F.frame=py.globals.get('_frame');postMessage({ready:1})})().catch(e=>postMessage({fail:String(e)}));return}
await ready;postMessage({id:d.id,r:d.code!=null?F.start(d.code):F.frame(d.dt,d.ev)})}`;
// 자바스크립트는 실행할 때마다 일꾼을 새로 켜서 앞 게임의 변수가 남지 않게 해요
const JSRC=`${JS?PRELUDE:''};_game.log(s=>postMessage({print:s}));onmessage=({data:d})=>{let r;if(d.code!=null){const u=URL.createObjectURL(new Blob([d.code],{type:'text/javascript'}));_game.line=new RegExp(u.split('/').pop()+':([0-9]+)');r=_game.start(()=>importScripts(u))}else if(d.q!=null){try{r={q:(0,eval)(d.q)}}catch(e){r={err:_game.error(e)}}}else r=_game.frame(d.dt,JSON.parse(d.ev));postMessage({id:d.id,r:JSON.stringify(r)})}`;
let wk=null,ok=false,failed=false,cur=null,id=0;const waits={},subs=new Set();
const tell=()=>subs.forEach(f=>f());
function boot(){if(JS){wk&&wk.terminate();for(const k in waits)delete waits[k];ok=true;failed=false}else if(wk)return;else ok=failed=false;tell();const w=wk=new Worker(URL.createObjectURL(new Blob([JS?JSRC:WSRC],{type:'text/javascript'})));
 w.onmessage=({data:d})=>{if(w!==wk)return;if(d.ready){ok=true;tell()}else if(d.fail){failed=true;wk=null;w.terminate();tell()}else if(d.print!=null)cur&&cur.print(d.print);else if(waits[d.id]){const f=waits[d.id];delete waits[d.id];f(JSON.parse(d.r))}};
 if(!JS)w.postMessage({init:PYS,prelude:PRELUDE})}
// 5초 안에 대답이 없으면 끝나지 않는 반복이에요. 파이썬을 끄고 새로 켜요
function ask(m,f,ms=5000){const i=++id;const t=setTimeout(()=>{if(!waits[i])return;delete waits[i];wk&&wk.terminate();wk=null;boot();f({err:{type:'Timeout',msg:''}})},ms);waits[i]=r=>{clearTimeout(t);f(r)};wk.postMessage({...m,id:i})}
const whenReady=()=>new Promise(r=>{if(ok)return r(true);boot();if(ok)return r(true);const f=()=>{if(ok||failed){subs.delete(f);r(ok)}};subs.add(f)});
// 그림과 소리
const pic={};let pics=null;const loadPics=()=>pics||(pics=Promise.all(Object.keys(IMGS).map(n=>new Promise(r=>{const i=pic[n]=new Image();i.onload=i.onerror=r;i.src=`${BASE}images/${n}.png?v=${VER}`}))));
let AC=null,vol={},live={};const buf={};let mute=false;
async function loadSnd(){try{if(!AC)AC=new (window.AudioContext||window.webkitAudioContext)();AC.resume();if(buf.on)return;buf.on=1;await Promise.all(SNDS.map(async n=>{buf[n]=await AC.decodeAudioData(await(await fetch(`${BASE}sounds/${n}.wav?v=${VER}`)).arrayBuffer())}))}catch(e){}}
function snd([n,w,v]){if(w==='vol'){vol[n]=v;return}if(w==='stop'){try{live[n]&&live[n].stop()}catch(e){}return}if(mute||!AC||!buf[n])return;const s=AC.createBufferSource(),g=AC.createGain();s.buffer=buf[n];g.gain.value=(vol[n]??1)*.6;s.connect(g).connect(AC.destination);s.start();live[n]=s}
{{PAINT}}
{{EASY}}
// 새로 넣은 줄 찾기: 앞 단계 코드와 가장 길게 겹치는 줄을 빼요
function fresh(a,b){a=a.split('\n');b=b.split('\n');const n=a.length,m=b.length,T=Array.from({length:n+1},()=>new Uint16Array(m+1));for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)T[i][j]=a[i]===b[j]?T[i+1][j+1]+1:Math.max(T[i+1][j],T[i][j+1]);
 const s=new Set();for(let i=0,j=0;j<m;){if(i<n&&a[i]===b[j]){i++;j++}else if(i<n&&T[i+1][j]>=T[i][j+1])i++;else{if(b[j].trim())s.add(j);j++}}return s}
// 압축 파일 만들기 (게임 꾸러미)
const CT=Array.from({length:256},(_,n)=>{for(let k=0;k<8;k++)n=n&1?0xEDB88320^n>>>1:n>>>1;return n>>>0});
function zip(fs){const E=new TextEncoder(),out=[],cd=[];let at=0,cl=0;for(const [name,data] of fs){const n=E.encode(name),d=typeof data==='string'?E.encode(data):data;let c=~0;for(const b of d)c=CT[(c^b)&255]^c>>>8;c=~c>>>0;
  const H=(sig,mid)=>{const v=new DataView(new ArrayBuffer(mid?46:30));let o=0;const p=(x,s)=>{s===4?v.setUint32(o,x,true):v.setUint16(o,x,true);o+=s};p(sig,4);if(mid)p(20,2);p(20,2);p(0x800,2);p(0,2);p(0,2);p(0x5b21,2);p(c,4);p(d.length,4);p(d.length,4);p(n.length,2);p(0,2);if(mid){p(0,2);p(0,2);p(0,2);p(0,4);p(at,4)}return new Uint8Array(v.buffer)};
  cd.push(H(0x02014b50,1),n);cl+=46+n.length;out.push(H(0x04034b50,0),n,d);at+=30+n.length+d.length}
 const v=new DataView(new ArrayBuffer(22));v.setUint32(0,0x06054b50,true);v.setUint16(8,fs.length,true);v.setUint16(10,fs.length,true);v.setUint32(12,cl,true);v.setUint32(16,at,true);return new Blob([...out,...cd,v],{type:'application/zip'})}
{{PACK}}
const TAB=JS?'  ':'    ';
// 자바스크립트만: 문법이 틀린 줄 찾기, if 안에 등호를 하나만 쓴 곳 찾기
const where=(code,er)=>new Promise(r=>{const w=new Worker(URL.createObjectURL(new Blob([code],{type:'text/javascript'}))),end=l=>{clearTimeout(t);w.terminate();r({...er,line:l})},t=setTimeout(()=>end(0),1500);w.onerror=e=>{e.preventDefault();end(e.lineno||0)}});
const lint=code=>{const L=code.replace(/\/\*[^]*?\*\//g,s=>s.replace(/[^\n]/g,' ')).split('\n');for(let i=0;i<L.length;i++){const s=L[i].replace(/"[^"]*"|'[^']*'/g,'""').replace(/\/\/.*/,'');const m=s.match(/\b(?:if|while)\s*\((.*)/);if(m&&/[^=!<>]=(?![=>])/.test(m[1].split('{')[0]))return{type:'OneEqual',msg:'',line:i+1}}return null};
const PAD={LEFT:'◀',UP:'▲',DOWN:'▼',RIGHT:'▶',SPACE:'스페이스'};
window.runner=function(at,progs){const el=document.getElementById(at),NS=location.pathname+at;let p=progs[0],on=false,busy=false,last=0,evs=[],down=new Set(),btn=new Set(),mx=0,my=0,mark=0;
 el.className='pz';
 el.innerHTML=(progs.length>1?`<div class="pk" role="group" aria-label="프로그램 고르기">${progs.map((x,i)=>`<button class="btn b" data-k="${i}">${x.name}</button>`).join('')}</div>`:'')+
 `<div class="st"></div><div class="pzg"><div class="pzc"><h4>${JS?'자바스크립트':'파이썬'} 코드 <span>고쳐서 실행해도 돼요</span></h4><div class="ed"><div class="gu" aria-hidden="true"></div><div class="ar"><pre class="bk0" aria-hidden="true"></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" wrap="off" aria-label="${JS?'자바스크립트':'파이썬'} 코드"></textarea></div></div>
 <div class="btns"><button class="btn b rs">처음 코드로</button><button class="btn b cp">코드 복사하기</button><button class="btn b dl">게임 꾸러미 받기</button></div></div>
 <div class="pzs"><h4>게임 화면 <span class="xy"></span></h4><div class="cvb"><canvas width="600" height="400" tabindex="0" aria-label="게임 화면"></canvas><p class="ov"></p></div>
 <div class="btns"><button class="btn go">실행하기</button><button class="btn b sp" disabled>멈추기</button><button class="btn b mu" aria-pressed="false">소리 끄기</button></div><p class="hk"></p><div class="pad"></div><div class="er" role="alert"></div><pre class="po" hidden aria-label="출력한 것"></pre></div></div><div class="tw"></div>`;
 const q=s=>el.querySelector(s),ta=q('textarea'),cv=q('canvas'),g=cv.getContext('2d'),ov=q('.ov');
 const load=k=>{try{return sessionStorage.getItem(NS+k)}catch(e){return null}},keep=(k,v)=>{try{v==null?sessionStorage.removeItem(NS+k):sessionStorage.setItem(NS+k,v)}catch(e){}};
 const look=()=>{const L=ta.value.split('\n'),i=progs.indexOf(p),nw=p.next?fresh(progs[i-1].code,ta.value):new Set();q('.gu').innerHTML=L.map((_,j)=>`<div class="${nw.has(j)?'nw':''}${j===mark-1?' bad':''}">${j+1}</div>`).join('');q('.bk0').innerHTML=L.map((x,j)=>`<span class="${nw.has(j)?'nw':''}${j===mark-1?' bad':''}">${esc(x)||' '}</span>`).join('');ta.style.height='0';ta.style.height=ta.scrollHeight+'px';ta.style.width='0';ta.style.width=Math.max(ta.scrollWidth,q('.ar').clientWidth)+'px'};
 const face=t=>{ov.textContent=t||'';ov.hidden=!t};
 const idle=()=>{if(on)return;face(failed?'파이썬을 불러오지 못했어요. 인터넷을 확인하고 "실행하기"를 다시 눌러요.':ok?'"실행하기"를 누르면 게임이 시작돼요.':wk?'파이썬을 준비하고 있어요. 처음에는 조금 걸려요.':'"실행하기"를 누르면 게임이 시작돼요.')};
 const err=e=>{if(!e){q('.er').innerHTML='';if(mark){mark=0;look()}return}mark=e.line||0;look();q('.er').innerHTML=`<p><b>${e.line?e.line+'번째 줄을 봐요.':'게임이 멈췄어요.'}</b> ${easy(e)}</p>${e.msg?`<p class="raw">${esc(e.type)}: ${esc(e.msg.replace(/^Failed to execute 'importScripts'.*?: /,''))}</p>`:''}`};
 const me={print(s){const o=q('.po');o.hidden=false;o.textContent=(o.textContent+s+'\n').slice(-3000);o.scrollTop=1e6},stop(){on=false;busy=false;down.clear();btn.clear();evs=[];q('.sp').disabled=true;q('.go').textContent='실행하기'}};
 const stop=()=>{me.stop();idle()};
 async function go(){if(cur&&cur!==me)cur.halt();me.stop();cur=me;const my0=me.run=(me.run||0)+1;err();q('.po').hidden=true;q('.po').textContent='';loadSnd();face(JS?'게임을 준비하고 있어요.':'파이썬을 준비하고 있어요. 처음에는 조금 걸려요.');cv.focus({preventScroll:true});
  const good=await whenReady();await loadPics();if(my0!==me.run||cur!==me)return;if(!good)return idle();
  if(JS)boot();const code=ta.value,odd=JS&&lint(code);if(odd){err(odd);return face('오류를 고치고 다시 실행해요.')}
  ask({code},async r=>{if(JS&&r.err&&r.err.type==='SyntaxError'&&!r.err.line)r.err=await where(code,r.err);if(my0!==me.run||cur!==me)return;if(r.err){err(r.err);return face('오류를 고치고 다시 실행해요.')}
   cv.width=r.W;cv.height=r.H;g.fillStyle='#000';g.fillRect(0,0,r.W,r.H);if(!JS&&!r.go)me.print('맨 아래에 pgzrun.go()를 써야 내 컴퓨터에서도 게임이 시작돼요.');
   on=true;evs=[];face('');q('.sp').disabled=false;q('.go').textContent='다시 실행하기';last=performance.now()-17;requestAnimationFrame(tick)})}
 me.halt=()=>{me.run=(me.run||0)+1;stop()};
 function tick(ts){if(!on)return;requestAnimationFrame(tick);if(busy||ts-last<15.5)return;const dt=Math.min(.05,(ts-last)/1000);last=ts;busy=true;const ev=JSON.stringify(evs),r0=me.run;evs=[];
  ask({dt,ev},r=>{busy=false;if(!on||r0!==me.run)return;if(r.c){if(r.W!==cv.width||r.H!==cv.height){cv.width=r.W;cv.height=r.H}paint(g,r.c,pic);r.s.forEach(snd)}if(r.err){me.stop();err(r.err);face('오류가 나서 게임이 멈췄어요.')}})}
 const kd=(k,u='')=>{if(on&&!down.has(k)){down.add(k);evs.push(['kd',k,u])}},ku=k=>{if(down.delete(k)&&on)evs.push(['ku',k])};
 cv.onkeydown=e=>{const k=keyOf(e.code);if(!k||!on||e.ctrlKey&&k!=='LCTRL'||e.metaKey)return;e.preventDefault();kd(k,e.key.length===1?e.key:'')};cv.onkeyup=e=>{const k=keyOf(e.code);if(k)ku(k)};
 cv.onblur=()=>{[...down].forEach(ku);if(on)q('.hk').classList.add('hey')};cv.onfocus=()=>q('.hk').classList.remove('hey');
 const pos=e=>{const b=cv.getBoundingClientRect();return[Math.floor((e.clientX-b.left)*cv.width/b.width),Math.floor((e.clientY-b.top)*cv.height/b.height)]},BN=['LEFT','MIDDLE','RIGHT'];
 cv.onpointerdown=e=>{cv.focus({preventScroll:true});const[x,y]=pos(e),b=BN[e.button]||'LEFT';if(!on)return;try{cv.setPointerCapture(e.pointerId)}catch(_){}if(e.pointerType==='touch'){evs.push(['mm',x,y,x-mx,y-my,[]]);mx=x;my=y}btn.add(b);evs.push(['md',x,y,b])};
 cv.onpointerup=cv.onpointercancel=e=>{const b=BN[e.button]||'LEFT';if(!btn.delete(b)||!on)return;evs.push(['mu',...pos(e),b])};
 cv.onpointermove=e=>{const[x,y]=pos(e);q('.xy').textContent=x>=0&&y>=0&&x<cv.width&&y<cv.height?`마우스 위치 (${x}, ${y})`:'';if(on)evs.push(['mm',x,y,x-mx,y-my,[...btn]]);mx=x;my=y};cv.onpointerleave=()=>q('.xy').textContent='';cv.oncontextmenu=e=>e.preventDefault();
 const pick=x=>{if(cur===me)me.halt();p=x;const i=progs.indexOf(p);ta.value=load(i)??p.code;err();q('.po').hidden=true;q('.st').innerHTML=`<p>${p.say}</p>${p.next?'<p class="hint"><i></i>노란 줄이 이번 단계에서 새로 넣거나 바꾼 줄이에요.</p>':''}`;
  el.querySelectorAll('.pk button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.k===i));q('.hk').textContent=p.keys?'움직이는 방법: '+p.keys:'';
  q('.pad').innerHTML=(p.pad||[]).map(k=>`<button type="button" class="btn b" data-key="${k}" aria-label="${{LEFT:'왼쪽',RIGHT:'오른쪽',UP:'위쪽',DOWN:'아래쪽',SPACE:'스페이스'}[k]} 키">${PAD[k]}</button>`).join('');
  q('.pad').querySelectorAll('button').forEach(b=>{const k=b.dataset.key;b.onpointerdown=e=>{e.preventDefault();try{b.setPointerCapture(e.pointerId)}catch(_){}kd(k)};b.onpointerup=b.onpointercancel=()=>ku(k);b.oncontextmenu=e=>e.preventDefault()});
  q('.tw').innerHTML=p.try.length?`<h4>바꿔 보기</h4><ul>${p.try.map(t=>`<li>${t}</li>`).join('')}</ul>`:'';g.fillStyle='#dff1ff';g.fillRect(0,0,cv.width,cv.height);look();idle()};
 el.querySelectorAll('.pk button').forEach(b=>b.onclick=()=>pick(progs[b.dataset.k]));
 q('.go').onclick=go;q('.sp').onclick=()=>{me.run++;stop()};q('.mu').onclick=()=>{mute=!mute;document.querySelectorAll('.pz .mu').forEach(b=>{b.textContent=mute?'소리 켜기':'소리 끄기';b.setAttribute('aria-pressed',mute)})};
 ta.oninput=()=>{keep(progs.indexOf(p),ta.value===p.code?null:ta.value);mark=0;look()};
 const ins=t=>{if(!document.execCommand('insertText',false,t)){ta.setRangeText(t,ta.selectionStart,ta.selectionEnd,'end');ta.oninput()}};
 ta.onkeydown=e=>{if(e.isComposing)return;if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();go()}else if(e.key==='Tab'&&!e.shiftKey){e.preventDefault();ins(TAB)}else if(e.key==='Escape')q('.go').focus();
  else if(e.key==='Enter'){const l=ta.value.slice(0,ta.selectionStart).split('\n').pop();e.preventDefault();ins('\n'+l.match(/^ */)[0]+((JS?/[{(\[]\s*(\/\/.*)?$/:/:\s*(#.*)?$/).test(l)?TAB:''))}
  else if(e.key==='Backspace'&&ta.selectionStart===ta.selectionEnd){const l=ta.value.slice(0,ta.selectionStart).split('\n').pop();if(l&&!l.trim()&&l.length%TAB.length===0){e.preventDefault();ta.selectionStart-=TAB.length;if(!document.execCommand('delete')){ta.setRangeText('');ta.oninput()}}}};
 q('.rs').onclick=()=>{const i=progs.indexOf(p);if(ta.value!==p.code&&!confirm('고친 코드를 지우고 처음 코드로 돌아갈까요?'))return;keep(i,null);ta.value=p.code;err();look()};
 q('.cp').onclick=async()=>{const b=q('.cp');let y=true;try{await navigator.clipboard.writeText(ta.value)}catch(e){ta.select();y=document.execCommand('copy')}b.textContent=y?'복사했어요!':'직접 선택해서 복사해요';setTimeout(()=>b.textContent='코드 복사하기',2000)};
 q('.dl').onclick=async()=>{const b=q('.dl');try{const a=document.createElement('a');a.href=URL.createObjectURL(await pack(ta.value));a.download='my_game.zip';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),9e3);b.textContent='받았어요!'}catch(e){b.textContent='인터넷을 확인해요'}setTimeout(()=>b.textContent='게임 꾸러미 받기',2500)};
 subs.add(()=>{if(!on&&!q('.er').innerHTML)idle()});
 el.set=code=>{ta.value=code;ta.oninput()};pick(p);addEventListener('resize',look);document.fonts&&document.fonts.ready.then(look);
 new IntersectionObserver((x,o)=>{if(x.some(y=>y.isIntersecting)){o.disconnect();wk||boot();loadPics()}},{rootMargin:'200px'}).observe(el)};
window.PZ={JS,JSRC,zip,pack,IMGS,SNDS,BASE,VER,sound:async n=>{await loadSnd();snd([n,'play'])}};
})();
