// 모의고사 타이머. MIN은 build.py의 timer()가 시험 시간(분)으로 바꿔요. 끝나는 시각을 적어 두어 새로고침하거나 다른 탭에 다녀와도 시간이 맞아요
(()=>{const ALL=MIN*6e4,TK=KEY+'-timer',won=()=>S.filter(x=>x===1).length,ms=t=>{const s=Math.ceil(t/1000);return String(s/60|0).padStart(2,'0')+':'+String(s%60).padStart(2,'0')};
let T={st:'ready',left:ALL},said='';try{T=JSON.parse(sessionStorage.getItem(TK))||T}catch(e){}
const keep=()=>{try{sessionStorage.setItem(TK,JSON.stringify(T))}catch(e){}},left=()=>T.st==='run'?Math.max(0,T.end-Date.now()):T.left;
const tell=s=>{if(s!==said){said=s;$('ts').textContent=s}};
function draw(){const t=left();
 if(T.st==='run'){if(won()===Q.length)T={st:'all',left:t,n:Q.length};else if(!t)T={st:'over',left:0,n:won()};if(T.st!=='run')keep()}
 const run=T.st==='run',end=T.st==='over'||T.st==='all',used=ALL-t,m=Math.ceil(t/6e4);
 $('tm').className=end?'fin':run&&t<=6e5?'hurry':'';$('tl').textContent=T.st==='ready'?'시험 시간':T.st==='wait'?'멈춤':'남은 시간';$('tt').textContent=ms(t);$('tb').style.width=t/ALL*100+'%';
 $('tg1').hidden=end;$('tg1').textContent=run?'잠깐 멈추기':T.st==='wait'?'이어서 하기':'시작하기';$('tr').hidden=run||T.st==='ready';
 tell(T.st==='over'?`시간 끝! ${Q.length}문제 중 ${T.n}문제를 맞혔어요. 더 풀어도 돼요.`:T.st==='all'?`${used>=6e4?(used/6e4|0)+'분 ':''}${(used/1000|0)%60}초 만에 모두 맞혔어요! 정말 대단해요!`:!run?'':m<=5?'5분도 안 남았어요!':m<=10?'10분도 안 남았어요!':'');
 $('card').style.scrollMarginTop=$('tm').offsetHeight+12+'px'}
const reset=()=>{T={st:'ready',left:ALL};keep();draw()};
$('tg1').onclick=()=>{const first=T.st==='ready';if(T.st!=='run'&&won()===Q.length){$('again').click();if(S.some(Boolean))return}T=T.st==='run'?{st:'wait',left:left()}:{st:'run',end:Date.now()+T.left};keep();draw();if(first&&T.st==='run'){if(S[k]===1)$('left').click();else show(k,true)}};
$('tr').onclick=()=>{if(confirm('타이머를 MIN분으로 되돌릴까요? 푼 기록은 그대로 있어요.'))reset()};
// '처음부터 다시 풀기'로 기록을 지우면 시간도 처음으로 돌아가요
const again=$('again').onclick;$('again').onclick=()=>{if(!S.some(Boolean)&&T.st!=='ready'&&!confirm('타이머를 MIN분으로 되돌리고 처음부터 풀까요?'))return;again();if(!S.some(Boolean))reset()};
draw();setInterval(draw,250)})();
