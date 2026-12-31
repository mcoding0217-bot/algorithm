// 화면 점검(src/ipw/test.sh): 다섯 회를 넓은 폭과 휴대폰 폭으로 열어 답을 써 보고 점수와 풀이를 확인한다
const bad=[];let done=0,tried=0;sessionStorage.clear();
async function test(p,w){const no=(ok,m)=>{if(!ok)bad.push(`${p} ${w}: ${m}`)};sessionStorage.removeItem(p);const f=document.createElement('iframe');f.style.cssText=`width:${w}px;height:900px;border:0`;f.src=`/${p}/index.html?t=${w}`;await new Promise(r=>{f.onload=r;document.body.append(f)});
 const W=f.contentWindow,D=W.document,$=i=>D.getElementById(i),wide=m=>no(D.documentElement.scrollWidth<=w,m+' 가로로 넘침 '+D.documentElement.scrollWidth);W.confirm=()=>true;W.scrollTo=()=>{};W.addEventListener('error',e=>no(0,e.message));await D.fonts.ready;wide('처음');no(!/undefined|NaN|\{\{/.test(D.querySelector('.wrap').innerText),'이상한 글자');
 if(p!=='ipw'){const Q=W.eval('Q'),same=W.eval('same'),put=(j,v)=>{const e=D.querySelectorAll('#q .an input,#q .an textarea')[j];e.value=v;e.dispatchEvent(new W.Event('input'))};
  no(Q.length===20,'문제 수');
  Q.forEach((q,i)=>q.a.forEach(a=>a.a.forEach(x=>{tried++;const V=[x,' '+x+' '];if(a.k==='q')V.push(x.split(/('[^']*')/).map((t,n)=>n%2?t:t.toLowerCase()).join(''),x.replace(/;$/,'').replace(/ /g,'\n'));if('cp'.includes(a.k)&&!/["']/.test(x))V.push(x.replace(/ ([=+*%<>-]+) /g,'$1'));V.forEach(v=>no(same(a,v),`${i+1}번 맞는 답을 틀림: ${v}`));no(!same(a,'')&&!same(a,x+'9')&&!same(a,'모름'),`${i+1}번 틀린 답을 맞음`)})));
  no($('card').hidden,'시작 전');$('start').click();no(!$('tm').hidden,'타이머');
  // 1~4번은 비우고, 5번(두 칸)은 한 칸만, 20번은 틀린 답
  for(let i=0;i<20;i++){no(D.querySelector('.qt').textContent.startsWith(i+1+'. '),'번호');no(!D.querySelector('.why'),'시험 중 풀이');if(i===4)put(0,Q[i].a[0].a[0]);else if(i===19)put(0,'SELECT 1');else if(i>3)Q[i].a.forEach((a,j)=>put(j,a.a[a.a.length-1]));wide(i+1+'번');if(i<19)$('nx').click()}
  $('fin').click();const S0=75-(Q[4].a.length>1?2.5:0);no($('sc1').textContent===S0+'점'&&$('sc2').textContent==='합격','점수 '+$('sc1').textContent);wide('결과');
  for(let i=0;i<20;i++){$('ns').children[i].click();no(D.querySelector('.why').textContent.length>20,'풀이 '+i);wide('풀이 '+(i+1))}
  D.querySelector('[data-j]').click();no($('sc1').textContent===S0+5/Q[0].a.length+'점','채점 바꾸기 '+$('sc1').textContent);D.querySelector('[data-j]').click();no($('sc1').textContent===S0+'점','되돌리기');
  $('wrong').click();no(/^1\./.test(D.querySelector('.qt').textContent),'틀린 문제');no((await W.eval('paper()')).toDataURL().length>2e4,'결과표');
  $('re').click();$('start').click();W.eval('T.end=Date.now()-1;tick()');no($('sc2').textContent==='불합격'&&$('sc1').textContent==='0점','시간 끝')}
 done++;f.remove()}
for(const w of[1100,360]){const A=['ipw',...[1,2,3,4,5].map(i=>'ipwcheck'+i)];await Promise.all([0,1,2].map(async()=>{while(A.length)try{await test(A.shift(),w)}catch(e){bad.push('ERR '+e.stack)}}))}
return{열어본화면:done,견주어본답:tried,문제점:bad.slice(0,30),수:bad.length}
