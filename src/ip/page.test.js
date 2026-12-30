// 화면 점검(src/ip/test.sh): 모든 페이지를 넓은 폭과 휴대폰 폭으로 함께 열어 단추를 눌러 본다
const L='ipbasic ipflow ipcread ipjava ipjoin ipoop ipnet ipdb ipkey ipds ipui ipweb ipselect ipsql iptest ipdevops ipos ipenv ipbackup'.split(' '),C=[...Array(18)].map((_,i)=>'ipcheck'+(i+1)),bad=[];let js=0,done=0;
sessionStorage.clear();
async function open(p,w){const f=document.createElement('iframe');f.style.cssText=`width:${w}px;height:900px;border:0`;f.src=`/${p}/index.html?t=${w}`;await new Promise(r=>{f.onload=r;document.body.append(f)});return f}
async function test(p,w){const no=(ok,m)=>{if(!ok)bad.push(`${p} ${w}: ${m}`)};sessionStorage.removeItem(p);
 const f=await open(p,w),W=f.contentWindow,D=W.document,$=i=>D.getElementById(i),wide=m=>no(D.documentElement.scrollWidth<=w,m+' 가로로 넘침 '+D.documentElement.scrollWidth);W.confirm=()=>true;W.addEventListener('error',e=>no(0,e.message));W.scrollTo=()=>{};
 await D.fonts.ready;wide('처음');no(!/undefined|NaN|\{\{| :: |&lt;/.test(D.querySelector('.wrap').innerText),'이상한 글자');
 if(L.includes(p)){D.querySelectorAll('.sp').forEach((e,i)=>{const n=e.querySelectorAll('.s1').length,b=e.querySelectorAll('button')[1];for(let j=1;j<n;j++)b.click();no(e.querySelectorAll('.s1.on').length===1&&e.querySelectorAll('.s1')[n-1].classList.contains('on'),'걸음 '+i)});
  const c=$('cards');let g=0;while(g++<400&&!/모두 외웠/.test(c.innerText))c.querySelector('button').click();no(g<400&&g>8,'낱말 카드 '+g);
  const q=[...D.querySelectorAll('.iq')];no(q.length===4,'퀴즈 수');q.forEach(d=>{for(const b of d.querySelectorAll('.op button')){b.click();if(b.classList.contains('ok'))break}});no(/모두 맞혔/.test($('is').innerText),'퀴즈');wide('끝')}
 else if(C.includes(p)){const Q=W.eval('Q'),ex=W.eval('EXAM'),pick=j=>D.querySelectorAll('#q .op button')[j].click();if(ex){no($('card').hidden,'시작 전');$('start').click();no(!$('tm').hidden,'타이머')}
  for(let i=0;i<Q.length;i++){const q=Q[i];no(D.querySelector('.qt').textContent.startsWith(i+1+'. '),'번호 '+i);if(ex&&i%5===4&&i<55){if(i%10===4)pick((q.a+1)%4)}else{if(ex)pick((q.a+2)%4);pick(q.a);if(ex)no(!D.querySelector('.why').textContent,'시험 중 풀이 '+i);else no(/맞았/.test(D.querySelector('.why').textContent),'풀이 '+i)}wide(i+1+'번');
   if(w!==360&&/자바스크립트<\/p>/.test(q.b)){const t=document.createElement('div');t.innerHTML=q.b;let o='';new Function('console',t.querySelector('code').textContent)({log:(...a)=>o+=a.join(' ')});no(o===q.o[q.a],`js 답 ${i+1}: ${o}`);js++}
   if(i<Q.length-1)$('nx').click()}
  if(ex){$('fin').click();no($('sc1').textContent==='81.7점'&&$('sc2').textContent==='합격',$('sc1').textContent);no(D.querySelectorAll('#ns .x').length===6,'틀린 칸');$('wrong').click();no(/^5\./.test(D.querySelector('.qt').textContent)&&/정답은/.test(D.querySelector('.why').textContent),'틀린 풀이');const c=await W.eval('paper()');no(c.toDataURL().length>2e4,'결과표');wide('결과');
   $('re').click();no(!$('intro').hidden,'다시 보기');$('start').click();pick(0);W.eval('T.end=Date.now()-1;tick()');no(!$('res').hidden&&$('sc2').textContent==='불합격','시간 끝')}
  else no(/모두 맞혔/.test($('sc').textContent),$('sc').textContent)}
 done++;f.remove()}
for(const w of[1100,360]){const A=['ip',...L,...C];await Promise.all([0,1,2,3].map(async()=>{while(A.length)try{const p=A.shift();await test(p,w)}catch(e){bad.push('ERR '+e.stack)}}))}
return{열어본화면:done,자바스크립트문제:js,문제점:bad.slice(0,30),수:bad.length}
