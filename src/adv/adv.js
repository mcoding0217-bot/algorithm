const $$=(s,r=document)=>[...r.querySelectorAll(s)];
// 누르면 열리고 닫히는 칸
$$('.sh').forEach(b=>{const t=b.textContent;b.onclick=()=>{const d=b.nextElementSibling;d.hidden=!d.hidden;b.setAttribute('aria-expanded',!d.hidden);b.textContent=d.hidden?t:t.replace(/보기/,'닫기').replace(/^(💡 힌트.*)$/,'$1 닫기')}});
// 표의 ? 칸
const open=b=>{b.innerHTML=b.dataset.h;b.disabled=true;b.removeAttribute('aria-label')};
$$('.hc').forEach(b=>b.onclick=()=>open(b));
$$('.hand .all').forEach(b=>b.onclick=()=>$$('.hc',b.closest('.hand')).forEach(open));
// 한 걸음씩
$$('.st2').forEach(s=>{const L=$$('li',s),p=s.querySelector('.pv'),n=s.querySelector('.nx');let i=0;const draw=()=>{L.forEach((l,k)=>{l.classList.toggle('on',k===i);l.classList.toggle('no',k>i)});p.disabled=!i;n.disabled=i===L.length-1};p.onclick=()=>{i--;draw()};n.onclick=()=>{i++;draw()};draw()});
// 빈칸 코드: 띄어쓰기와 끝의 쌍반점은 따지지 않고, 더하기는 차례가 달라도 맞다
const norm=s=>{s=s.replace(/\s/g,'').replace(/;+$/,'');if(/\+\+|--/.test(s)||!s.includes('+'))return s;const o=[];let d=0,c='';for(const x of s){if('([{'.includes(x))d++;if(')]}'.includes(x))d--;if(x==='-'&&!d||'*/%<>=&|,?'.includes(x)&&!d)return s;if(x==='+'&&!d){o.push(c);c=''}else c+=x}return[...o,c].sort().join('+')};
$$('.fill').forEach(f=>{const I=$$('input',f),r=f.querySelector('.rs');
 const see=i=>{const s=i.closest('.bk'),v=i.value.trim();s.classList.remove('ok','x');if(!v)return 0;const ok=norm(v)===norm(i.dataset.a);s.classList.add(ok?'ok':'x');return+ok};
 f.querySelector('.ck').onclick=()=>{const n=I.map(see).reduce((a,b)=>a+b,0);r.className='rs '+(n===I.length?'cw':'');r.textContent=n===I.length?'모두 맞았어요! 이제 처음부터 안 보고 써 봐요.':`${I.length}칸 가운데 ${n}칸 맞았어요. 빨간 칸과 빈 칸은 도움말을 보고 다시 생각해 봐요. 다르게 써도 맞을 때가 있으니, 실행해서 확인해도 좋아요.`};
 f.querySelector('.cl').onclick=()=>{I.forEach(i=>{i.value='';i.closest('.bk').classList.remove('ok','x')});r.textContent='';I[0].focus()};
 I.forEach((i,k)=>i.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();see(i);if(I[k+1])I[k+1].focus()}})});
$$('.cp').forEach(b=>b.onclick=async()=>{const t=b.closest('.btns').previousElementSibling.querySelector('code').textContent;let ok=true;try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();ok=document.execCommand('copy');a.remove()}b.textContent=ok?'복사했어요!':'복사가 안 돼요';setTimeout(()=>b.textContent='코드 복사하기',2000)});
// 모의고사: 타이머와 점수. 끝나는 시각을 적어 두어 새로고침해도 이어진다
(()=>{const m=document.getElementById('tm');if(!m)return;const $=i=>document.getElementById(i),K=location.pathname.replace(/index\.html$/,'').split('/').filter(Boolean).pop(),ALL=m.dataset.min*6e4,C=$$('.sub input');
 const get=(k,d)=>{try{return JSON.parse(localStorage.getItem(K+k))||d}catch(e){return d}},put=(k,v)=>{try{localStorage.setItem(K+k,JSON.stringify(v))}catch(e){}};
 let T=get('-time',{st:'ready',left:ALL});const S=get('-score',[]);C.forEach((c,i)=>{c.checked=!!S[i];c.onchange=sum});
 function sum(){$('ts').textContent=C.reduce((a,c)=>a+(c.checked?+c.dataset.p:0),0);put('-score',C.map(c=>c.checked))}
 const left=()=>T.st==='run'?Math.max(0,T.end-Date.now()):T.left;
 function draw(){const t=left(),s=Math.ceil(t/1e3);if(T.st==='run'&&!t){T={st:'over',left:0};put('-time',T)}
  $('tt').textContent=String(s/60|0).padStart(2,'0')+':'+String(s%60).padStart(2,'0');$('tb').style.width=t/ALL*100+'%';$('tl').textContent=T.st==='run'?'남은 시간':T.st==='wait'?'멈춤':'시험 시간';
  $('tg1').hidden=T.st==='over';$('tg1').textContent=T.st==='run'?'잠깐 멈추기':T.st==='wait'?'이어서 하기':'시작하기';$('tr').hidden=T.st==='ready'||T.st==='run';
  const say=T.st==='over'?'시간 끝! 풀이를 보고 맞힌 점수에 표시해요.':T.st==='run'&&t<=6e5?'10분도 안 남았어요! 부분 점수부터 챙겨요.':'';if($('tp').textContent!==say)$('tp').textContent=say}
 $('tg1').onclick=()=>{T=T.st==='run'?{st:'wait',left:left()}:{st:'run',end:Date.now()+T.left};put('-time',T);draw()};
 $('tr').onclick=()=>{T={st:'ready',left:ALL};put('-time',T);draw()};sum();draw();setInterval(draw,500)})();
