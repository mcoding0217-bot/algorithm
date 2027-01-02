let ticket=tab.get("lp-teacher"),L=[],now=0,open=null,sure=null,msg="",bad=false,sort="late";
const days=s=>{if(!s.studied)return null;const d=t=>Math.floor((Date.parse(t)+9*36e5)/864e5);return d(now)-d(s.studied)},ago=s=>{const d=days(s);return d==null?"아직 안 함":d<=0?"오늘":d===1?"어제":d+"일 전"};
const data=s=>({...EMPTY(),...s.data}),info=s=>{const S=data(s),p=pathOf(S),c=currentOf(S);return{S,p,c,n:p.filter(v=>S.done[v.id]).length,box:boxOf(S),solved:Object.keys(S.solved).length,first:p.find(v=>S.done[v.id]!==2)}};
// 부모님 공지: 단계의 수업을 모두 지나왔고 그 가운데 학생이 직접 공부한 것이 있으면 마친 단계로 본다
const ends=s=>{const S=data(s);return S.lang?stages.map((_,i)=>i).filter(i=>{const v=pathOf(S).filter(x=>x.st===i);return v.every(x=>S.done[x.id])&&v.some(x=>S.done[x.id]===1)}):[]};
const keyOf=(s,i)=>data(s).lang+i,md=d=>`${+d.slice(5,7)}월 ${+d.slice(8)}일`,eul=w=>{const c=w.charCodeAt(w.length-1)-0xac00;return c>=0&&c<11172&&c%28?"을":"를"};
let note=null,draft={};      // note: 펼친 공지 "학생번호:단계", draft: 선생님이 고친 글과 고른 모습
function noteBox(s,i){const k=s.id+":"+i,d=draft[k]??={look:[],text:null},sent=(s.told||{})[keyOf(s,i)];return`<div class="more"><h3 style="margin-top:0">칭찬과 부탁 고르기</h3><div class="chips">${LOOK.map((t,x)=>`<button data-chip="${x}" aria-pressed="${d.look.includes(x)}">${d.look.includes(x)?"✔ ":""}${t}</button>`).join("")}</div><label>부모님께 보낼 글 (바로 고쳐 쓸 수 있어요)<textarea id="letter" rows="16">${esc(d.text??letter(s,i,d.look))}</textarea></label><p><small>별명은 학생 이름으로 바꿔 보내세요. 푼 문제 수는 학생이 "풀었어요"를 누른 기록이에요.</small></p><div class="line"><button class="main" data-do="copy">글 복사하기</button>${sent?`<span>${md(sent)}에 보냈어요.</span><button data-do="untold">안 보낸 것으로 되돌리기</button>`:'<button class="soft" data-do="told">부모님께 보냈어요</button>'}<button data-note="${k}">닫기</button></div></div>`}
const noteRow=(s,i)=>{const k=s.id+":"+i;return`<div class="join"><span><b>${esc(s.nick)}</b> ${stages[i][0]} ${esc(stageName(data(s),i))} 마침</span><button class="main" data-note="${k}" aria-expanded="${note===k}">${note===k?"공지 닫기":"공지 보기"}</button></div>${note===k?noteBox(s,i):""}`};
const list=ps=>ps.map(p=>`${P[p][0]} <a href="${P[p][3]}" target="_blank" rel="noopener">${P[p][1]} ${esc(P[p][2])}</a>`).join(", ");
function detail(s){const{S,p,c,n,box,first}=info(s),from=S.start==="none"?"처음 배워요":S.start==="teacher"?"선생님이 정함":S.start?`${esc((p.find(v=>v.id===S.start)||{name:"?"}).name)}까지 알아요 (학생이 고름)`:"아직 안 고름";return`<div class="more"><p><b>${esc(s.nick)}</b> (아이디 ${esc(s.uid)}) · ${LANG[S.lang]||"언어를 아직 안 골랐어요"} · ${p.length}개 중에 ${n}개 마침</p><p>지금 차례: <b>${c?`${stages[c.st][0]} ${esc(c.name)}`:"모두 마침"}</b></p><p>시작한 곳: <b>${from}</b></p>
<details${box.length&&count(box)<13?" open":""}><summary>나의 문제모음 ${count(box)}개</summary>${box.length?box.map(x=>`<p><b>${esc(x.v.name)}</b>: ${list(x.ps)}</p>`).join(""):"<p>모인 문제가 없어요.</p>"}</details>
${ends(s).filter(i=>(s.told||{})[keyOf(s,i)]).length?`<details${ends(s).some(i=>note===s.id+":"+i)?" open":""}><summary>보낸 부모님 공지</summary>${ends(s).filter(i=>s.told[keyOf(s,i)]).map(i=>noteRow(s,i)).join("")}</details>`:""}
<div class="line"><label>시작할 수업<select id="start">${stages.map((t,i)=>`<optgroup label="${t[0]} ${esc(stageName(S,i))}">${p.filter((v,j)=>v.st===i&&(S.lang||!j||p[j-1].st!==i)).map(v=>`<option value="${esc(v.id)}"${v===first?" selected":""}>${S.lang?esc(v.name):t[0]}부터</option>`).join("")}</optgroup>`).join("")}</select></label><button class="soft" data-do="start">시작할 곳 정하기</button></div><p><small>앞 수업은 아는 것으로 표시해요. 건너뛴 수업의 문제는 문제모음에 넣지 않아요. 선생님이 정하면 학생에게 다시 묻지 않아요.</small></p>
<div class="line"><label>별명<input id="nick" maxlength="12" value="${esc(s.nick)}"></label><button class="soft" data-do="nick">별명 바꾸기</button></div>
<div class="line"><label>새 비밀번호 (6글자 이상)<input id="pass" maxlength="100" autocomplete="off"></label><button class="soft" data-do="pass">비밀번호 바꾸기</button></div>
<div class="line">${sure===s.id?`<span>정말 지울까요? 기록도 함께 사라지고 되돌릴 수 없어요.</span><button class="bad" data-do="remove">네, 지울게요</button><button data-do="no">아니요</button>`:`<button class="bad" data-do="ask">학생 지우기</button>`}</div></div>`}
function draw(){
  $("say").innerHTML=msg?`<p class="note ${bad?"bad":"party"}">${esc(msg)}</p>`:"";
  if(!LP.url){$("main").innerHTML='<section class="card"><h2>준비 중이에요</h2></section>';return}
  if(!ticket){$("who").innerHTML="";$("main").innerHTML='<section class="card"><h2>선생님 로그인</h2><form id="login"><label>비밀번호<input name="pass" type="password" required maxlength="200" autocomplete="current-password"></label><button class="next">들어가기</button></form></section>';return}
  $("who").innerHTML='<button data-do="list">새로 고침</button><button data-do="out">로그아웃</button>';
  const w=L.filter(s=>!s.ok),a=L.filter(s=>s.ok).map(s=>({s,i:info(s)}));
  a.sort(sort==="late"?(x,y)=>(days(y.s)??1e6)-(days(x.s)??1e6):sort==="far"?(x,y)=>y.i.n/y.i.p.length-x.i.n/x.i.p.length:(x,y)=>x.s.nick.localeCompare(y.s.nick,"ko"));
  const N=L.filter(s=>s.ok).flatMap(s=>ends(s).filter(i=>!(s.told||{})[keyOf(s,i)]).map(i=>noteRow(s,i)));
  $("main").innerHTML=`${N.length?`<section class="card party"><h2>부모님께 보낼 공지 ${N.length}개</h2><p>단계를 마친 학생이에요. 글을 확인하고 복사해서 보내 주세요.</p>${N.join("")}</section>`:""}${w.length?`<section class="card"><h2>가입 신청 ${w.length}명</h2><p>아는 학생만 승인해 주세요.</p>${w.map(s=>`<div class="join"><span><b>${esc(s.nick)}</b> (아이디 ${esc(s.uid)})</span>${sure===s.id?`<span>신청을 지울까요?</span><button class="bad" data-do="remove" data-id="${s.id}">네, 지울게요</button><button data-do="no">아니요</button>`:`<button class="main" data-do="ok" data-id="${s.id}">승인</button><button data-do="ask" data-id="${s.id}">거절</button>`}</div>`).join("")}</section>`:""}
<section class="card"><h2>학생 ${a.length}명</h2>${a.length?`<div class="line"><label>보는 순서<select id="sort">${[["late","오래 쉰 학생 먼저"],["far","많이 나간 학생 먼저"],["name","별명 순서"]].map(([k,t])=>`<option value="${k}"${k===sort?" selected":""}>${t}</option>`).join("")}</select></label></div><div class="st head"><span>별명</span><span>지금 차례</span><span>마친 수업</span><span>문제모음</span><span>마지막 공부</span></div>${a.map(({s,i})=>`<button class="st" data-open="${s.id}" aria-expanded="${open===s.id}"><b>${esc(s.nick)}</b><span>${i.S.lang?i.c?`${stages[i.c.st][0]} ${esc(i.c.name)}`:"모두 마침":"시작 전"}</span><span>${i.n}/${i.p.length}</span><span>${count(i.box)}개</span><span class="${days(s)>=7?"late":""}">${ago(s)}</span></button>${open===s.id?detail(s):""}`).join("")}`:"<p>아직 승인한 학생이 없어요.</p>"}</section>`}
async function ask(op,args={},done=""){try{const r=await rpc("lp_teacher",{ticket,op,args});if(r.error==="login"){tab.set("lp-teacher",null);ticket=null;msg="다시 로그인해 주세요.";bad=true}else if(r.error){msg=ERR[r.error]||"다시 해 봐 주세요.";bad=true}else{L=r.students;now=r.now;msg=done;bad=false}}catch{msg=NET;bad=true}draw()}
// 앞 수업 이름: 다른 언어의 앞 단계 수업도 넣어 두면 학생이 나중에 언어를 고르거나 바꿔도 맞는다. 언어를 모르면 C언어 학생의 "C++로 건너가기"는 남긴다
const before=(S,v)=>[...new Set([...Object.values(paths).flat().filter(x=>x.st<v.st&&x.id!=="bridge"),...(S.lang?pathOf(S).slice(0,pathOf(S).indexOf(v)):[])].map(x=>x.id))];
document.addEventListener("click",e=>{const b=e.target.closest("button");if(!b||b.form)return;const d=b.dataset,id=+d.id||open,s=L.find(x=>x.id===id);msg="";
  if(d.open){open=open===+d.open?null:+d.open;sure=null;return draw()}
  if(d.note){note=note===d.note?null:d.note;return draw()}
  if(note&&(d.chip||["copy","told","untold"].includes(d.do))){const[sid,i]=note.split(":").map(Number),t=L.find(x=>x.id===sid),f=draft[note],y=scrollY;
    if(d.chip){const x=+d.chip,old=letter(t,i,f.look),mine=$("letter").value;f.look=f.look.includes(x)?f.look.filter(z=>z!==x):[...f.look,x].sort();
      f.text=mine===old?null:toggleLine(mine,x,f.look.includes(x));
      draw();scrollTo(0,y);return document.querySelector(`[data-chip="${x}"]`).focus({preventScroll:true})}
    if(d.do==="copy"){const e=$("letter"),yes=()=>b.textContent="✔ 복사했어요";e.focus({preventScroll:true});e.select();let did=false;try{did=document.execCommand("copy")}catch{}
      if(did)yes();else{b.textContent="Ctrl+C를 눌러 복사해 주세요";navigator.clipboard?.writeText(e.value).then(yes,()=>{})}return}
    const on=d.do==="told";b.disabled=true;if(on)note=null;return ask("told",{id:sid,key:keyOf(t,i),on},on?`${t.nick} 학생의 공지를 보낸 것으로 표시했어요.`:"되돌렸어요.")}
  if(d.do==="ask"){sure=id;return draw()}if(d.do==="no"){sure=null;return draw()}
  if(d.do==="out"){pass(0);rpc("lp_logout",{ticket}).catch(()=>{});tab.set("lp-teacher",null);ticket=null;L=[];open=note=null;draft={};return draw()}
  if(d.do==="list")return ask("list");if(!d.do)return;b.disabled=true;
  if(d.do==="ok")ask("ok",{id},`${s.nick} 학생을 승인했어요.`);
  if(d.do==="remove"){sure=null;if(open===id)open=null;ask("remove",{id},`${s.nick} 학생을 지웠어요.`)}
  if(d.do==="nick")ask("nick",{id,nick:$("nick").value},"별명을 바꿨어요.");
  if(d.do==="pass")ask("pass",{id,pass:$("pass").value},`${s.nick} 학생의 비밀번호를 바꿨어요. 학생에게 알려 주세요.`);
  if(d.do==="start"){const S=data(s),v=pathOf(S).find(x=>x.id===$("start").value);ask("start",{id,ids:before(S,v)},`${s.nick} 학생은 ${S.lang?v.name:stages[v.st][0]}부터 시작해요.`)}});
document.addEventListener("input",e=>{if(e.target.id==="letter")draft[note].text=e.target.value});
document.addEventListener("change",e=>{if(e.target.id==="sort"){sort=e.target.value;draw()}});
document.addEventListener("submit",async e=>{e.preventDefault();const b=e.target.querySelector("button");b.disabled=true;
  try{const r=await rpc("lp_tlogin",{pass:new FormData(e.target).get("pass")});if(r.error){msg=r.error==="wrong"?"비밀번호가 맞지 않아요.":ERR[r.error]||NET;bad=true;return draw()}ticket=r.token;tab.set("lp-teacher",ticket);pass(1);ask("list")}catch{msg=NET;bad=true;draw()}});
ticket&&LP.url?ask("list"):draw();
