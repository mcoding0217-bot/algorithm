// 컴퓨터 사고력 점검: 100문제의 답을 c()로 다시 계산해 견주고, 힌트와 정답 단추, 화면 넘침을 본다
const bad=[],pos=[0,0,0,0,0],lvs=[],names=[],links=new Set();let n=0;sessionStorage.clear();
await Promise.all(Array.from({length:10},(_,i)=>i+1).map(async m=>{const p='thinkcheck'+m,f=document.createElement('iframe');f.style.cssText=`width:${WIDE}px;height:800px;position:absolute;left:0;top:0`;f.src=`/${p}/index.html`;const l=new Promise(r=>f.onload=r);document.body.append(f);await l;const d=f.contentDocument,W=f.contentWindow,E=s=>W.eval(s),$=i=>d.getElementById(i);await d.fonts.ready;await new Promise(r=>setTimeout(r,300));
 let t='';const no=x=>bad.push(`${m}회 ${t}: ${x}`),wide=()=>{const s=d.documentElement.scrollWidth;if(s>WIDE)no('넘침 '+s);for(const e of d.querySelectorAll('#card *'))if(!e.closest('svg,.scroll')&&e.getBoundingClientRect().right>$('card').getBoundingClientRect().right-8){no('칸 밖 '+e.className+' '+e.textContent.slice(0,20));break}};W.onerror=e=>no('오류 '+e);
 const Q=E('Q');if(Q.length!==10)no('개수');lvs.push(m+':'+Q.map(q=>q.lv).join(''));
 for(let i=0;i<Q.length;i++){const q=Q[i];t=q.n;n++;names.push(q.n);for(const k of ['n','q','a','h','w','t','c'])if(!q[k])no('빠진 것 '+k);
  let v;try{v=q.c(q.x)}catch(e){v=e}
  const want=q.x?(Array.isArray(v)?v.join()===String(q.r):String(v)===String(q.x[q.r-1])):v===q.r;if(!want)no(`답 ${q.x?q.x[q.r-1]:q.r} 계산 ${v}`);
  if(q.x){pos[q.r]++;if(new Set(q.x).size!==4)no('보기')}
  $('ns').children[i].click();if($('nm').textContent!==q.n)no('이름');if(!$('hint').hidden||!$('sol').hidden)no('처음부터 열림');wide();
  for(const s of d.querySelectorAll('#card svg')){const [a,b,w,h]=s.getAttribute('viewBox').split(' ').map(Number);for(const e of s.querySelectorAll('text,rect,circle,path,polyline')){const r=e.getBBox();if(r.x<a-1||r.y<b-1||r.x+r.width>a+w+1||r.y+r.height>b+h+1){no('그림 밖 '+(e.textContent||e.tagName));break}}
   const O=[...s.querySelectorAll('.nt circle,.nt rect[rx="12"]')].map(e=>e.getBBox());if(s.matches('.nt'))for(const e of s.querySelectorAll('path[stroke-width="4.5"]')){const [x,y,u,v]=e.getAttribute('d').match(/-?[\d.]+/g).map(Number);for(const b of O){const X=b.x+b.width/2,Y=b.y+b.height/2;if((X===x&&Y===y)||(X===u&&Y===v))continue;const k=Math.max(0,Math.min(1,((X-x)*(u-x)+(Y-y)*(v-y))/((u-x)**2+(v-y)**2))),D=Math.hypot(X-x-k*(u-x),Y-y-k*(v-y));if(D<b.height/2+3){no('선이 다른 점을 지남');break}}}
   const T=[...s.querySelectorAll('text')].map(e=>[e.getBBox(),e.textContent]);T.forEach(([a,x],i)=>T.slice(0,i).forEach(([b,y])=>{if(a.x<b.x+b.width-2&&b.x<a.x+a.width-2&&a.y<b.y+b.height-4&&b.y<a.y+a.height-4)no('글 겹침 '+x+' '+y)}))}
  $('hb').click();if($('hint').hidden||$('hint').textContent.length<12)no('힌트');wide();$('hb').click();if(!$('hint').hidden)no('힌트 닫기');
  if(i%2){$('sb').click();if($('sol').hidden||E('S')[i]!==2)no('정답 보기');wide();$('sb').click();if(!$('sol').hidden)no('정답 닫기')}
  if(q.x){$('op').children[q.r%4].click();if($('fb').className!=='x')no('틀린 답');$('op').children[q.r-1].click()}else{const g=z=>{$('in').value=z;$('fm').requestSubmit()};g('');if($('fb').className)no('빈 답');g(String(q.r+1));if($('fb').className!=='x')no('틀린 답');g(q.r+(q.u||''))}
  if($('fb').className!=='ok'||E('S')[i]!==1||$('sol').hidden)no('안 풀림');wide();if(/undefined|NaN|\|/.test($('card').innerHTML))no('이상한 글')}
 t='';if(!/모두 맞혔/.test($('sc').textContent))no('점수');if([...d.querySelectorAll('.menu')].filter(x=>x.querySelector('[aria-current]')).length!==2)no('메뉴');
 for(const a of d.querySelectorAll('a[href]'))links.add(new URL(a.href).pathname);f.remove()}));
for(const u of links)if(!(await fetch(u,{method:'HEAD'})).ok)bad.push('끊긴 링크 '+u);
if(new Set(names).size!==100)bad.push('같은 이름');return {WIDE,n,pos,lvs,bad:bad.slice(0,60)}
