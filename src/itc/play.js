const $=i=>document.getElementById(i),KEY='{{NAME}}';
// A는 답, S는 3 답을 씀, 끝낸 뒤에는 1 맞힘 5 틀림. 새로고침해도 남고, 창을 닫으면 지워져요
let A=[],S=[],k=0,END=null;try{A=JSON.parse(sessionStorage.getItem(KEY+'-a'))||[];S=JSON.parse(sessionStorage.getItem(KEY))||[];END=JSON.parse(sessionStorage.getItem(KEY+'-end'))}catch(e){}
// end.js가 쓰는 이름. 틀린 문제만 다시 풀기(REDO)는 정보올림피아드 1차에서만 켜져 있다
let RE=null;const SHUT=()=>!!END,fresh=()=>{},todo=i=>!S[i];
const save=()=>{try{sessionStorage.setItem(KEY,JSON.stringify(S));sessionStorage.setItem(KEY+'-a',JSON.stringify(A))}catch(e){}};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'),tidy=s=>s.trim().replace(/\s+/g,' ');
const got=i=>{const q=Q[i],a=A[i];return a!=null&&(q.x.length?a===q.r:tidy(a)===tidy(q.r))?q.p:0};
const kind=q=>KD[q.c],MARK={ok:'정답',no:'오답','':'답 없음'},cls=i=>END?{1:'ok',5:'no'}[S[i]]||'':S[i]?'ans':'';
const GROUPS=()=>Object.entries(KD).map(([t,n])=>({n,L:Q.map((q,i)=>q.c===t?i:-1).filter(i=>i>=0)}));
const TIP='점수가 낮은 갈래의 풀이를 읽고, 코드를 종이에 한 줄씩 따라 써 봐요.';
const judge=()=>{Q.forEach((q,i)=>{S[i]=A[i]==null?0:got(i)?1:5});save()};
$('ky').innerHTML='<span><i style="background:#cfe2ff"></i>답을 쓴 문제</span><span><i style="background:#eef4f8"></i>아직 안 푼 문제</span><span><i style="background:#bfe6cb"></i>맞힘</span><span><i style="background:#ffc3b0"></i>틀림</span>';
function board0(){const n=S.filter(Boolean).length;$('sc').textContent=END?'시험을 끝냈어요. 번호를 눌러 정답과 풀이를 봐요.':`${Q.length}문제 중 ${n}문제에 답을 썼어요. 맞았는지는 시험을 끝내면 알 수 있어요.`;$('left').hidden=!!END||n===Q.length;
 [...$('ns').children].forEach((b,i)=>{b.className=cls(i);b.setAttribute('aria-label',`${i+1}번 ${END?MARK[cls(i)]:S[i]?'답을 씀':'안 풂'}`);if(i===k)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})}
const put=v=>{if(END)return;A[k]=v;S[k]=v==null?0:3;save();board0()};
function show(i,move){k=i;const q=Q[i],n=q.x.length;board0();$('tg').textContent=`${i+1}번 · ${q.p}점 · ${kind(q)}`;$('nm').textContent=END?q.n:`문제 ${i+1}`;$('st').innerHTML=q.q;$('si').hidden=!q.i;$('ip').textContent=q.i;$('cc').textContent=q.s;$('cc').hidden=$('ch').hidden=!q.s;$('cc').scrollLeft=0;
 $('fm').hidden=!!n;$('in').value=n||A[i]==null?'':A[i];$('in').disabled=!!END;$('op').hidden=!n;
 $('op').innerHTML=q.x.map((x,j)=>`<button type="button" class="btn b${END?x===q.r?' ok':A[i]===x?' x':'':''}" aria-pressed="${A[i]===x}"${END?' disabled':''}><i>${j+1}</i><span>${esc(x)}</span></button>`).join('');
 [...$('op').children].forEach((b,j)=>b.onclick=()=>{put(A[k]===q.x[j]?null:q.x[j]);[...$('op').children].forEach((c,m)=>c.setAttribute('aria-pressed',A[k]===q.x[m]))});
 $('fb').className=END?cls(i)==='ok'?'ok':'x':'';$('fb').textContent=END?`${MARK[cls(i)]} · ${q.p}점 중 ${got(i)}점`:n?'하나를 골라요. 다시 누르면 취소돼요.':'화면에 나오는 그대로 써요. 값이 여러 개면 똑같이 띄어 써요. 큰 글자와 작은 글자도 구별해요.';
 $('sol').hidden=!END;$('sol').innerHTML=END?`<h3>정답</h3><p class="rt">${n?`<b>${q.x.indexOf(q.r)+1}번</b> `:''}<b class="pw">${esc(q.r)}</b></p><h3>풀이</h3><p>${q.w}</p>`:'';
 $('pv').disabled=!i;$('nx').hidden=i===Q.length-1;$('fin2').hidden=i<Q.length-1;if(move){$('card').scrollIntoView({block:'start'});$('nm').focus({preventScroll:true})}}
$('fm').onsubmit=e=>e.preventDefault();$('in').oninput=()=>put(tidy($('in').value)?$('in').value:null);
$('pv').onclick=()=>show(k-1,true);$('nx').onclick=()=>show(k+1,true);
$('left').onclick=()=>{for(let d=1;d<=Q.length;d++){const j=(k+d)%Q.length;if(!S[j])return show(j,true)}};
const wipe=()=>{A=[];S=[]};
$('again').onclick=()=>{if(!END&&!S.some(Boolean)||confirm('쓴 답을 모두 지우고 처음부터 다시 풀까요?')){wipe();END=null;save();show(0,true)}};
Q.forEach((q,i)=>{const b=document.createElement('button');b.type='button';b.textContent=i+1;b.onclick=()=>show(i,true);$('ns').append(b)});
show(END?0:Math.max(0,Q.findIndex((q,i)=>!S[i])));
