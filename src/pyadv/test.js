// 화면 점검: 정답 코드는 모두 맞고, 처음 코드와 빈 코드는 틀려야 하고, 예제는 모두 돌아가야 한다. head.py가 페이지에 넣어 실행한다
const bad=[],wait=ms=>new Promise(r=>setTimeout(r,ms)),t0=Date.now();
for(let i=0;i<QS.length;i++){const q=QS[i];
 for(const [c,w] of [[q.s||'pass',false],[q.a,true]]){show(i);R.set(c,'');$('mark').click();while(/채점하고/.test($('fb').textContent))await wait(20);const ok=$('fb').className==='ok';if(ok!==w)bad.push([i+1,w?'정답이 틀림':'처음 코드가 맞음',$('fb').innerText.slice(0,300)])}
 if(!$('mix').hidden){$('mix').click();for(const l of rows(q)){const b=[...document.querySelectorAll('#pb button')].find(b=>b.dataset.l===l);b&&b.click()}if(!/다 맞췄어요/.test($('pb').textContent))bad.push([i+1,'줄 맞추기'])}
 $('hint').click();$('ans').click();if($('ab').hidden||S[i]!==1)bad.push([i+1,'정답 보기'])}
for(let i=0;i<EX.length;i++){const e=$('ex'+i);e.querySelector('.go').click();while(e.querySelector('.go').disabled)await wait(20);const er=e.querySelector('.er').innerText,o=e.querySelector('.out').textContent;if(er&&!/TypeError|KeyError/.test(er)||!o)bad.push(['예제',i+1,er,o])}
if(document.documentElement.scrollWidth>innerWidth)bad.push(['옆으로 넘침',document.documentElement.scrollWidth]);
return NAME+' '+(bad.length?JSON.stringify(bad):'모두 통과')+' '+Math.round((Date.now()-t0)/1000)+'초 '+$('sc').textContent
