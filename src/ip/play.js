// P: 고른 답(번호). 단원 문제는 고르면 바로 알려 주고, 모의고사는 시험이 끝난 뒤에 알려 줘요. T: 시험 시각
const $=i=>document.getElementById(i),N=Q.length,ALL=60*6e4;let P={},T={st:EXAM?'ready':'free'},k=0;
try{const v=JSON.parse(sessionStorage.getItem(KEY));if(v){P=v.P;T=v.T;k=v.k||0}}catch(e){}
const keep=()=>{try{sessionStorage.setItem(KEY,JSON.stringify({P,T,k}))}catch(e){}},open=i=>T.st!=='run'&&(T.st==='end'||P[i]!=null),good=i=>P[i]===Q[i].a,cnt=()=>Q.filter((_,i)=>good(i)).length;
const ms=t=>{const s=Math.ceil(t/1000);return String(s/60|0).padStart(2,'0')+':'+String(s%60).padStart(2,'0')};
function board(){const run=T.st==='run',done=Object.keys(P).length,n=cnt();
 $('intro').hidden=T.st!=='ready';$('card').hidden=$('board').hidden=T.st==='ready';$('tm').hidden=!run;$('res').hidden=T.st!=='end';$('bb').hidden=EXAM;
 $('sc').innerHTML=run?`<b>${N}문제 중 ${done}문제</b>에 답했어요.`:n===N?`<b>${N}문제를 모두 맞혔어요! 정말 대단해요!</b>`:`<b>${N}문제 중 ${n}문제</b>를 맞혔어요.`;$('left').textContent=`답 안 한 문제 ${N-done}개`;$('todo').hidden=done===N;
 $('key').innerHTML=(run?[['#b9d6fb','답한 문제'],['#eef4f8','아직 안 푼 문제']]:[['#bfe6cb','맞힌 문제'],['#ffc3b0','틀린 문제'],['#eef4f8',EXAM?'답하지 않은 문제':'아직 안 푼 문제']]).map(([c,t])=>`<span><i style="background:${c}"></i>${t}</span>`).join('');
 [...$('ns').children].forEach((b,i)=>{const has=P[i]!=null;b.className=!has?'':run?'pk':good(i)?'ok':'x';b.setAttribute('aria-label',`${i+1}번 ${!has?'안 풂':run?'답함':good(i)?'맞힘':'틀림'}`);i===k?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current')})}
function show(i,move){k=i;const q=Q[i],o=open(i);$('tg').textContent=EXAM?UNIT[q.u-1]:`${i+1} / ${N}`;
 $('q').innerHTML=`<p class="qt" tabindex="-1" style="margin-top:12px">${i+1}. ${q.q}</p>${q.b}<div class="op" role="group" aria-label="보기">${q.o.map((x,j)=>`<button type="button" class="${o?(j===q.a?'ok':j===P[i]?'x':''):j===P[i]?'pk':''}"${o?' disabled':T.st==='run'?` aria-pressed="${j===P[i]}"`:''}><i>${j+1}</i><span>${esq(x)}</span></button>`).join('')}</div><p class="why${o&&!good(i)?' no':''}" aria-live="polite">${o?`<b>${good(i)?'맞았어요!':P[i]==null?`답하지 않았어요. 정답은 ${q.a+1}번이에요.`:`아쉬워요. 정답은 ${q.a+1}번이에요.`}</b> ${q.w}`:''}</p>`;
 [...$('q').querySelectorAll('.op button')].forEach((b,j)=>b.onclick=()=>{P[i]=j;show(i);const e=$('q').querySelectorAll('.op button')[j];T.st==='run'?e.focus({preventScroll:true}):$('nx').disabled||$('nx').focus({preventScroll:true})});
 $('pv').disabled=!i;$('nx').disabled=i===N-1;keep();board();if(move){$('card').scrollIntoView({block:'start'});$('q').querySelector('.qt').focus({preventScroll:true})}}
function result(){const n=cnt(),s=Math.round(n/N*1000)/10,ok=n/N>=.6;$('sc1').textContent=s+'점';$('sc2').textContent=ok?'합격':'불합격';$('sc2').className=ok?'ok':'';$('sc3').textContent=`${N}문제 중 ${n}문제를 맞혔어요. ${ok?'합격 점수 60점을 채웠어요!':`${Math.ceil(N*.6)-n}문제를 더 맞히면 합격이에요.`} 걸린 시간은 ${T.used/6e4|0}분 ${(T.used/1000|0)%60}초예요.`;
 const U=units(),low=Math.min(...U.map(u=>u.n/u.all));$('bars').innerHTML=U.map(u=>`<li><b>${u.t}</b><span>${u.all}문제 중 ${u.n}문제</span><i><u style="width:${u.n/u.all*100}%"></u></i></li>`).join('');
 $('tip').textContent=n===N?'모두 맞혔어요. 이제 자신 있게 시험 보러 가요!':`"${U.filter(u=>u.n/u.all===low).map(u=>u.t).join('", "')}" 단원을 다시 보면 점수가 가장 많이 올라가요.`;$('wrong').hidden=n===N}
const units=()=>UNIT.map((t,i)=>{const L=Q.map((q,j)=>j).filter(j=>Q[j].u===i+1);return{t,all:L.length,n:L.filter(good).length}});
function finish(){const d=new Date();T={st:'end',used:Math.min(ALL,ALL-Math.max(0,T.end-Date.now())),d:`${d.getFullYear()}년 ${d.getMonth()+1}월 ${d.getDate()}일`};k=0;show(0);result();$('res').scrollIntoView({block:'start'});$('rh').focus({preventScroll:true})}
function tick(){if(T.st!=='run')return;const t=T.end-Date.now();if(t<=0)return finish();$('tt').textContent=ms(t);$('tm').className=t<=6e5?'hurry':'';$('card').style.scrollMarginTop=$('tm').offsetHeight+12+'px'}
$('start').onclick=()=>{P={};T={st:'run',end:Date.now()+ALL};tick();show(0);tick();show(0,true)};
$('fin').onclick=()=>{const n=N-Object.keys(P).length;if(confirm(n?`아직 답하지 않은 문제가 ${n}개 있어요. 시험을 끝낼까요?`:'시험을 끝내고 결과를 볼까요?'))finish()};
$('wrong').onclick=()=>show(Q.findIndex((_,i)=>!good(i)),true);
$('re').onclick=()=>{if(confirm('결과를 지우고 처음부터 다시 볼까요?')){P={};T={st:'ready'};k=0;keep();show(0);scrollTo(0,0)}};
$('again').onclick=()=>{if(confirm('푼 기록을 지우고 처음부터 다시 풀까요?')){P={};show(0,true)}};
$('todo').onclick=()=>{for(let d=1;d<=N;d++){const j=(k+d)%N;if(P[j]==null)return show(j,true)}};
$('pv').onclick=()=>show(k-1,true);$('nx').onclick=()=>show(k+1,true);
// 결과표를 그림 파일로 저장해요
async function paper(){const who=$('who').value.trim(),J='Jua,"Malgun Gothic",sans-serif',D='"Gowun Dodum","Malgun Gothic",sans-serif';try{const all=$('res').textContent+who+NAME+'명문코딩컴퓨터학원 알고리즘 교실 정보처리기능사(필기) 결과표 이름: 0123456789';await Promise.all([document.fonts.load('40px Jua',all),document.fonts.load('26px "Gowun Dodum"',all)])}catch(e){}
 const c=document.createElement('canvas'),g=c.getContext('2d'),n=cnt(),ok=n/N>=.6;c.width=1200;c.height=1240;
 const box=(x,y,w,h,f,r=26)=>{g.fillStyle=f;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()},put=(t,x,y,z,f=J,col='#1c2b3a',al='left')=>{g.font=`${z}px ${f}`;g.fillStyle=col;g.textAlign=al;g.textBaseline='middle';g.fillText(t,x,y)};
 box(0,0,1200,1240,'#eaf7ff',0);put('명문코딩컴퓨터학원 알고리즘 교실',60,66,28);put(`정보처리기능사(필기) ${NAME} 결과표`,60,136,48);put('이름: '+who,60,212,32,D);put(T.d,1140,212,28,D,'#4a6072','right');
 box(60,260,1080,250,'#fff');put($('sc1').textContent,330,385,130,J,'#1668c7','center');box(620,310,240,76,ok?'#bfe6cb':'#ffc3b0',38);put(ok?'합격':'불합격',740,349,42,J,'#1c2b3a','center');put(`${N}문제 중 ${n}문제를 맞혔어요`,620,430,32,D);
 box(60,540,1080,640,'#fff');units().forEach((u,i)=>{const y=595+i*82;put(u.t,100,y,30);put(`${u.all}문제 중 ${u.n}문제`,1100,y,26,D,'#4a6072','right');box(100,y+24,1000,16,'#e3edf3',8);if(u.n)box(100,y+24,1000*u.n/u.all,16,'#1668c7',8)});return c}
$('save').onclick=async()=>{(await paper()).toBlob(b=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=`정보처리기능사_필기_${NAME.replace(/ /g,'_')}_결과표.png`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5e3);$('sv').textContent='그림 파일로 저장했어요.'})};
Q.forEach((_,i)=>{const b=document.createElement('button');b.type='button';b.textContent=i+1;b.onclick=()=>show(i,true);$('ns').append(b)});
show(k);if(T.st==='end')result();tick();setInterval(tick,250);
