const $=i=>document.getElementById(i),KEY='{{NAME}}';Q.sort((a,b)=>a.lv-b.lv);
// 푼 기록: 1은 맞힘, 2는 정답을 봄. 새로고침해도 남고, 창을 닫으면 지워져요
let S=[],k=0;try{S=JSON.parse(sessionStorage.getItem(KEY))||[]}catch(e){}
const save=()=>{try{sessionStorage.setItem(KEY,JSON.stringify(S))}catch(e){}},face=(q,i)=>q.m?q.m(q.x[i]):q.x[i],right=q=>q.x?face(q,q.r-1):q.r+(q.u||'');
function board0(){const n=S.filter(x=>x===1).length;$('sc').textContent=n===Q.length?`${Q.length}문제를 모두 맞혔어요! 정말 대단해요!`:`${Q.length}문제 중 ${n}문제를 맞혔어요.`;$('left').hidden=n===Q.length;
 [...$('ns').children].forEach((b,i)=>{b.className=S[i]===1?'ok':S[i]===2?'see':'';b.setAttribute('aria-label',`${i+1}번 ${S[i]===1?'맞힘':S[i]===2?'정답을 봄':'안 풂'}`);if(i===k)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})}
const say=(c,t)=>{$('fb').className=c;$('fb').textContent=t},open=(b,p,on,t)=>{$(p).hidden=!on;$(b).setAttribute('aria-expanded',on);$(b).textContent=t+(on?' 닫기':' 보기')};
const hint=on=>open('hb','hint',on,'힌트'),sol=on=>{open('sb','sol',on,'정답');if(on&&Q[k].x)$('op').children[Q[k].r-1].classList.add('ok')};
function good(){S[k]=1;save();board0();say('ok','맞았어요! 풀이도 읽어 봐요.');sol(true)}
function show(i,move){k=i;const q=Q[i];board0();$('tg').textContent=`${i+1}번 · ${['','쉬움','보통','어려움'][q.lv]}`;$('nm').textContent=q.n;$('st').innerHTML=q.q;$('pic').innerHTML=q.p||'';$('qt').innerHTML=q.a;
 $('fm').hidden=!!q.x;$('in').value='';$('un').textContent=q.u||'';$('op').hidden=!q.x;$('op').className=q.m?'pc':'';$('op').innerHTML=q.x?q.x.map((_,j)=>`<button type="button" class="btn b"><i>${j+1}</i><span>${face(q,j)}</span></button>`).join(''):'';
 [...$('op').children].forEach((b,j)=>b.onclick=()=>{if(j===q.r-1)good();else{b.classList.add('x');say('x','아쉬워요. 그림을 다시 보고 다른 것을 골라 봐요.')}});
 $('hint').innerHTML=`<h3>힌트</h3><p>${q.h}</p>`;$('sol').innerHTML=`<h3>정답</h3><p class="rt">${q.x?`<b>${q.r}번</b> `:''}<b>${right(q)}</b></p><h3>풀이</h3>${q.w.split('|').map(t=>`<p>${t}</p>`).join('')}<h3>컴퓨터는 이렇게 써요</h3><p>${q.t}</p>`;
 hint(false);sol(false);say('',S[i]===1?'맞힌 문제예요. 다시 풀어 봐도 돼요.':S[i]===2?'정답을 본 문제예요. 이제 스스로 풀어 봐요.':q.x?'알맞은 것을 눌러 보세요.':'숫자를 쓰고 "확인하기"를 눌러요.');
 $('pv').disabled=!i;$('nx').disabled=i===Q.length-1;if(move){$('card').scrollIntoView({block:'start'});$('nm').focus({preventScroll:true})}}
$('fm').onsubmit=e=>{e.preventDefault();const t=$('in').value.replace(/[^0-9]/g,'');if(!t)say('','답을 숫자로 써 주세요.');else if(+t===Q[k].r)good();else say('x','아쉬워요. 그림을 다시 보고 하나씩 세어 봐요.')};
$('hb').onclick=()=>hint($('hint').hidden);$('sb').onclick=()=>{const on=$('sol').hidden;sol(on);if(on&&S[k]!==1){S[k]=2;save();board0()}};
$('pv').onclick=()=>show(k-1,true);$('nx').onclick=()=>show(k+1,true);
$('left').onclick=()=>{for(let d=1;d<=Q.length;d++){const j=(k+d)%Q.length;if(S[j]!==1)return show(j,true)}};
$('again').onclick=()=>{if(!S.some(Boolean)||confirm('푼 기록을 지우고 처음부터 다시 풀까요?')){S=[];save();show(0,true)}};
Q.forEach((q,i)=>{const b=document.createElement('button');b.type='button';b.textContent=i+1;b.onclick=()=>show(i,true);$('ns').append(b)});
show(Math.max(0,Q.findIndex((q,i)=>S[i]!==1)));
