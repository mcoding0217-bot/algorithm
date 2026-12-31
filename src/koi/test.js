// 1교시 화면 점검: 모든 문제를 정답대로 눌러 풀고 200점이 나오는지, 화면이 넘치지 않는지 본다. WIDE와 EX는 test.sh가 정한다
const bad=[],out=[];sessionStorage.clear();
await Promise.all(EX.map(async m=>{const f=document.createElement('iframe');f.style.cssText=`width:${WIDE}px;height:800px;position:absolute;left:0;top:0`;f.src=`/koifirst${m}/index.html`;const l=new Promise(r=>f.onload=r);document.body.append(f);await l;const d=f.contentDocument,W=f.contentWindow,E=s=>W.eval(s),$=i=>d.getElementById(i);await d.fonts.ready;W.confirm=()=>true;
 let t='';const no=x=>bad.push(`${m}회 ${t}: ${x}`);W.onerror=e=>no('오류 '+e);
 const look=()=>{if(d.documentElement.scrollWidth>WIDE)no('넘침 '+d.documentElement.scrollWidth);const R=$('card').getBoundingClientRect().right-6;for(const e of d.querySelectorAll('#card *'))if(!e.closest('svg,.scroll')&&e.getClientRects().length&&e.getBoundingClientRect().right>R){no('칸 밖 '+e.tagName+' '+e.textContent.slice(0,20));break}
  for(const s of d.querySelectorAll('#card svg')){if(!s.getClientRects().length)continue;const [,,w,h]=s.getAttribute('viewBox').split(' ').map(Number);for(const e of s.querySelectorAll('text,rect,circle')){if(e.closest('defs')||!e.getClientRects().length)continue;const r=e.getBBox();if(r.x<-1||r.y<-1||r.x+r.width>w+1||r.y+r.height>h+1){no('그림 밖 '+e.textContent);break}}}
  if(/undefined|NaN|\[object|\{best/.test($('card').innerHTML))no('이상한 글')};
 const Q=E('Q'),hit=a=>{const e=$('wd').querySelector(`[data-a="${a}"]`);if(!e)return no('누를 곳 없음 '+a);e.dispatchEvent(new W.MouseEvent('click',{bubbles:true}))};
 const solve=(q,i)=>{
  if(q.x){$('op').children[(q.x.indexOf(q.r)+1)%5].click();$('op').children[q.x.indexOf(q.r)].click()}
  else if(!q.g){$('in').value=String(q.r);$('in').dispatchEvent(new W.Event('input',{bubbles:true}))}
  else if(q.g==='cyc'){const z=E('W').cyc.init(q),K=q.st?q.st.length:2;q.sol.forEach((x,j)=>{for(let n=(x-z[j]+K)%K;n--;)hit(j)})}
  else if(q.g==='place')q.sol.forEach((c,j)=>{hit('c'+c);hit('s'+j)});
  else{q.sol.forEach(a=>q.two?a.split(',').forEach(hit):hit(a));$('un1').click();const a=q.sol[q.sol.length-1];q.two?a.split(',').forEach(hit):hit(a)}};
 for(let i=0;i<20;i++){const q=Q[i];t=(i+1)+' '+q.n;$('ns').children[i].click();if($('nm').textContent!==q.n)no('이름');if(!$('sol').hidden)no('정답이 미리 보임');look();
  solve(q,i);
  look();if(E('got')(i)!==q.p)no(`점수 ${E('got')(i)} / ${q.p}`);if(E('S')[i]!==3)no('저장 안 됨');
  if(q.g){const keep=JSON.stringify(E('A')[i]);$('re1').click();if(E('got')(i)||E('S')[i])no('비었는데 점수');E(`A[${i}]=${keep};S[${i}]=3;save();show(${i})`)}}
 t='끝내기';$('fin').click();if($('rs1').textContent!=='200점')no($('rs1').textContent);if($('rt1').children.length!==20||$('rk').children.length!==4)no('결과표');
 for(let i=0;i<20;i++){t='끝낸 뒤 '+(i+1);$('ns').children[i].click();if($('sol').hidden||$('sol').textContent.length<60)no('풀이 없음');look();if(Q[i].g==='act'){for(let n=0;n<Q[i].sol.length;n++)$('s1').click();if(!$('s1').disabled)no('걸음');look()}const b=JSON.stringify(E('A')[i]);const e=$('wd').querySelector('[data-a]');if(e)e.dispatchEvent(new W.MouseEvent('click',{bubbles:true}));if(JSON.stringify(E('A')[i])!==b)no('끝낸 뒤에 바뀜')}
 t='그림';const c=await E('paper()');if(c.width!==1200)no('크기');t='다시';$('again').click();if(!$('res').hidden||E('A').length||E('END'))no('안 지워짐');
 // 틀린 문제만 다시 풀기: 2번은 틀리고 3번은 비우고 14번은 하다 말고 20번은 비운 채 끝낸다
 t='다시 풀기';if(!$('redo').hidden)no('시험 전에 단추가 보임');E(`Q.forEach((q,i)=>{A[i]=q.g?q.sol.slice():q.r;S[i]=3});for(const i of [2,19]){A[i]=null;S[i]=0}A[1]=Q[1].x?Q[1].x.find(x=>x!==Q[1].r):Q[1].r+1;A[13]=null;S[13]=0;save()`);$('fin').click();
 const T=$('rs1').textContent,seen=()=>[...$('ns').children].filter(b=>b.getClientRects().length).map(b=>+b.textContent).join();if($('redo').hidden||!$('redo2').textContent.includes('(4문제)'))no('단추 '+$('redo2').textContent);
 $('redo2').click();if(seen()!=='2,3,14,20')no('보이는 번호 '+seen());if(!$('res').hidden||!$('redo').hidden||$('tm').getClientRects().length)no('결과표나 타이머가 보임');
 for(const [n,i] of [1,2,13,19].entries()){t='다시 풀기 '+(i+1);if($('nm').textContent!==Q[i].n)no('차례 '+$('nm').textContent);if(!$('sol').hidden)no('풀이가 보임');if(E('A')[i]!=null)no('옛 답이 남음');look();if(n<3){solve(Q[i],i);if(E('got')(i)!==Q[i].p)no('점수');$('nx').click()}else if(!$('nx').hidden||$('fin2').hidden)no('마지막 단추')}
 $('pv').click();if($('nm').textContent!==Q[13].n)no('이전');$('left').click();if($('nm').textContent!==Q[19].n)no('남은 문제');
 t='새로고침';{const l=new Promise(r=>f.onload=r);W.location.reload();await l;const d2=f.contentDocument,W2=f.contentWindow;W2.confirm=()=>true;const g=i=>d2.getElementById(i);if([...g('ns').children].filter(b=>!b.hidden).length!==4||!g('res').hidden||g('nm').textContent!==Q[1].n)no('이어지지 않음');
  g('fin').click();if(g('rs1').textContent!==T)no('총점이 바뀜 '+g('rs1').textContent);if(g('rt1').querySelectorAll('.re').length!==3)no('다시 풀어 맞힘 '+g('rt1').querySelectorAll('.re').length);if(!g('redo').textContent.includes('(1문제)')||!g('rs4').textContent.includes('3문제를 더'))no('남은 수 '+g('rs4').textContent);if(d2.documentElement.scrollWidth>WIDE)no('결과표 넘침');if([...g('ns').children].some(b=>b.hidden)||g('sol').hidden)no('안 돌아옴');if((await W2.eval('paper()')).width!==1200)no('그림');
  g('redo').click();W2.eval(`A[19]=Q[19].sol.slice();S[19]=3;save()`);g('fin').click();if(!g('redo').hidden||!g('redo2').closest('#rd').hidden||!g('rs4').textContent.includes('모두 해결'))no('다 맞힌 뒤 '+g('rs4').textContent);
  g('again').click();if(!g('res').hidden||W2.eval('RE||END||A.length'))no('안 지워짐')}
 for(const u of new Set([...f.contentDocument.querySelectorAll('a[href]')].map(a=>new URL(a.href).pathname)))if(!(await fetch(u,{method:'HEAD'})).ok)no('끊긴 링크 '+u);out.push(m);f.remove()}));
return {WIDE,done:out.sort(),bad:bad.slice(0,40),n:bad.length}
