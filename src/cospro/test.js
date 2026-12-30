// COS Pro 화면 점검: 회마다 10문제를 단추로 풀어 본다. 처음 코드는 틀리고, 정답 코드는 맞고, 예제 출력이 같은지, 화면이 넘치지 않는지
const bad=[],links=new Set();let n=0;sessionStorage.clear();
await Promise.all([1,2,3,4,5].map(async m=>{const f=document.createElement('iframe');f.style.cssText=`width:${WIDE}px;height:800px;position:absolute;left:0;top:0`;f.src=`/coscheck${m}/index.html`;const l=new Promise(r=>f.onload=r);document.body.append(f);await l;const d=f.contentDocument,W=f.contentWindow,E=s=>W.eval(s),$=i=>d.getElementById(i);W.confirm=()=>true;W.onerror=e=>no('오류 '+e);await d.fonts.ready;
 let t='';const no=x=>bad.push(`${m}회 ${t}: ${x}`),wide=()=>{const s=d.documentElement.scrollWidth;if(s>WIDE)no('넘침 '+s);const c=$('card').getBoundingClientRect().right;for(const e of d.querySelectorAll('#card *'))if(!e.closest('#sol pre')&&e.getBoundingClientRect().right>c-8){no('칸 밖 '+e.tagName+' '+e.textContent.slice(0,20));break}};
 const until=async g=>{for(let i=0;i<600;i++){if(g())return;await new Promise(r=>setTimeout(r,20))}no('안 끝남')},press=async b=>{$(b).click();await until(()=>!$('go').disabled)},put=s=>{$('ta').value=s;$('ta').oninput()},ans=q=>{const e=d.createElement('div');e.innerHTML=q.m;return E('HEAD')+e.textContent+q.main};
 const Q=E('Q');if(Q.length!==10)no('개수');
 for(let i=0;i<10;i++){const q=Q[i];t=q.n;n++;$('ns').children[i].click();if($('nm').textContent!==q.n)no('이름');wide();const s0=$('ta').value;
  await press('go');if($('fb').className!=='x')no('처음 코드가 통과');if(q.k!=='w'&&!/채점할 수 없/.test($('fb').textContent))no('규칙');
  if(q.k!=='b'){let ok=0;for(let j=0;j<q.d.length;j++){W.__c=E('test')(q,s0,q.d[j]);const r=await E('exec(__c)');if(r.st==='done'&&r.o.trim()===q.v[j])ok++;if(r.ph==='unsup'||r.ph==='compile'&&q.k==='f')no('처음 코드 '+r.ko)}if(ok===q.d.length)no('틀린 코드가 모두 통과')}
  put(ans(q));await press('run');const o=[...$('fb').querySelectorAll('pre')].map(e=>e.textContent).join('').split('\n').map(x=>x.replace(/^.*?결과: /,'').trim());const w=q.ex.map(e=>q.show.includes('[')?e[1].replace(/[\[\],]/g,''):e[1]);if(o.join('|')!==w.join('|'))no('실행 '+$('fb').textContent);
  if(q.k!=='w'){put(ans(q).replace('return answer;','return answer ;\n    int zz = 0;'));await press('go');if(!/채점할 수 없/.test($('fb').textContent))no('다른 곳을 고쳐도 됨')}
  $('hb').click();if($('hint').hidden)no('힌트');
  if(i===9){$('sb').click();if(E('S')[9]!==2)no('정답 봄')}
  put('// 연습 "\n'+ans(q).replace(/    return 0;/,'    // } 끝\n    return 0;'));await press('go');if($('fb').className!=='ok'||$('sol').hidden)no('정답이 틀림 '+$('fb').textContent);wide();if(/undefined|NaN|⟦|⟧/.test($('card').innerHTML))no('이상한 글')}
 t='';if(!/900점.*합격/.test($('sc').textContent))no('점수 '+$('sc').textContent);if(!$('left').hidden)no('남은 문제');
 if(m===1){t='막힌 코드';$('ns').children[1].click();const q=Q[1],S0=E('HEAD+Q[1].s+Q[1].main');for(const [c,w] of [['while (true) {}',/끝나지 않아서/],['answer = nope;',/번째 줄/],['cin >> answer;',/cin/]]){put(S0.replace('// 여기에 코드를 작성해 주세요.',c));await press('go');if(!w.test($('fb').textContent))no(c+' '+$('fb').textContent)}
  put('int main() { return 0; }');await press('go');if(!/solution/.test($('fb').textContent))no('함수 없음')}
 if([...d.querySelectorAll('.menu')].filter(x=>x.querySelector('[aria-current]')).length!==2)no('메뉴');
 $('again').click();if(!/^0점/.test($('sc').textContent)||$('ta').value!==E('first(Q[0])'))no('다시 풀기');$('tg1').click();if(!/50:00|49:5/.test($('tt').textContent))no('타이머 '+$('tt').textContent);
 for(const a of d.querySelectorAll('a[href]'))links.add(new URL(a.href).pathname);f.remove()}));
for(const u of links)if(!(await fetch(u,{method:'HEAD'})).ok)bad.push('끊긴 링크 '+u);
return {WIDE,n,bad:bad.slice(0,40)}
