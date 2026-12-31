const $=i=>document.getElementById(i),KEY='{{NAME}}',IO=true;
// S는 1 만점, 3 일부 점수나 틀림. G는 문제마다 통과한 부분문제, N은 제출한 횟수, CC는 언어마다 쓰던 코드
let S=[],G=[],N=[],CC={cpp:[],py:[]},PY=false,k=0,busy=0,ONE=/차$/.test('{{ROUND}}'),END=null;try{S=JSON.parse(sessionStorage.getItem(KEY))||[];[G,N]=JSON.parse(sessionStorage.getItem(KEY+'-try'))||[[],[]];CC=JSON.parse(sessionStorage.getItem(KEY+'-code'))||CC;PY=sessionStorage.getItem('koi-lang')==='py';END=JSON.parse(sessionStorage.getItem(KEY+'-end'))}catch(e){}
let C=CC[PY?'py':'cpp'];
// RE는 시험이 끝난 뒤 다시 푸는 문제 번호들(1차와 2차만). SHUT은 답을 고칠 수 없고 풀이가 보이는 때
let RE=null;try{RE=JSON.parse(sessionStorage.getItem(KEY+'-re'))}catch(e){}const SHUT=()=>!!END&&!RE,LIST=()=>RE||Q.map((_,i)=>i);
const save=()=>{try{sessionStorage.setItem(KEY,JSON.stringify(S));sessionStorage.setItem(KEY+'-try',JSON.stringify([G,N]));sessionStorage.setItem(KEY+'-code',JSON.stringify(CC))}catch(e){}};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'),tick=s=>esc(s).replace(/`(.*?)`/g,'<code>$1</code>');
const first=()=>PY?'# 여기에 코드를 작성해 주세요.\n':`${HEAD}int main() {\n    // 여기에 코드를 작성해 주세요.\n\n    return 0;\n}\n`;
const got=i=>Q[i].sub.reduce((a,s,j)=>a+((G[i]||[])[j]?s.p:0),0),kind=q=>q.t,MARK={ok:'만점',part:'일부 점수',no:'0점','':'제출 안 함'},cls=i=>!N[i]?'':got(i)===Q[i].p?'ok':got(i)?'part':'no';
const GROUPS=()=>Q.map((q,i)=>({n:q.n,L:[i]})),TIP='부분문제 하나씩이라도 풀어 점수를 모으는 연습을 해 봐요.',judge=()=>{},fresh=()=>{},todo=i=>got(i)<Q[i].p;
$('ky').innerHTML='<span><i style="background:#bfe6cb"></i>만점</span><span><i style="background:#ffe9a8"></i>일부 점수</span><span><i style="background:#ffc3b0"></i>0점</span><span><i style="background:#eef4f8"></i>제출 안 함</span>';
function board0(){const n=Q.reduce((a,_,i)=>a+got(i),0),L=LIST();$('sc').textContent=RE?`다시 푸는 ${L.length}문제 중 ${L.filter(i=>!todo(i)).length}문제가 만점이에요. 다 풀면 채점하기를 눌러요.`:ONE&&END?'시험을 끝냈어요. 번호를 눌러 정답과 풀이를 봐요.':`지금까지 ${n}점 / 400점`;$('left').hidden=SHUT()||!L.some(todo);[...$('ns').children].forEach((b,i)=>{b.hidden=!L.includes(i);b.className=cls(i);b.setAttribute('aria-label',`${i+1}번 ${MARK[cls(i)]}`);if(i===k)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})}
const say=(c,h)=>{$('fb').className=c;$('fb').innerHTML=h};
let bad=0;function lines(){const n=$('ta').value.split('\n').length;$('ln').innerHTML=Array.from({length:n},(_,i)=>i+1===bad?`<b>${i+1}</b>`:i+1).join('\n')+'\n\n';$('ln').scrollTop=$('ta').scrollTop}
const put=t=>{$('ta').value=t;bad=0;lines()};
function lang(py,quiet){PY=py;C=CC[py?'py':'cpp'];try{sessionStorage.setItem('koi-lang',py?'py':'cpp')}catch(e){}$('lcpp').setAttribute('aria-pressed',!py);$('lpy').setAttribute('aria-pressed',py);busy++;$('run').disabled=$('go').disabled=false;put(C[k]||first());if(py)boot();
 if(!quiet)say('',py?'<code>input()</code>으로 입력받고 <code>print()</code>로 답만 출력해요.':'<code>cin</code>으로 입력받고 <code>cout</code>으로 답만 출력해요.')}
const subs=q=>q.sub.map((s,j)=>`<li${(G[k]||[])[j]?' style="font-weight:700"':''}>(${s.p}점) ${esc(s.c)}${(G[k]||[])[j]?' ✔ 통과':''}</li>`).join('');
function show(i,move){k=i;const q=Q[i];board0();$('tg').textContent=`${i+1}번 · ${q.p}점`;$('nm').textContent=q.n;$('st').innerHTML=q.q;const li=a=>a.map(t=>`<li>${esc(t)}</li>`).join('');$('pa').innerHTML=li(q.i);$('rt').textContent=q.o;$('lm').innerHTML=li(q.lim);$('su').innerHTML=subs(q);
 $('ex').innerHTML=q.ex.map(([a,r,w],j)=>`<div class="exb"><b>예제 ${j+1}</b><div class="io"><div>입력<pre>${esc(a)}</pre></div><div>출력<pre>${esc(r)}</pre></div></div><p>${esc(w)}</p></div>`).join('');
 lang(PY);$('ta').scrollTop=$('ta').scrollLeft=0;tip0();$('sol').hidden=!SHUT();$('sol').innerHTML=SHUT()?`<h3>푸는 생각</h3><p>${q.h}</p>${q.w.split('|').map(t=>`<p>${t}</p>`).join('')}<h3>정답 코드 (C++)</h3><pre tabindex="0">${esc(q.cpp)}</pre><h3>정답 코드 (파이썬)</h3><pre tabindex="0">${esc(q.py)}</pre>`:'';
 const L=LIST(),at=L.indexOf(i);$('pv').disabled=!at;$('nx').hidden=at===L.length-1;$('fin2').hidden=at<L.length-1;if(move){$('card').scrollIntoView({block:'start'});$('nm').focus({preventScroll:true})}}
{{EXEC}}
const trim=s=>s.replace(/[ \t]+$/gm,'').trim(),WAIT=()=>PY&&!P0?'처음 한 번은 파이썬을 준비하느라 조금 걸려요. ':'';let P0=0;
async function task(f){const id=++busy;$('run').disabled=$('go').disabled=true;bad=0;lines();try{await f(()=>id!==busy)}finally{if(id===busy)$('run').disabled=$('go').disabled=false}}
const dead=r=>r.ph==='compile'||r.ph==='unsup'||r.st==='dead';
$('run').onclick=()=>task(async gone=>{const code=$('ta').value;say('',WAIT()+'실행하는 중이에요...');let h='',c='';for(const [i,[a,w]] of Q[k].ex.entries()){const r=await exec({c:code,i:a});if(gone())return;const o=r.o.trimEnd(),ok=r.st==='done'&&trim(r.o)===w;if(!ok)c='x';
  h+=dead(r)?`<h3>실행하지 못했어요</h3>${trouble(r)}`:`<h3>예제 ${i+1} ${ok?'결과가 같아요':'결과가 달라요'}</h3><div class="io"><div>나와야 할 출력<pre>${esc(w)}</pre></div><div>내 출력<pre class="my">${esc(o||'(없음)')}</pre></div></div>${r.st==='done'?'':trouble(r)}`;if(r.st!=='done')break}say(c,h)});
$('go').onclick=()=>task(async gone=>{const q=Q[k],n=k,code=$('ta').value;say('',WAIT()+'채점하는 중이에요...');const R=[];let err=null;
 for(const [j,s] of q.sub.entries()){let f=null;for(const [a,w] of s.d){const r=await exec({c:code,i:a});if(gone())return;if(dead(r))return say('x','<h3>채점하지 못했어요</h3>'+trouble(r));if(r.st!=='done'||trim(r.o)!==w){f={...r,a,w};break}}R.push(f);if(f&&f.st!=='done'&&!err)err=f;if(gone())return;say('',`채점하는 중이에요... 부분문제 ${j+1} / ${q.sub.length}`)}
 P0=1;if(!(ONE&&SHUT())){N[n]=(N[n]||0)+1;G[n]=q.sub.map((_,j)=>+(!R[j]||!!(G[n]||[])[j]))}if(!SHUT())S[n]=got(n)===q.p?1:3;save();board0();$('su').innerHTML=subs(q);const now=q.sub.reduce((a,s,j)=>a+(R[j]?0:s.p),0);
 say(now===q.p?'ok':'x',`<h3>이번 제출 ${now}점 / ${q.p}점</h3><ul class="sp">${q.sub.map((s,j)=>`<li class="${R[j]?'':'ok'}">부분문제 ${j+1} (${s.p}점): ${!R[j]?'통과':R[j].st==='done'?'틀린 답이 있어요':R[j].st==='slow'?'시간이 너무 오래 걸려요':'실행하다가 멈췄어요'}</li>`).join('')}</ul>${err?trouble(err):''}${now<got(n)?`<p>지금까지 통과한 부분문제를 모두 더한 점수는 ${got(n)}점이에요.</p>`:''}${why(R,q)}`)});
$('rs').onclick=()=>{if($('ta').value!==first()&&!confirm('지금까지 쓴 코드를 지우고 처음 코드로 돌아갈까요?'))return;busy++;$('run').disabled=$('go').disabled=false;C[k]=null;save();put(first());say('','처음 코드로 돌아왔어요.')};
{{WHY}}
{{KEYS}}
$('lcpp').onclick=()=>lang(false);$('lpy').onclick=()=>lang(true);
const step1=d=>{const L=LIST();show(L[L.indexOf(k)+d],true)};$('pv').onclick=()=>step1(-1);$('nx').onclick=()=>step1(1);
$('left').onclick=()=>{for(let L=LIST(),d=1;d<=L.length;d++){const j=L[(L.indexOf(k)+d)%L.length];if(todo(j))return show(j,true)}};
const wipe=()=>{S=[];G=[];N=[];CC={cpp:[],py:[]};RE=null};
$('again').onclick=()=>{if(!END&&!N.some(Boolean)&&!CC.cpp.some(Boolean)&&!CC.py.some(Boolean)||confirm('제출한 기록과 쓴 코드를 모두 지우고 처음부터 다시 풀까요?')){wipe();END=null;save();show(0,true)}};
Q.forEach((q,i)=>{const b=document.createElement('button');b.type='button';b.textContent=i+1;b.onclick=()=>show(i,true);$('ns').append(b)});
show(RE?RE[0]:0);
