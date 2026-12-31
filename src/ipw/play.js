// 답 견주기: 띄어쓰기, 대소문자(SQL), 끝의 세미콜론처럼 뜻이 같은 차이는 맞은 것으로 봐요
const tight=s=>s.replace(/\s+/g,' ').replace(/\s*([^\w\sㄱ-힣])\s*/g,'$1'),
 norm=(k,s)=>{s=String(s).normalize('NFC').replace(/[“”]/g,'"').replace(/[‘’]/g,"'").trim();
  if(k==='o')return s.split('\n').map(x=>x.trim().replace(/\s+/g,' ')).filter(Boolean).join('\n');
  if(k==='w')return s.replace(/\s+/g,'').replace(/^\((.*)\)$/,'$1').replace(/;$/,'').toLowerCase();
  if(k==='n')return s.replace(/[^\d]/g,'');
  if(k==='q')s=s.replace(/`/g,'').replace(/"/g,"'");if(k==='p')s=s.replace(/'/g,'"');
  s=s.split(/('[^']*'|"[^"]*")/).map((x,i)=>i%2?x:k==='q'?tight(x).toUpperCase().replace(/!=/g,'<>'):tight(x)).join('').replace(/\s*('[^']*'|"[^"]*")\s*/g,'$1').trim().replace(/;+$/,'').trim();
  if(k==='q')return s.replace(/\bINNER JOIN\b/g,'JOIN').replace(/\b(LEFT|RIGHT|FULL) OUTER\b/g,'$1').replace(/ AS /g,' ').replace(/ ASC\b/g,'');
  return s.replace(/^<(.+)>$/,'$1').replace(/^([A-Za-z_]\w*)\(\)$/,'$1')},
 same=(a,v)=>v.trim()!==''&&a.a.some(x=>norm(a.k,x)===norm(a.k,v));
const esq=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
// P: 쓴 답, M: 채점을 손으로 바꾼 칸, T: 시험 시각. 문제마다 5점이고, 답이 두 칸이면 칸마다 2.5점이에요
const $=i=>document.getElementById(i),N=Q.length,ALL=90*6e4,EACH=100/N;let P={},M={},T={st:'ready'},k=0;
try{const v=JSON.parse(sessionStorage.getItem(KEY));if(v){P=v.P;M=v.M;T=v.T;k=v.k||0}}catch(e){}
const keep=()=>{try{sessionStorage.setItem(KEY,JSON.stringify({P,M,T,k}))}catch(e){}},val=(i,j)=>(P[i]||[])[j]||'',ok=(i,j)=>M[i+'-'+j]??same(Q[i].a[j],val(i,j)),pt=i=>Q[i].a.reduce((s,_,j)=>s+ok(i,j),0)*EACH/Q[i].a.length,
 any=i=>Q[i].a.some((_,j)=>val(i,j).trim()),full=i=>Q[i].a.every((_,j)=>val(i,j).trim()),sum=()=>Q.reduce((s,_,i)=>s+pt(i),0),good=i=>pt(i)===EACH,cnt=()=>Q.filter((_,i)=>good(i)).length;
const ms=t=>{const s=Math.ceil(t/1000),m=s/60|0;return String(m).padStart(2,'0')+':'+String(s%60).padStart(2,'0')};
function board(){const run=T.st==='run',done=Q.filter((_,i)=>full(i)).length;
 $('intro').hidden=T.st!=='ready';$('card').hidden=$('board').hidden=T.st==='ready';$('tm').hidden=!run;$('res').hidden=T.st!=='end';$('bb').hidden=!run||done===N;
 $('sc').innerHTML=run?`<b>${N}문제 중 ${done}문제</b>에 답했어요.`:`<b>${N}문제 중 ${cnt()}문제</b>를 다 맞혔어요. 번호를 누르면 풀이를 볼 수 있어요.`;$('left').textContent=`답 안 한 문제 ${N-done}개`;
 $('key').innerHTML=(run?[['#b9d6fb','답한 문제'],['#eef4f8','덜 쓴 문제']]:[['#bfe6cb','5점'],['#ffe9a3','2.5점'],['#ffc3b0','0점']]).map(([c,t])=>`<span><i style="background:${c}"></i>${t}</span>`).join('');
 [...$('ns').children].forEach((b,i)=>{const p=pt(i);b.className=run?(full(i)?'pk':''):p===EACH?'ok':p?'hf':'x';b.setAttribute('aria-label',`${i+1}번 ${run?(full(i)?'답함':'덜 씀'):p+'점'}`);i===k?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current')})}
function show(i,move){k=i;const q=Q[i],end=T.st==='end';$('tg').textContent=UNIT[q.u-1];$('pts').textContent=end?`5점 중 ${pt(i)}점`:q.a.length>1?'5점 (한 칸에 2.5점)':'5점';
 $('q').innerHTML=`<p class="qt" tabindex="-1" style="margin-top:12px">${i+1}. ${q.q}</p>${q.b}<div class="an">`+q.a.map((a,j)=>{const v=val(i,j),g=ok(i,j);
  if(!end)return`<label><b>${a.n}</b>${a.k==='q'&&q.a.length===1||a.k==='o'?`<textarea rows="${a.k==='q'?4:2}" spellcheck="false" autocapitalize="off" autocomplete="off">${esq(v)}</textarea>`:`<input value="${esq(v)}" spellcheck="false" autocapitalize="off" autocomplete="off"${a.k==='n'?' inputmode="numeric" class="sm"':''}>`}</label>`;
  const more=a.a.slice(1,3),both=x=>`<code>${esq(x)}</code>`;return`<div class="rv ${g?'ok':'x'}"><p><b>${a.n}</b> <span class="mk">${g?'맞음':'틀림'}</span></p><p>내 답: ${v.trim()?both(v):'쓰지 않았어요'}</p><p>정답: ${both(a.a[0])}</p>${more.length?`<p class="mo">이렇게 써도 맞아요: ${more.map(both).join(' , ')}</p>`:''}${v.trim()&&(M[i+'-'+j]!=null||!g)?`<button type="button" class="btn b" data-j="${j}">${M[i+'-'+j]!=null?'처음 채점으로 되돌리기':'맞은 답으로 바꾸기'}</button>`:''}</div>`}).join('')+`</div>${end?`<p class="why"><b>풀이</b> ${q.w}</p>`:''}`;
 const F=[...$('q').querySelectorAll('.an input,.an textarea')];F.forEach((e,j)=>{e.oninput=()=>{(P[i]=P[i]||q.a.map(()=>''))[j]=e.value;keep();board()};if(e.tagName==='INPUT')e.onkeydown=ev=>{if(ev.key==='Enter'&&!ev.isComposing){ev.preventDefault();F[j+1]?F[j+1].focus():i<N-1&&show(i+1,true)}}});
 $('q').querySelectorAll('[data-j]').forEach(b=>b.onclick=()=>{const x=i+'-'+b.dataset.j;if(M[x]!=null)delete M[x];else M[x]=true;show(i);result();$('q').querySelector('.qt').focus({preventScroll:true})});
 $('pv').disabled=!i;$('nx').disabled=i===N-1;keep();board();if(move){$('card').scrollIntoView({block:'start'});(F[0]||$('q').querySelector('.qt')).focus({preventScroll:true})}}
const units=()=>UNIT.map((t,i)=>{const L=Q.map((q,j)=>j).filter(j=>Q[j].u===i+1);return{t,all:L.length*EACH,n:L.reduce((s,j)=>s+pt(j),0)}});
function result(){const s=sum(),pass=s>=60,m=Object.keys(M).length;$('sc1').textContent=s+'점';$('sc2').textContent=pass?'합격':'불합격';$('sc2').className=pass?'ok':'';
 $('sc3').textContent=`${pass?'합격 점수 60점을 채웠어요!':`${60-s}점을 더 받으면 합격이에요.`} 걸린 시간은 ${T.used/6e4|0}분 ${(T.used/1000|0)%60}초예요.${m?` 손으로 채점을 바꾼 답이 ${m}개 있어요.`:''}`;
 const U=units(),low=Math.min(...U.map(u=>u.n/u.all));$('bars').innerHTML=U.map(u=>`<li><b>${u.t}</b><span>${u.all}점 중 ${u.n}점</span><i><u style="width:${u.n/u.all*100}%"></u></i></li>`).join('');
 $('tip').textContent=s===100?'모두 맞혔어요. 이제 자신 있게 시험 보러 가요!':`"${U.filter(u=>u.n/u.all===low).map(u=>u.t).join('", "')}" 부분을 다시 보면 점수가 가장 많이 올라가요.`;$('wrong').hidden=s===100}
function finish(){const d=new Date();T={st:'end',used:Math.min(ALL,ALL-Math.max(0,T.end-Date.now())),d:`${d.getFullYear()}년 ${d.getMonth()+1}월 ${d.getDate()}일`};k=0;show(0);result();$('res').scrollIntoView({block:'start'});$('rh').focus({preventScroll:true})}
function tick(){if(T.st!=='run')return;const t=T.end-Date.now();if(t<=0)return finish();$('tt').textContent=ms(t);$('tm').className=t<=6e5?'hurry':'';$('card').style.scrollMarginTop=$('tm').offsetHeight+12+'px'}
$('start').onclick=()=>{P={};M={};T={st:'run',end:Date.now()+ALL};show(0);tick();show(0,true)};
$('fin').onclick=()=>{const n=Q.filter((_,i)=>!full(i)).length;if(confirm(n?`답을 다 쓰지 않은 문제가 ${n}개 있어요. 시험을 끝낼까요?`:'시험을 끝내고 결과를 볼까요?'))finish()};
$('wrong').onclick=()=>show(Q.findIndex((_,i)=>!good(i)),true);
$('re').onclick=()=>{if(confirm('결과를 지우고 처음부터 다시 볼까요?')){P={};M={};T={st:'ready'};k=0;show(0);scrollTo(0,0)}};
$('todo').onclick=()=>{for(let d=1;d<=N;d++){const j=(k+d)%N;if(!full(j))return show(j,true)}};
$('pv').onclick=()=>show(k-1,true);$('nx').onclick=()=>show(k+1,true);
// 결과표를 그림 파일로 저장해요
async function paper(){const who=$('who').value.trim(),J='Jua,"Malgun Gothic",sans-serif',D='"Gowun Dodum","Malgun Gothic",sans-serif';try{const all=$('res').textContent+who+NAME+'명문코딩컴퓨터학원 알고리즘 교실 정보처리기능사(실기) 결과표 이름: 0123456789.';await Promise.all([document.fonts.load('40px Jua',all),document.fonts.load('26px "Gowun Dodum"',all)])}catch(e){}
 const c=document.createElement('canvas'),g=c.getContext('2d'),s=sum(),pass=s>=60,m=Object.keys(M).length;c.width=1200;c.height=1180;
 const box=(x,y,w,h,f,r=26)=>{g.fillStyle=f;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()},put=(t,x,y,z,f=J,col='#1c2b3a',al='left')=>{g.font=`${z}px ${f}`;g.fillStyle=col;g.textAlign=al;g.textBaseline='middle';g.fillText(t,x,y)};
 box(0,0,1200,1180,'#eaf7ff',0);put('명문코딩컴퓨터학원 알고리즘 교실',60,66,28);put(`정보처리기능사(실기) ${NAME} 결과표`,60,136,48);put('이름: '+who,60,212,32,D);put(T.d,1140,212,28,D,'#4a6072','right');
 box(60,260,1080,250,'#fff');put(s+'점',330,385,130,J,'#1668c7','center');box(620,310,240,76,pass?'#bfe6cb':'#ffc3b0',38);put(pass?'합격':'불합격',740,349,42,J,'#1c2b3a','center');put(m?`손으로 채점을 바꾼 답 ${m}개`:`${N}문제 중 ${cnt()}문제를 다 맞혔어요`,620,430,32,D);
 box(60,540,1080,580,'#fff');units().forEach((u,i)=>{const y=595+i*86;put(u.t,100,y,30);put(`${u.all}점 중 ${u.n}점`,1100,y,26,D,'#4a6072','right');box(100,y+24,1000,16,'#e3edf3',8);if(u.n)box(100,y+24,1000*u.n/u.all,16,'#1668c7',8)});return c}
$('save').onclick=async()=>{(await paper()).toBlob(b=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=`정보처리기능사_실기_${NAME.replace(/ /g,'_')}_결과표.png`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5e3);$('sv').textContent='그림 파일로 저장했어요.'})};
Q.forEach((_,i)=>{const b=document.createElement('button');b.type='button';b.textContent=i+1;b.onclick=()=>show(i,true);$('ns').append(b)});
show(k);if(T.st==='end')result();tick();setInterval(tick,250);
