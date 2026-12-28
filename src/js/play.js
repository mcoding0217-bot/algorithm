// 내 컴퓨터에서 게임을 보여 주는 부분: tool.js의 끝에 붙어요 (index.html → tool.js → game.js 차례로 불러요)
window._play=()=>{const cv=document.querySelector('canvas'),g=cv.getContext('2d'),box=document.getElementById('msg'),G=window._game,{W,H}=G.size();
 const stop=e=>{on=false;box.innerHTML=`<b>${e.line?`game.js ${e.line}번째 줄을 봐요.`:'게임이 멈췄어요.'}</b> ${easy(e)}<br><small>${esc(e.type)}: ${esc(e.msg)}</small>`;box.hidden=false};
 let on=true,ev=[],last=0,mx=0,my=0,AC=null;const down=new Set(),au={},pic={};cv.width=W;cv.height=H;
 const snd=([n,w])=>{const a=au[n]||(au[n]=new Audio(`sounds/${n}.wav`));if(w==='stop'){a.pause();a.currentTime=0;return}const b=a.cloneNode();b.volume=.6;b.play().catch(()=>{})};
 const key=(e,d)=>{const k=keyOf(e.code);if(!k||e.ctrlKey||e.metaKey||/^F\d/.test(k))return;e.preventDefault();if(d?!down.has(k):down.has(k)){d?down.add(k):down.delete(k);ev.push([d?'kd':'ku',k])}};
 addEventListener('keydown',e=>key(e,1));addEventListener('keyup',e=>key(e,0));addEventListener('blur',()=>{down.forEach(k=>ev.push(['ku',k]));down.clear()});
 const pos=e=>{const b=cv.getBoundingClientRect();return[Math.floor((e.clientX-b.left)*W/b.width),Math.floor((e.clientY-b.top)*H/b.height)]},BN=['LEFT','MIDDLE','RIGHT'];
 cv.onpointermove=e=>ev.push(['mm',...pos(e)]);cv.onpointerdown=e=>{if(e.pointerType==='touch')ev.push(['mm',...pos(e)]);ev.push(['md',...pos(e),BN[e.button]||'LEFT'])};cv.onpointerup=e=>ev.push(['mu',...pos(e),BN[e.button]||'LEFT']);cv.oncontextmenu=e=>e.preventDefault();
 Promise.all(Object.keys(IMGS).map(n=>new Promise(r=>{const i=pic[n]=new Image();i.onload=i.onerror=r;i.src=`images/${n}.png`}))).then(()=>{last=performance.now();requestAnimationFrame(tick)});
 function tick(t){if(!on)return;requestAnimationFrame(tick);if(t-last<15.5)return;const dt=Math.min(.05,(t-last)/1000),e=ev;last=t;ev=[];const r=G.frame(dt,e);if(r.c)paint(g,r.c,pic);r.s&&r.s.forEach(snd);if(r.err)stop(r.err)}
 window._stop=stop};
_game.line=/game\.js[^:\s]*:(\d+)/;
// game.js를 읽다가 난 오류도 화면에 보여 줘요
let _bad=null;addEventListener('error',e=>{_bad=_bad||{type:e.error&&e.error.name||(/^Uncaught (\w+)/.exec(e.message)||[])[1]||'Error',msg:(e.error&&e.error.message||e.message).replace(/^Uncaught \w+: /,''),line:/game\.js/.test(e.filename)?e.lineno:0}});
addEventListener('load',()=>{if(_bad){window._game.size=()=>({W:600,H:400});const b=document.getElementById('msg');b.innerHTML=`<b>${_bad.line?`game.js ${_bad.line}번째 줄을 봐요.`:'game.js에 틀린 곳이 있어요.'}</b> ${/^Script error/.test(_bad.msg)?'F12 키를 누르고 Console을 보면 몇 번째 줄인지 나와요.':easy(_bad)}<br><small>${esc(_bad.type)}: ${esc(_bad.msg)}</small>`;b.hidden=false}else _play()});
