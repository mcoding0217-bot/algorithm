// 파이게임 제로 실행기: 파이썬(Pyodide)을 따로 돌리고, 그리기 명령을 받아 캔버스에 그려요
(()=>{
const PRELUDE={{PRELUDE}},IMGS={{IMGS}},SNDS={{SNDS}},VER='{{VER}}';
const BASE=new URL('.',document.currentScript.src).href;
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
// jsDelivr가 막힌 곳에서는 같은 주소에 올려 둔 사본을 써요
const PYS=['https://cdn.jsdelivr.net/pyodide/v0.26.4/full/',new URL('/classroom-ai-tools/pyodide/v0.26.4/',location.href).href];
const WSRC=`let F={},ready;onmessage=async({data:d})=>{if(d.init){ready=(async()=>{let py,er;for(const b of d.init){try{if(typeof loadPyodide!=='function')importScripts(b+'pyodide.js');py=await loadPyodide({indexURL:b});break}catch(e){er=e}}
if(!py)throw er;const out=s=>postMessage({print:s});py.setStdout({batched:out});py.setStderr({batched:out});py.runPython(d.prelude);F.start=py.globals.get('_start');F.frame=py.globals.get('_frame');postMessage({ready:1})})().catch(e=>postMessage({fail:String(e)}));return}
await ready;postMessage({id:d.id,r:d.code!=null?F.start(d.code):F.frame(d.dt,d.ev)})}`;
let wk=null,ok=false,failed=false,cur=null,id=0;const waits={},subs=new Set();
const tell=()=>subs.forEach(f=>f());
function boot(){if(wk)return;ok=failed=false;tell();const w=wk=new Worker(URL.createObjectURL(new Blob([WSRC],{type:'text/javascript'})));
 w.onmessage=({data:d})=>{if(w!==wk)return;if(d.ready){ok=true;tell()}else if(d.fail){failed=true;wk=null;w.terminate();tell()}else if(d.print!=null)cur&&cur.print(d.print);else if(waits[d.id]){const f=waits[d.id];delete waits[d.id];f(JSON.parse(d.r))}};
 w.postMessage({init:PYS,prelude:PRELUDE})}
// 5초 안에 대답이 없으면 끝나지 않는 반복이에요. 파이썬을 끄고 새로 켜요
function ask(m,f,ms=5000){const i=++id;const t=setTimeout(()=>{if(!waits[i])return;delete waits[i];wk&&wk.terminate();wk=null;boot();f({err:{type:'Timeout',msg:''}})},ms);waits[i]=r=>{clearTimeout(t);f(r)};wk.postMessage({...m,id:i})}
const whenReady=()=>new Promise(r=>{if(ok)return r(true);boot();const f=()=>{if(ok||failed){subs.delete(f);r(ok)}};subs.add(f)});
// 그림과 소리
const pic={};let pics=null;const loadPics=()=>pics||(pics=Promise.all(Object.keys(IMGS).map(n=>new Promise(r=>{const i=pic[n]=new Image();i.onload=i.onerror=r;i.src=`${BASE}images/${n}.png?v=${VER}`}))));
let AC=null,vol={},live={};const buf={};let mute=false;
async function loadSnd(){try{if(!AC)AC=new (window.AudioContext||window.webkitAudioContext)();AC.resume();if(buf.on)return;buf.on=1;await Promise.all(SNDS.map(async n=>{buf[n]=await AC.decodeAudioData(await(await fetch(`${BASE}sounds/${n}.wav?v=${VER}`)).arrayBuffer())}))}catch(e){}}
function snd([n,w,v]){if(w==='vol'){vol[n]=v;return}if(w==='stop'){try{live[n]&&live[n].stop()}catch(e){}return}if(mute||!AC||!buf[n])return;const s=AC.createBufferSource(),g=AC.createGain();s.buffer=buf[n];g.gain.value=(vol[n]??1)*.6;s.connect(g).connect(AC.destination);s.start();live[n]=s}
const AT={topleft:[0,0],midtop:[.5,0],topright:[1,0],midleft:[0,.5],center:[.5,.5],midright:[1,.5],bottomleft:[0,1],midbottom:[.5,1],bottomright:[1,1]};
function paint(g,cs){for(const c of cs){const k=c[0];
 if(k==='f'){g.fillStyle=c[1];g.fillRect(0,0,g.canvas.width,g.canvas.height)}
 else if(k==='a'){const i=pic[c[1]];if(!i||!i.naturalWidth)continue;g.save();g.translate(c[2],c[3]);g.rotate(-c[4]*Math.PI/180);g.drawImage(i,-i.naturalWidth/2,-i.naturalHeight/2);g.restore()}
 else if(k==='c'){if(c[3]<=0)continue;g.beginPath();g.arc(c[1],c[2],Math.max(.5,c[5]?c[3]:c[3]-.5),0,7);if(c[5]){g.fillStyle=c[4];g.fill()}else{g.strokeStyle=c[4];g.lineWidth=1;g.stroke()}}
 else if(k==='r'){if(c[6]){g.fillStyle=c[5];g.fillRect(c[1],c[2],c[3],c[4])}else{g.strokeStyle=c[5];g.lineWidth=1;g.strokeRect(c[1]+.5,c[2]+.5,c[3]-1,c[4]-1)}}
 else if(k==='l'){g.strokeStyle=c[5];g.lineWidth=1;g.beginPath();g.moveTo(c[1]+.5,c[2]+.5);g.lineTo(c[3]+.5,c[4]+.5);g.stroke()}
 else{const [,t,x,y,at,fs,col,ow,oc,sh,sc,bg,an]=c,L=t.split('\n'),e=fs*.6875,lh=Math.round(fs*.7);g.save();g.font=`bold ${e}px FreeSans,Arial,"Malgun Gothic","Apple SD Gothic Neo",sans-serif`;g.textBaseline='alphabetic';
  const w=Math.max(...L.map(s=>g.measureText(s).width)),h=lh*L.length,[ax,ay]=AT[at];g.translate(x,y);g.rotate(-an*Math.PI/180);g.translate(-w*ax,-h*ay);if(bg){g.fillStyle=bg;g.fillRect(0,0,w,h)}
  const put=(f,dx,dy)=>L.forEach((s,i)=>g[f](s,dx,dy+i*lh+fs*.56));if(sh.length){g.fillStyle=sc;put('fillText',sh[0]*fs/18,sh[1]*fs/18)}if(ow){g.strokeStyle=oc;g.lineWidth=ow*fs/9;g.lineJoin='round';put('strokeText',0,0)}g.fillStyle=col;put('fillText',0,0);g.restore()}}}
// 오류를 쉬운 말로 풀어요
function easy(e){const m=e.msg||'';let r;
 if(e.type==='Timeout')return '끝나지 않는 반복이 있는 것 같아요. <code>while True</code> 대신, 1초에 60번 저절로 불리는 <code>update()</code>를 써요.';
 if(e.type==='IndentationError'||e.type==='TabError')return '줄 앞의 빈칸이 맞지 않아요. <code>def</code>나 <code>if</code> 다음 줄은 4칸 들여 써요.';
 if(e.type==='SyntaxError')return /expected ':'/.test(m)?'줄 끝에 쌍점(<code>:</code>)이 빠졌어요.':/never closed/.test(m)?'괄호를 열고 닫지 않았어요.':/unterminated string/.test(m)?'따옴표를 닫지 않았어요.':/==/.test(m)?'같은지 물어볼 때는 등호를 두 개(<code>==</code>) 써요.':'괄호, 따옴표, 쌍점(:)이 빠졌는지 살펴보세요. 바로 윗줄이 틀렸을 때도 있어요.';
 if(e.type==='UnboundLocalError')return `함수 안에서 함수 밖의 변수를 바꾸려고 했어요. 함수 첫 줄에 <code>global ${(r=m.match(/variable '(\w+)'/))?r[1]:'이름'}</code> 줄을 넣어요.`;
 if(e.type==='NameError')return `아직 없는 이름을 썼어요: <code>${(r=m.match(/name '(\w+)'/))?r[1]:'이름'}</code><br>철자와 대문자, 소문자를 확인해요. 글자라면 따옴표로 감싸요.`;
 if(/^No image/.test(m))return `그런 이름의 그림이 없어요. 쓸 수 있는 그림: ${Object.keys(IMGS).join(', ')}`;
 if(/^No sound/.test(m))return `그런 이름의 소리가 없어요. 쓸 수 있는 소리: ${SNDS.join(', ')}`;
 if(/invalid color/.test(m))return '색 이름을 확인해요. <code>"red"</code>처럼 쓰거나 <code>(255, 0, 0)</code>처럼 숫자 세 개로 써요.';
 if(/requires a rect/.test(m))return '네모는 <code>Rect((x, y), (너비, 높이))</code>로 만들어서 넣어요.';
 if(/^The key/.test(m))return '그런 키는 없어요. <code>keyboard.left</code>, <code>keyboard.space</code>처럼 소문자로 써요.';
 if(e.type==='AttributeError')return '점(.) 뒤의 이름을 확인해요. 철자가 틀렸거나 없는 기능이에요.';
 if(e.type==='TypeError')return '괄호 안에 넣은 것의 개수나 종류가 맞지 않아요. 글자와 숫자를 더할 때는 <code>str(숫자)</code>로 바꿔요.';
 if(e.type==='IndexError')return '리스트에 없는 번호를 썼어요. 번호는 0부터 시작해요.';
 if(e.type==='SystemExit')return '<code>exit()</code>로 게임을 끝냈어요.';
 return '이 줄을 천천히 다시 읽어 보세요.'}
// 새로 넣은 줄 찾기: 앞 단계 코드와 가장 길게 겹치는 줄을 빼요
function fresh(a,b){a=a.split('\n');b=b.split('\n');const n=a.length,m=b.length,T=Array.from({length:n+1},()=>new Uint16Array(m+1));for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)T[i][j]=a[i]===b[j]?T[i+1][j+1]+1:Math.max(T[i+1][j],T[i][j+1]);
 const s=new Set();for(let i=0,j=0;j<m;){if(i<n&&a[i]===b[j]){i++;j++}else if(i<n&&T[i+1][j]>=T[i][j+1])i++;else{if(b[j].trim())s.add(j);j++}}return s}
// 압축 파일 만들기 (게임 꾸러미)
const CT=Array.from({length:256},(_,n)=>{for(let k=0;k<8;k++)n=n&1?0xEDB88320^n>>>1:n>>>1;return n>>>0});
function zip(fs){const E=new TextEncoder(),out=[],cd=[];let at=0,cl=0;for(const [name,data] of fs){const n=E.encode(name),d=typeof data==='string'?E.encode(data):data;let c=~0;for(const b of d)c=CT[(c^b)&255]^c>>>8;c=~c>>>0;
  const H=(sig,mid)=>{const v=new DataView(new ArrayBuffer(mid?46:30));let o=0;const p=(x,s)=>{s===4?v.setUint32(o,x,true):v.setUint16(o,x,true);o+=s};p(sig,4);if(mid)p(20,2);p(20,2);p(0x800,2);p(0,2);p(0,2);p(0x5b21,2);p(c,4);p(d.length,4);p(d.length,4);p(n.length,2);p(0,2);if(mid){p(0,2);p(0,2);p(0,2);p(0,4);p(at,4)}return new Uint8Array(v.buffer)};
  cd.push(H(0x02014b50,1),n);cl+=46+n.length;out.push(H(0x04034b50,0),n,d);at+=30+n.length+d.length}
 const v=new DataView(new ArrayBuffer(22));v.setUint32(0,0x06054b50,true);v.setUint16(8,fs.length,true);v.setUint16(10,fs.length,true);v.setUint32(12,cl,true);v.setUint32(16,at,true);return new Blob([...out,...cd,v],{type:'application/zip'})}
const README='\ufeff게임 실행하는 방법\r\n\r\n1. 압축을 풀어요. (압축 안에서 바로 열면 그림을 찾지 못해요.)\r\n2. 명령 프롬프트에서 pip install pgzero 를 한 번만 해요.\r\n3. game.py를 IDLE로 열고 F5를 눌러요.\r\n\r\nimages 폴더에는 그림, sounds 폴더에는 소리가 있어요.\r\n내 그림을 넣을 때는 images 폴더에 영어 소문자 이름의 png 파일로 저장해요.\r\n그림과 소리는 명문코딩컴퓨터학원에서 만들었어요. 내 게임에 마음껏 써도 돼요.\r\n';
async function pack(code){const get=async p=>[`my_game/${p}`,new Uint8Array(await(await fetch(BASE+p+'?v='+VER)).arrayBuffer())];
 return zip([['my_game/game.py',code.replace(/\s*$/,'\n')],['my_game/readme.txt',README],...await Promise.all([...Object.keys(IMGS).map(n=>get(`images/${n}.png`)),...SNDS.map(n=>get(`sounds/${n}.wav`))])])}
const KEY={ArrowLeft:'LEFT',ArrowRight:'RIGHT',ArrowUp:'UP',ArrowDown:'DOWN',Space:'SPACE',Enter:'RETURN',Escape:'ESCAPE',ShiftLeft:'LSHIFT',ShiftRight:'RSHIFT',ControlLeft:'LCTRL',ControlRight:'RCTRL',Backspace:'BACKSPACE',Comma:'COMMA',Period:'PERIOD',Slash:'SLASH',Minus:'MINUS',Equal:'EQUALS',Semicolon:'SEMICOLON'};
const keyOf=c=>KEY[c]||(/^Key[A-Z]$/.test(c)?c[3]:/^Digit\d$/.test(c)?'K_'+c[5]:/^F\d+$/.test(c)?c:null);
const PAD={LEFT:'◀',UP:'▲',DOWN:'▼',RIGHT:'▶',SPACE:'스페이스'};
window.runner=function(at,progs){const el=document.getElementById(at),NS=location.pathname+at;let p=progs[0],on=false,busy=false,last=0,evs=[],down=new Set(),btn=new Set(),mx=0,my=0,mark=0;
 el.className='pz';
 el.innerHTML=(progs.length>1?`<div class="pk" role="group" aria-label="프로그램 고르기">${progs.map((x,i)=>`<button class="btn b" data-k="${i}">${x.name}</button>`).join('')}</div>`:'')+
 `<div class="st"></div><div class="pzg"><div class="pzc"><h4>파이썬 코드 <span>고쳐서 실행해도 돼요</span></h4><div class="ed"><div class="gu" aria-hidden="true"></div><div class="ar"><pre class="bk0" aria-hidden="true"></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" wrap="off" aria-label="파이썬 코드"></textarea></div></div>
 <div class="btns"><button class="btn b rs">처음 코드로</button><button class="btn b cp">코드 복사하기</button><button class="btn b dl">게임 꾸러미 받기</button></div></div>
 <div class="pzs"><h4>게임 화면 <span class="xy"></span></h4><div class="cvb"><canvas width="600" height="400" tabindex="0" aria-label="게임 화면"></canvas><p class="ov"></p></div>
 <div class="btns"><button class="btn go">실행하기</button><button class="btn b sp" disabled>멈추기</button><button class="btn b mu" aria-pressed="false">소리 끄기</button></div><p class="hk"></p><div class="pad"></div><div class="er" role="alert"></div><pre class="po" hidden aria-label="print 결과"></pre></div></div><div class="tw"></div>`;
 const q=s=>el.querySelector(s),ta=q('textarea'),cv=q('canvas'),g=cv.getContext('2d'),ov=q('.ov');
 const load=k=>{try{return sessionStorage.getItem(NS+k)}catch(e){return null}},keep=(k,v)=>{try{v==null?sessionStorage.removeItem(NS+k):sessionStorage.setItem(NS+k,v)}catch(e){}};
 const look=()=>{const L=ta.value.split('\n'),i=progs.indexOf(p),nw=p.next?fresh(progs[i-1].code,ta.value):new Set();q('.gu').innerHTML=L.map((_,j)=>`<div class="${nw.has(j)?'nw':''}${j===mark-1?' bad':''}">${j+1}</div>`).join('');q('.bk0').innerHTML=L.map((x,j)=>`<span class="${nw.has(j)?'nw':''}${j===mark-1?' bad':''}">${esc(x)||' '}</span>`).join('');ta.style.height='0';ta.style.height=ta.scrollHeight+'px';ta.style.width='0';ta.style.width=Math.max(ta.scrollWidth,q('.ar').clientWidth)+'px'};
 const face=t=>{ov.textContent=t||'';ov.hidden=!t};
 const idle=()=>{if(on)return;face(failed?'파이썬을 불러오지 못했어요. 인터넷을 확인하고 "실행하기"를 다시 눌러요.':ok?'"실행하기"를 누르면 게임이 시작돼요.':wk?'파이썬을 준비하고 있어요. 처음에는 조금 걸려요.':'"실행하기"를 누르면 게임이 시작돼요.')};
 const err=e=>{if(!e){q('.er').innerHTML='';if(mark){mark=0;look()}return}mark=e.line||0;look();q('.er').innerHTML=`<p><b>${e.line?e.line+'번째 줄을 봐요.':'게임이 멈췄어요.'}</b> ${easy(e)}</p>${e.msg?`<p class="raw">${esc(e.type)}: ${esc(e.msg)}</p>`:''}`};
 const me={print(s){const o=q('.po');o.hidden=false;o.textContent=(o.textContent+s+'\n').slice(-3000);o.scrollTop=1e6},stop(){on=false;busy=false;down.clear();btn.clear();evs=[];q('.sp').disabled=true;q('.go').textContent='실행하기'}};
 const stop=()=>{me.stop();idle()};
 async function go(){if(cur&&cur!==me)cur.halt();me.stop();cur=me;const my0=me.run=(me.run||0)+1;err();q('.po').hidden=true;q('.po').textContent='';loadSnd();face('파이썬을 준비하고 있어요. 처음에는 조금 걸려요.');cv.focus({preventScroll:true});
  const good=await whenReady();await loadPics();if(my0!==me.run||cur!==me)return;if(!good)return idle();
  ask({code:ta.value},r=>{if(my0!==me.run||cur!==me)return;if(r.err){err(r.err);return face('오류를 고치고 다시 실행해요.')}
   cv.width=r.W;cv.height=r.H;g.fillStyle='#000';g.fillRect(0,0,r.W,r.H);if(!r.go)me.print('맨 아래에 pgzrun.go()를 써야 내 컴퓨터에서도 게임이 시작돼요.');
   on=true;evs=[];face('');q('.sp').disabled=false;q('.go').textContent='다시 실행하기';last=performance.now()-17;requestAnimationFrame(tick)})}
 me.halt=()=>{me.run=(me.run||0)+1;stop()};
 function tick(ts){if(!on)return;requestAnimationFrame(tick);if(busy||ts-last<15.5)return;const dt=Math.min(.05,(ts-last)/1000);last=ts;busy=true;const ev=JSON.stringify(evs),r0=me.run;evs=[];
  ask({dt,ev},r=>{busy=false;if(!on||r0!==me.run)return;if(r.c){if(r.W!==cv.width||r.H!==cv.height){cv.width=r.W;cv.height=r.H}paint(g,r.c);r.s.forEach(snd)}if(r.err){me.stop();err(r.err);face('오류가 나서 게임이 멈췄어요.')}})}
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
 ta.onkeydown=e=>{if(e.isComposing)return;if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();go()}else if(e.key==='Tab'&&!e.shiftKey){e.preventDefault();ins('    ')}else if(e.key==='Escape')q('.go').focus();
  else if(e.key==='Enter'){const l=ta.value.slice(0,ta.selectionStart).split('\n').pop();e.preventDefault();ins('\n'+l.match(/^ */)[0]+(/:\s*(#.*)?$/.test(l)?'    ':''))}
  else if(e.key==='Backspace'&&ta.selectionStart===ta.selectionEnd){const l=ta.value.slice(0,ta.selectionStart).split('\n').pop();if(l&&!l.trim()&&l.length%4===0){e.preventDefault();ta.selectionStart-=4;if(!document.execCommand('delete')){ta.setRangeText('');ta.oninput()}}}};
 q('.rs').onclick=()=>{const i=progs.indexOf(p);if(ta.value!==p.code&&!confirm('고친 코드를 지우고 처음 코드로 돌아갈까요?'))return;keep(i,null);ta.value=p.code;err();look()};
 q('.cp').onclick=async()=>{const b=q('.cp');let y=true;try{await navigator.clipboard.writeText(ta.value)}catch(e){ta.select();y=document.execCommand('copy')}b.textContent=y?'복사했어요!':'직접 선택해서 복사해요';setTimeout(()=>b.textContent='코드 복사하기',2000)};
 q('.dl').onclick=async()=>{const b=q('.dl');try{const a=document.createElement('a');a.href=URL.createObjectURL(await pack(ta.value));a.download='my_game.zip';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),9e3);b.textContent='받았어요!'}catch(e){b.textContent='인터넷을 확인해요'}setTimeout(()=>b.textContent='게임 꾸러미 받기',2500)};
 subs.add(()=>{if(!on&&!q('.er').innerHTML)idle()});
 el.set=code=>{ta.value=code;ta.oninput()};pick(p);addEventListener('resize',look);document.fonts&&document.fonts.ready.then(look);
 new IntersectionObserver((x,o)=>{if(x.some(y=>y.isIntersecting)){o.disconnect();boot();loadPics()}},{rootMargin:'200px'}).observe(el)};
window.PZ={zip,pack,IMGS,SNDS,BASE,VER,sound:async n=>{await loadSnd();snd([n,'play'])}};
})();
