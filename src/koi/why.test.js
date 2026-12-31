// 틀린 곳과 힌트 점검: 문제마다 틀린 코드를 내 본다. 쪽 목록 EX와 언어, 너비는 why.test.sh가 정한다
const bad=[],out=[];sessionStorage.clear();sessionStorage.setItem('koi-lang',LANG);
for(const m of EX){const f=document.createElement('iframe');f.style.cssText=`width:${WIDE}px;height:800px`;f.src=`/${m}/index.html`;const l=new Promise(r=>f.onload=r);document.body.append(f);await l;const d=f.contentDocument,W=f.contentWindow,E=s=>W.eval(s),$=i=>d.getElementById(i),Q=E('Q'),cpp=LANG==='cpp';W.confirm=()=>true;
 const send=async c=>{$('ta').value=c;$('ta').dispatchEvent(new W.Event('input'));$('go').click();for(let i=0;i<500;i++){await new Promise(r=>setTimeout(r,60));if(!$('go').disabled)return}bad.push(m+' 끝나지 않음')},say=c=>cpp?`#include <iostream>\nusing namespace std;\nint main(){${c}}`:c;
 for(const [i,q] of Q.entries()){const no=x=>bad.push(`${m} ${q.n}: ${x}`);$('ns').children[i].click();
  await send(say(cpp?'cout<<-7;':'print(-7)'));const all=q.sub.flatMap(s=>s.d),box=[...$('fb').querySelectorAll('.io pre')].map(x=>x.textContent);
  if(!$('wi')||!all.some(([a,w])=>(a.length>240?$('wi').textContent.startsWith(a.slice(0,200)):a===$('wi').textContent)&&w===box[0]))no('입력과 정답이 짝이 아님');if(box[1]!=='-7')no('내 출력 '+box[1]);if(!$('df').textContent)no('설명 없음');
  if(!$('ht').hidden)no('힌트가 먼저 보임');$('hv').click();const h=d.createElement('p');h.innerHTML='힌트 '+q.h;if($('ht').hidden||$('ht').textContent!==h.textContent||$('hv').textContent!=='힌트 숨기기')no('힌트');if(d.documentElement.scrollWidth>WIDE)no('넘침');
  if(!i)out.push($('wi').textContent.length+' '+$('df').textContent);$('hv').click();if(!$('ht').hidden)no('숨기기');
  if(!i){await send(q[LANG]);if($('hv')||$('wi'))no('만점인데 틀린 곳');await send(say(cpp?'':'pass'));if(!$('df').textContent.includes('아무것도'))no('빈 출력');await send(say(cpp?'int a=0;cout<<5/a;':'print(1//0)'));if(!$('fb').textContent.includes('멈춰요')||!$('hv'))no('멈춤 '+$('fb').textContent.slice(0,200))}}
 if(m===EX[0]){const D=E('differ');for(const [a,b,c] of [['3 4','3 5','2번째 값'],['3 4','3\n4','빈칸'],['-1','4','-1을 출력해야'],['4','-1','-1을 출력했'],['4','답: 4','더 많아요'],['3 4','3','모자라'],['9','10','커요'],['10','9','작아요']])if(!D(a,b).includes(c))bad.push(`설명 ${a}/${b}: ${D(a,b)}`);
  $('ns').children[0].click();await send(say(cpp?'while(1){}':'while True: pass'));if(!$('fb').textContent.includes('오래 걸려요')||!$('hv'))bad.push('느림 '+$('fb').textContent.slice(0,200))}
 f.remove()}return {LANG,out,bad}
