const $=i=>document.getElementById(i),KEY='{{NAME}}',KD={N:'수와 규칙',C:'경우의 수와 논리',A:'차례대로 따라가기',D:'직접 조작하기'};
// A는 답, S는 3 답을 씀, 끝낸 뒤에는 1 맞힘 4 일부 점수 5 틀림. 새로고침해도 남고, 창을 닫으면 지워져요
let A=[],S=[],k=0,U={},END=null,step=0;try{A=JSON.parse(sessionStorage.getItem(KEY+'-a'))||[];S=JSON.parse(sessionStorage.getItem(KEY))||[];END=JSON.parse(sessionStorage.getItem(KEY+'-end'))}catch(e){}
Q.forEach((q,i)=>{const s=SOL[NO+'-'+(i+1)];if(s)[q.best,q.sol]=s});
// RE는 시험이 끝난 뒤 다시 푸는 문제 번호들(1차만). SHUT은 답을 고칠 수 없고 풀이가 보이는 때
let RE=null;try{RE=JSON.parse(sessionStorage.getItem(KEY+'-re'))}catch(e){}const SHUT=()=>!!END&&!RE,LIST=()=>RE||Q.map((_,i)=>i);
const save=()=>{try{sessionStorage.setItem(KEY,JSON.stringify(S));sessionStorage.setItem(KEY+'-a',JSON.stringify(A))}catch(e){}};
const got=i=>{const q=Q[i],a=A[i];if(a==null)return 0;return q.g?Math.round(q.p*grade(q,a)):String(a)===String(q.r)?q.p:0};
const kind=q=>KD[q.t],MARK={ok:'정답',part:'일부 점수',no:'오답','':'답 없음'},cls=i=>SHUT()?{1:'ok',4:'part',5:'no'}[S[i]]||'':S[i]?'ans':'';
const GROUPS=()=>Object.entries(KD).map(([t,n])=>({n,L:Q.map((q,i)=>q.t===t?i:-1).filter(i=>i>=0)}));
const TIP='점수가 낮은 갈래의 풀이를 읽고 다시 풀어 봐요.';
// 다시 풀 문제는 쓴 답을 지우고 시작해요
const fresh=i=>{A[i]=null;S[i]=0},todo=i=>!S[i];
const judge=()=>{Q.forEach((q,i)=>{const g=got(i);S[i]=A[i]==null?0:g===q.p?1:g?4:5});save()};
$('ky').innerHTML='<span><i style="background:#cfe2ff"></i>답을 쓴 문제</span><span><i style="background:#eef4f8"></i>아직 안 푼 문제</span><span><i style="background:#bfe6cb"></i>맞힘</span><span><i style="background:#ffe9a8"></i>일부 점수</span><span><i style="background:#ffc3b0"></i>틀림</span>';
function board0(){const L=LIST(),n=L.filter(i=>S[i]).length;$('sc').textContent=RE?`다시 푸는 ${L.length}문제 중 ${n}문제에 답을 썼어요. 다 풀면 채점하기를 눌러요.`:END?'시험을 끝냈어요. 번호를 눌러 정답과 풀이를 봐요.':`${Q.length}문제 중 ${n}문제에 답을 썼어요. 맞았는지는 시험을 끝내면 알 수 있어요.`;$('left').hidden=SHUT()||n===L.length;
 [...$('ns').children].forEach((b,i)=>{b.hidden=!L.includes(i);b.className=cls(i);b.setAttribute('aria-label',`${i+1}번 ${SHUT()?MARK[cls(i)]:S[i]?'답을 씀':'안 풂'}`);if(i===k)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})}
const put=v=>{if(SHUT())return;A[k]=v;S[k]=v==null?0:3;save();board0()};
const show1=(q,x)=>typeof x==='number'?x+(q.u||''):x;
function paint(note){const q=Q[k],v=A[k]==null?W[q.g].init(q):A[k];$('wd').className=SHUT()?'ro':'';const foc=document.activeElement&&$('wd').contains(document.activeElement)?document.activeElement.dataset.a:null;$('wd').innerHTML=W[q.g].html(q,v,U.sel);$('ms').textContent=(note?note+' ':'')+W[q.g].val(q,v).m;$('un1').disabled=q.g!=='act'||!v.length;$('un1').hidden=q.g!=='act';if(foc!=null){const e=$('wd').querySelector(`[data-a="${foc}"]`);if(e)e.focus({preventScroll:true})}}
function touch(e){const t=e.target.closest('[data-a]');if(!t||SHUT())return;const q=Q[k],v=A[k]==null?W[q.g].init(q):A[k];U.no='';const n=W[q.g].hit(q,v,t.dataset.a,U);put(empty(q,n)?null:n);paint(U.no)}
$('wd').onclick=touch;$('wd').onkeydown=e=>{if((e.key==='Enter'||e.key===' ')&&e.target.tagName.toLowerCase()==='g'){e.preventDefault();touch(e)}};
$('un1').onclick=()=>{if(SHUT()||!A[k])return;U={};const n=A[k].slice(0,-1);put(n.length?n:null);paint()};$('re1').onclick=()=>{U={};put(null);paint()};
function answer(){const q=Q[k],w=q.w.replaceAll('{best}',q.best).split('|').map(t=>`<p>${t}</p>`).join('');let h=q.g?'<h3>정답 모습</h3>':`<h3>정답</h3><p class="rt">${q.x?`<b>${q.x.indexOf(q.r)+1}번</b> `:''}<b>${show1(q,q.r)}</b></p>`;
 if(q.g){const v=q.g==='act'?q.sol.slice(0,step):q.sol;h+=(q.g==='act'?`<div class="st1"><button type="button" class="btn b" id="s0"${step?'':' disabled'}>이전 걸음</button><b>${step} / ${q.sol.length}</b><button type="button" class="btn b" id="s1"${step<q.sol.length?'':' disabled'}>다음 걸음</button></div>`:'')+`<div class="ro">${W[q.g].html(q,v)}</div><p>${W[q.g].val(q,v).m}</p>`}
 $('sol').innerHTML=h+`<h3>풀이</h3>${w}`;if($('s0')){$('s0').onclick=()=>{step--;answer()};$('s1').onclick=()=>{step++;answer()}}}
function show(i,move){k=i;U={};step=0;const q=Q[i];board0();$('tg').textContent=`${i+1}번 · ${q.p}점 · ${kind(q)}`;$('nm').textContent=q.n;$('st').innerHTML=q.q;$('qt').innerHTML=q.a;
 $('fm').hidden=!!q.x||!!q.g;$('in').value=A[i]!=null&&!q.x&&!q.g?A[i]:'';$('in').disabled=SHUT();$('un').textContent=q.u||'';$('op').hidden=!q.x;$('wd').hidden=$('ms').hidden=!q.g;$('wb').hidden=!q.g||SHUT();
 $('op').innerHTML=q.x?q.x.map((x,j)=>`<button type="button" class="btn b${SHUT()?x===q.r?' ok':A[i]===x?' x':'':''}" aria-pressed="${A[i]===x}"${SHUT()?' disabled':''}><i>${j+1}</i><span>${show1(q,x)}</span></button>`).join(''):'';
 [...$('op').children].forEach((b,j)=>b.onclick=()=>{put(A[k]===q.x[j]?null:q.x[j]);[...$('op').children].forEach((c,m)=>c.setAttribute('aria-pressed',A[k]===q.x[m]))});
 if(q.g)paint();$('fb').className=SHUT()?cls(i)==='ok'?'ok':'x':'';$('fb').textContent=SHUT()?`${MARK[cls(i)]} · ${q.p}점 중 ${got(i)}점`:q.g?rule(q)+' 만든 모습은 저절로 저장돼요.':q.x?'하나를 골라요. 다시 누르면 취소돼요.':'답을 숫자로 써요. 쓰는 대로 저장돼요.';
 $('sol').hidden=!SHUT();if(SHUT())answer();else $('sol').innerHTML='';
 const L=LIST(),at=L.indexOf(i);$('pv').disabled=!at;$('nx').hidden=at===L.length-1;$('fin2').hidden=at<L.length-1;if(move){$('card').scrollIntoView({block:'start'});$('nm').focus({preventScroll:true})}}
$('fm').onsubmit=e=>e.preventDefault();$('in').oninput=()=>{const t=$('in').value.replace(/[^0-9]/g,'');put(t?+t:null)};
const step1=d=>{const L=LIST();show(L[L.indexOf(k)+d],true)};$('pv').onclick=()=>step1(-1);$('nx').onclick=()=>step1(1);
$('left').onclick=()=>{for(let L=LIST(),d=1;d<=L.length;d++){const j=L[(L.indexOf(k)+d)%L.length];if(!S[j])return show(j,true)}};
const wipe=()=>{A=[];S=[];RE=null};
$('again').onclick=()=>{if(!END&&!S.some(Boolean)||confirm('쓴 답을 모두 지우고 처음부터 다시 풀까요?')){wipe();END=null;save();show(0,true)}};
Q.forEach((q,i)=>{const b=document.createElement('button');b.type='button';b.textContent=i+1;b.onclick=()=>show(i,true);$('ns').append(b)});
show(RE?RE[0]:END?0:Math.max(0,Q.findIndex((q,i)=>!S[i])));
