// COS Pro 3급 화면 점검: 회마다 10문제를 단추로 풀어 본다. 처음 코드는 틀리고, 정답 코드는 맞고, 예제 결과가 같은지, 결과표와 화면이 바른지
const bad=[],links=new Set();let n=0;sessionStorage.clear();
await Promise.all(EX.map(async m=>{const f=document.createElement('iframe');f.style.cssText=`width:${WIDE}px;height:800px;position:absolute;left:0;top:0`;f.src=`/cos3check${m}/index.html`;const l=new Promise(r=>f.onload=r);document.body.append(f);await l;const d=f.contentDocument,W=f.contentWindow,E=s=>W.eval(s),$=i=>d.getElementById(i);W.confirm=()=>true;W.onerror=e=>no('오류 '+e);await d.fonts.ready;
 let t='';const no=x=>bad.push(`${m}회 ${t}: ${x}`),wide=()=>{const s=d.documentElement.scrollWidth;if(s>WIDE)no('넘침 '+s);const c=$('card').getBoundingClientRect().right;for(const e of d.querySelectorAll('#card *'))if(!e.closest('#sol pre')&&e.getBoundingClientRect().right>c-8){no('칸 밖 '+e.tagName+' '+e.textContent.slice(0,20));break}};
 const until=async g=>{for(let i=0;i<600;i++){if(g())return;await new Promise(r=>setTimeout(r,20))}no('안 끝남')},press=async b=>{$(b).click();await until(()=>!$('go').disabled)},put=s=>{$('ta').value=s;$('ta').oninput()},fb=()=>$('fb').textContent,ans=q=>{const e=d.createElement('div');e.innerHTML=q.m;return E('HEAD')+e.textContent};
 const Q=E('Q');if(Q.length!==10)no('개수');if(!/COS Pro 3급/.test(d.title)||/2급|매개변수|return 값|\{\{/.test(d.querySelector('h1').textContent+$('card').textContent))no('2급 글');
 for(let i=0;i<10;i++){const q=Q[i];t=q.n;n++;$('ns').children[i].click();if($('nm').textContent!==q.n)no('이름');wide();
  await press('go');if($('fb').className!=='x')no('처음 코드가 통과');if(q.k==='b'&&!/채점할 수 없/.test(fb()))no('규칙');
  if(q.k==='w'&&!/통과했어요/.test(fb()))no('빈 코드가 채점되지 않음 '+fb());
  put(ans(q));await press('run');if((fb().match(/결과가 같아요/g)||[]).length!==q.ex.length)no('실행 '+fb());
  if(q.k==='b'){put(ans(q).replace('return 0;','return 0 ;\n    int zz = 0;'));await press('go');if(!/채점할 수 없/.test(fb()))no('다른 곳을 고쳐도 됨')}
  $('hb').click();if($('hint').hidden)no('힌트');
  if(i===9){$('sb').click();if(E('S')[9]!==2)no('정답 봄')}
  put('// 연습 "\n'+ans(q));await press('go');if($('fb').className!=='ok'||$('sol').hidden)no('정답이 틀림 '+fb());wide();if(/undefined|NaN|⟦|⟧/.test($('card').innerHTML)||$('card').textContent.includes('`'))no('이상한 글')}
 t='';if(!/900점.*합격/.test($('sc').textContent))no('점수 '+$('sc').textContent);if(!$('left').hidden)no('남은 문제');
 t='결과표';if(!$('res').hidden)no('미리 보임');$('fin').click();const mk=()=>[...$('rt1').querySelectorAll('.mk')].map(e=>e.textContent).join();
 if($('res').hidden||$('rs1').textContent!=='900점'||$('rs2').textContent!=='합격'||mk()!=='정답,'.repeat(9)+'정답 봄'||!/재지 않음/.test($('rs3').textContent)||!/부분형 문제를/.test($('rs4').textContent)||$('rk').children.length!==2||!/완성형5문제 중 5문제부분형5문제 중 4문제/.test($('rk').textContent))no('끝내기 '+$('res').textContent.slice(0,200));
 if(E('NO')!==String(m)||E('LV')!=='COS Pro 3급(C++)')no('회 번호');
 $('who').value='김<b>코딩';const cv=await E('paper()');if(cv.width!==1200||cv.toDataURL().length<5e4)no('그림');wide();for(const e of d.querySelectorAll('#res *'))if(e.getBoundingClientRect().right>$('res').getBoundingClientRect().right-8){no('결과표 밖 '+e.tagName);break}
 $('rt1').querySelectorAll('button')[4].click();if($('nm').textContent!==Q[4].n)no('문제로 가기');
 if(m===1){t='막힌 코드';$('ns').children[1].click();const H=E('HEAD'),p=c=>H+'int main() {\n    int h;\n    '+c+'\n    return 0;\n}\n';
  for(const [c,w] of [['while (true) {}',/끝나지 않아서/],['h = nope;',/번째 줄/],['cin >> h; cout << "키: " << "YES";',/바른 답/]]){put(p(c));await press('go');if(!w.test(fb()))no(c+' '+fb())}
  put(p('cin >> h; cout << "NO";'));await press('run');if(!/결과가 달라요/.test(fb()))no('다름 '+fb());put(p('h = nope;'));await press('run');if(!/실행하지 못했어요.*번째 줄/.test(fb()))no('실행 오류 '+fb());
  put(p('scanf("%d", &h); printf(h >= 120 && h <= 190 ? "YES\\n" : "NO\\n");'));await press('go');if($('fb').className!=='ok')no('scanf '+fb());
  put(H);await press('go');if(!/main/.test(fb()))no('함수 없음');
  t='실행기';put(p('while (true) {}'));await press('run');if(!/끝나지 않아서/.test(fb()))no('실행 멈춤 '+fb());E('W&&W.terminate();W={terminate(){},postMessage(){setTimeout(()=>this.onerror({preventDefault(){}}))}}');await press('run');if(!/실행기를 켜지 못했어요/.test(fb()))no('꺼진 실행기 '+fb());
  t='실행하다 옮기기';$('ns').children[1].click();put(p('while (true) {}'));$('go').click();$('ns').children[0].click();put(ans(Q[0]));await press('go');if($('fb').className!=='ok')no('앞의 결과와 섞임 '+fb())}
 if([...d.querySelectorAll('.menu')].filter(x=>x.querySelector('[aria-current]')).length!==2)no('메뉴');
 $('again').click();if(!/^0점/.test($('sc').textContent)||$('ta').value!==E('first(Q[0])'))no('다시 풀기');$('tg1').click();if(!/50:00|49:5/.test($('tt').textContent))no('타이머 '+$('tt').textContent);
 if(!$('res').hidden||d.body.className)no('결과표가 남음');t='시간 끝';await press('go');if($('ns').children[0].className!=='no')no('틀린 표시');const now=W.Date.now.bind(W.Date);W.Date.now=()=>now()+51*6e4;await until(()=>!$('res').hidden);if($('rs1').textContent!=='0점'||$('rs2').textContent!=='불합격'||!/50분 0초/.test($('rs3').textContent)||!/^오답,미제출/.test(mk()))no('시간 끝 '+$('res').textContent.slice(0,120));
 for(const a of d.querySelectorAll('a[href]'))links.add(new URL(a.href).pathname);f.remove()}));
for(const u of links)if(!(await fetch(u,{method:'HEAD'})).ok)bad.push('끊긴 링크 '+u);
return {WIDE,n,bad:bad.slice(0,40)}
