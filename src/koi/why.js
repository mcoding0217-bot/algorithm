// 채점에서 틀린 곳 알려 주기와 힌트 보기. 틀린 입력 가운데 가장 짧은 것을 보여 준다
const cut=s=>s.length>240?s.slice(0,200)+` …\n(길어서 앞부분만 보여요. 모두 ${s.length}글자예요.)`:s;
function differ(w,o){const a=w.split(/\s+/),b=o.split(/\s+/),num=x=>/^-?\d+$/.test(x);
 if(!o)return '아무것도 출력하지 않았어요. 답을 출력하는 곳까지 가는지 확인해요.';
 if(a.join(' ')===b.join(' '))return '답은 맞는데 빈칸이나 줄 바꿈이 달라요.';
 if(a.length!==b.length)return b.length>a.length?'출력이 더 많아요. 답 말고 다른 것도 출력하는지 확인해요.':'출력이 모자라요. 빠뜨린 답이 있는지 확인해요.';
 const i=a.findIndex((x,j)=>x!==b[j]),at=a.length>1?`${i+1}번째 값이 달라요. `:'';
 if(!num(a[i])||!num(b[i]))return at||'출력한 글자가 달라요.';
 return at+(a[i]==='-1'?'답이 없어서 -1을 출력해야 하는 때예요.':b[i]==='-1'?'답이 있는데 -1을 출력했어요.':+b[i]>+a[i]?'내 답이 정답보다 커요.':'내 답이 정답보다 작아요.')}
// R은 부분문제마다 처음 틀린 실행 결과. a는 입력, w는 정답
function why(R,q){const f=R.map((r,j)=>r&&{...r,j}).filter(Boolean).sort((x,y)=>x.a.length-y.a.length)[0];if(!f)return '';const o=trim(f.o),done=f.st==='done';
 return `<h3>여기에서 틀렸어요</h3><p>부분문제 ${f.j+1}의 이 입력에서 ${done?'답이 달라요':f.st==='slow'?'시간이 너무 오래 걸려요':'실행하다가 멈춰요'}.</p><div class="wi">입력<pre id="wi">${esc(cut(f.a))}</pre></div><div class="io"><div>나와야 할 출력<pre>${esc(cut(f.w))}</pre></div><div>내 출력<pre class="my">${esc(cut(o)||'(없음)')}</pre></div></div>${done?`<p id="df">${differ(f.w,o)}</p>`:''}<div class="btns"><button type="button" class="btn hv" id="hv" aria-expanded="false" aria-controls="ht">틀린 부분 힌트 보기</button></div><p class="ht" id="ht" hidden><b>${q.sh?`부분문제 ${f.j+1} 힌트`:'힌트'}</b> ${q.sh?q.sh[f.j]:q.h}</p>`}
// 힌트 단추 둘: 문제마다 언제나 보이는 hp와, 틀렸을 때 결과에 나오는 hv
function flip(b,on){const p=$(b.getAttribute('aria-controls'));p.hidden=!on;b.setAttribute('aria-expanded',on);b.textContent=b.textContent.replace(on?'보기':'숨기기',on?'숨기기':'보기')}
$('card').addEventListener('click',e=>{const b=e.target.closest('.hv');if(b)flip(b,b.getAttribute('aria-expanded')!=='true')});
function tip0(){$('hq').innerHTML=`<b>힌트</b> ${Q[k].h}`;flip($('hp'),false);$('hp').hidden=SHUT()}
