// 타이머 점검: 앞에 const WIDE=1200; 을 붙여 src/jb/test/head.py로 실행
const bad=[],P=[...Array.from({length:10},(_,i)=>['thinkcheck'+(i+1),30]),...[7,8,9,10,11,12].map(i=>['mathcheck'+i,80])];sessionStorage.clear();
await Promise.all(P.map(async([p,M])=>{const no=x=>bad.push(p+': '+x),f=document.createElement('iframe');f.style.cssText=`width:${WIDE}px;height:800px;position:absolute;left:0;top:0`;document.body.append(f);
 const load=async()=>{const l=new Promise(r=>f.onload=r);f.src=`/${p}/index.html?${Math.random()}`;await l;await f.contentDocument.fonts.ready;f.contentWindow.onerror=e=>no('오류 '+e);f.contentWindow.confirm=()=>true},$=i=>f.contentDocument.getElementById(i),E=s=>f.contentWindow.eval(s),K=p+'-timer',set=v=>sessionStorage.setItem(K,JSON.stringify(v)),tt=()=>$('tt').textContent,wait=t=>new Promise(r=>setTimeout(r,t));
 await load();if(tt()!==M+':00'||!$('tr').hidden)no('처음 '+tt());if(/MIN/.test($('tm').textContent))no('MIN');if(f.contentDocument.documentElement.scrollWidth>WIDE)no('넘침');
 $('tg1').click();if(E('k')!==0)no('시작하면 1번이 아님 '+E('k'));await wait(1300);if(!tt().startsWith(M-1+':5'))no('흐름 '+tt());
 const g=$('card').getBoundingClientRect().top,h=$('tm').getBoundingClientRect().bottom;if(g<h-1)no('문제가 가려짐');
 $('tg1').click();const a=tt();await wait(1200);if(tt()!==a||$('tl').textContent!=='멈춤')no('멈춤');$('tg1').click();if($('tl').textContent!=='남은 시간')no('이어서');
 await load();if(!tt().startsWith(M-1+':5')||$('tl').textContent!=='남은 시간')no('새로고침 '+tt());
 set({st:'run',end:Date.now()+9*6e4});await load();if($('tm').className!=='hurry'||!/10분도/.test($('ts').textContent))no('10분');
 set({st:'run',end:Date.now()+4*6e4});await load();if(!/5분도/.test($('ts').textContent))no('5분');
 set({st:'run',end:Date.now()+500});await load();await wait(900);if(!/시간 끝! \d+문제 중 0문제/.test($('ts').textContent)||tt()!=='00:00'||!$('tg1').hidden)no('끝 '+$('ts').textContent);
 $('tr').click();if(tt()!==M+':00')no('되돌리기');
 $('tg1').click();E('S=Q.map(()=>1)');await wait(400);if(!/모두 맞혔/.test($('ts').textContent))no('모두 맞힘');
 $('again').click();if(tt()!==M+':00'||E('S.some(Boolean)'))no('다시 풀기');f.remove()}));
return {WIDE,pages:P.length,bad}
