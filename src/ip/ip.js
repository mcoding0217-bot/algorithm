// 한 걸음씩 보기: 모든 걸음을 같은 자리에 겹쳐 두고 하나만 보여 줘요
document.querySelectorAll('.sp').forEach(e=>{const S=[...e.querySelectorAll('.s1')],[p,n]=e.querySelectorAll('button');let k=0;
 const draw=()=>{S.forEach((x,i)=>x.classList.toggle('on',i===k));p.disabled=!k;n.textContent=k===S.length-1?'처음부터':'다음'};
 p.onclick=()=>{k--;draw()};n.onclick=()=>{k=(k+1)%S.length;draw()};e.querySelector('.sf').setAttribute('aria-live','polite');draw()});
// 문제 하나. done(맞았는지)은 답을 고를 때마다 불러요
const esq=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
function one(q,no,done){const d=document.createElement('div');d.className='iq';d.innerHTML=`<p class="qt">${no}. ${q.q}</p>${q.b}<div class="op">${q.o.map((x,i)=>`<button type="button"><i>${i+1}</i><span>${esq(x)}</span></button>`).join('')}</div><p class="why" aria-live="polite"></p>`;
 const B=[...d.querySelectorAll('.op button')],w=d.querySelector('.why');
 B.forEach((b,i)=>b.onclick=()=>{const ok=i===q.a;b.classList.add(ok?'ok':'x');b.disabled=true;w.className=ok?'why':'why no';w.innerHTML=ok?`<b>맞았어요!</b> ${q.w}`:'<b>아쉬워요.</b> 다시 생각하고 다른 것을 골라 보세요.';if(ok)B.forEach(x=>x.disabled=true);done(ok)});return d}
// 낱말 카드: "다시 볼래요"를 누른 낱말은 뒤에서 또 나와요
function cards(W){const e=document.getElementById('cards');let L,open,know;
 const mix=a=>{for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
 const draw=()=>{if(!L.length){e.innerHTML=`<div class="wc" role="status"><b class="w">낱말 ${W.length}개를 모두 외웠어요!</b><p>정말 대단해요.</p></div><div class="btns"><button class="btn">처음부터 다시</button></div>`;e.querySelector('button').onclick=start;return}
  const [w,m]=L[0];e.innerHTML=`<p><b>${W.length}개 중 ${know}개</b>를 외웠어요.</p><div class="wc" aria-live="polite"><b class="w">${w}</b><p>${open?m:'무슨 뜻일까요? 먼저 말해 보세요.'}</p></div><div class="btns">${open?'<button class="btn">알아요</button><button class="btn b">다시 볼래요</button>':'<button class="btn">뜻 보기</button>'}</div>`;
  const B=e.querySelectorAll('button');if(!open)B[0].onclick=()=>{open=true;draw();e.querySelector('button').focus({preventScroll:true})};else{B[0].onclick=()=>{L.shift();know++;next()};B[1].onclick=()=>{L.push(L.shift());next()}}};
 const next=()=>{open=false;draw();e.querySelector('button').focus({preventScroll:true})},start=()=>{L=mix([...W]);know=0;open=false;draw()};start()}
function lessonquiz(Q){const e=document.getElementById('iq'),s=document.getElementById('is');let n=0;const say=()=>s.innerHTML=n===Q.length?`<b>${n}문제를 모두 맞혔어요! 정말 잘했어요.</b>`:`${Q.length}문제 중 <b>${n}문제</b>를 맞혔어요.`;Q.forEach((q,i)=>e.append(one(q,i+1,ok=>{if(ok){n++;say()}})));say()}
