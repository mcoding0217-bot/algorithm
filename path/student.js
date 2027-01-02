let S=EMPTY(),me=null,ticket=tab.get("lp-ticket")||local.get("lp-ticket"),view="today",look=null,msg="",bad=false,form="login",keepUid="",lvl=null,last=null,sending=false,offline=false;
// 아직 서버에 안 보낸 일은 기기에 적어 두었다가 이어서 보낸다
const qkey=()=>"lp-q-"+me.uid,queue=()=>{try{return JSON.parse(local.get(qkey()))||[]}catch{return[]}},setQueue=q=>local.set(qkey(),q.length?JSON.stringify(q):null);
const apply=(d,q)=>{for(const e of q)e.k==="lang"?(d.lang!==e.id&&d.start!=="teacher"&&(d.start=""),d.lang=e.id):e.k==="start"?(d.start=e.id,d.done=Object.fromEntries([...e.ids.map(x=>[x,2]),...Object.entries(d.done).filter(x=>x[1]===1)])):e.on?d[e.k][e.id]=1:delete d[e.k][e.id];return d};
function put(k,id,on=true,ids){const e=ids?{k,id,ids}:{k,id,on};e.n=Math.random().toString(36).slice(2);apply(S,[e]);setQueue([...queue(),e]);send()}
async function send(){if(sending||!me)return;sending=true;const was=offline;
  try{while(me&&queue().length){const q=queue().slice(0,200),r=await rpc("lp_me",{ticket,ev:q});if(r.error){leave(r.error==="login"?"시간이 오래 지났어요. 다시 로그인해 주세요.":"");break}
    const done=new Set(q.map(e=>e.n));setQueue(queue().filter(e=>!done.has(e.n)));S=apply({...EMPTY(),...r.data},queue())}offline=false}catch{offline=true}
  sending=false;if(was!==offline)draw()}
addEventListener("online",send);setInterval(()=>offline&&send(),15000);
// 로그인한 탭이 열려 있으면 새 탭에서 다시 로그인하지 않도록 입장표를 넘겨받는다
const BC="BroadcastChannel"in window?new BroadcastChannel("lp-ticket"):null;
BC&&BC.addEventListener("message",e=>{if(e.data==="ask"&&ticket&&me)BC.postMessage({ticket})});
const fromTab=()=>new Promise(r=>{if(!BC)return r(null);const k=setTimeout(r,400,null);BC.addEventListener("message",e=>{if(e.data.ticket){clearTimeout(k);r(e.data.ticket)}});BC.postMessage("ask")});
function leave(m=""){pass(0);tab.set("lp-ticket",null);local.set("lp-ticket",null);me=ticket=null;S=EMPTY();view="today";look=lvl=last=null;msg=m;bad=!!m;form="login";draw()}
function enter(r){pass(1,local.get("lp-ticket")?30:0);me={uid:r.uid,nick:r.nick};S=apply({...EMPTY(),...r.data},queue());if(queue().length)send()}
function prob(p,keep){const[a,n,t,u,own]=P[p];return`<li class="p"><span><b class="${a==="백준"?"B":"J"}">${a} ${n}</b><a href="${u}" target="_blank" rel="noopener">${esc(t)}</a>${own?` <small><a href="${SITE+own}/" target="_blank" rel="noopener">풀이 보기</a></small>`:""}</span>${keep&&!S.solved[p]?`<button data-keep="${p}" aria-pressed="${!!S.keep[p]}">${S.keep[p]?"✔ 담았어요":"문제모음에 담기"}</button>`:""}<button data-solve="${p}" aria-pressed="${!!S.solved[p]}">${S.solved[p]?"✔ 풀었어요":"풀었어요"}</button></li>`}
const go=(k,t)=>`<a class="go" href="${SITE+k}/">${esc(t)}</a>`,boxN=()=>count(boxOf(S));
function today(){
  const L=pathOf(S),cur=currentOf(S),v=L.find(x=>x.id===look)||cur;
  if(!v)return`<section class="card"><h2>🎉 끝까지 모두 마쳤어요!</h2><p>${boxN()?`나의 문제모음에 문제가 ${boxN()}개 있어요. 하나씩 다시 풀어 봐요.`:"문제도 모두 풀었어요. 정말 대단해요!"}</p></section>`;
  const i=L.indexOf(v),nx=L.find(x=>x!==v&&!S.done[x.id]),n=L.filter(x=>S.done[x.id]).length,known=L.filter(x=>S.done[x.id]===2).length,past=S.done[v.id],ahead=!past&&v!==cur,left=v.must.filter(p=>!S.solved[p]).length;let k=0;const no=()=>"①②③④"[k++];
  const first=i&&L[i-1].st!==v.st&&v===cur&&S.done[L[i-1].id]===1;
  return`<p><b>${L.length}개 중에 ${n}개를 지나왔어요</b>${known?` <small>(이미 아는 수업 ${known}개)</small>`:""}</p><div class="bar"><i style="width:${n/L.length*100}%"></i></div>
${first?`<section class="card party"><h3 style="margin-top:0">🎉 ${stages[L[i-1].st][0]}를 마쳤어요!</h3><p>${boxN()?`나의 문제모음에 문제가 ${boxN()}개 있어요. 지금 풀어도 되고, 나중에 풀어도 돼요.`:"안 푼 문제가 하나도 없어요. 최고예요!"}</p>${boxN()?'<button data-view="box">나의 문제모음 보기</button>':""}</section>`:""}
<section class="card"><div class="tag">${stages[v.st][0]} · ${esc(stageName(S,v.st))}</div><h2>${past?"다시 보기: ":ahead?"미리 보기: ":"지금은 "}${esc(v.name)}${past||ahead?"":" 차례예요"}</h2>
${v.lesson.length?`<h3>${no()} ${v.lesson[0][1]==="수업 보기"||v.id==="bridge"?"수업 보기":"열어 보기"}</h3>${v.lesson.map(x=>go(...x)).join("")}`:""}
${v.memo?`<p>${esc(v.memo)}</p>`:""}
${v.check.length?`<h3>${no()} 확인문제 풀기</h3>${v.check.map(x=>go(...x)).join("")}`:""}
${v.must.length?`<h3>${no()} 문제 풀기</h3><p class="note">꼭 문제를 다 풀지 않아도 됩니다. 그래도 문제는 한번씩 읽어보고 넘어가세요.</p><ul>${v.must.map(p=>prob(p)).join("")}</ul>${S.lang==="py"&&v.st?'<p><small>시간 초과가 나오면 언어를 PyPy3로 골라서 다시 내 봐요.</small></p>':""}`:""}
${v.more.length?`<details${v.more.some(p=>S.keep[p]||S.solved[p])?" open":""}><summary>더 풀 문제 ${v.more.length}개 (하고 싶은 사람만)</summary><ul>${v.more.map(p=>prob(p,1)).join("")}</ul></details>`:""}
${past||ahead?`<button class="next" data-back>지금 할 공부로 돌아가기</button>`:`<button class="next" data-next>${nx?`다음으로: ${esc(nx.name)} →`:"모두 마쳤어요!"}</button>${left?`<p class="mid sub">안 푼 문제 ${left}개는 나의 문제모음에 들어가요.</p>`:""}`}</section>`}
function road(){const L=pathOf(S),cur=currentOf(S);return stages.map((s,i)=>`<section class="card road"><div class="tag">${s[0]}</div><h2 style="font-size:28px;margin-bottom:10px">${esc(stageName(S,i))}</h2>${L.map((v,j)=>v.st!==i?"":`<button data-look="${esc(v.id)}" class="${S.done[v.id]?"ok":v===cur?"now":""}"><span class="n">${S.done[v.id]?"✔":j+1}</span>${esc(v.name)}${v===cur?" (지금)":""}${S.done[v.id]===2?"<em>알아요</em>":v.must.length?`<em>${v.must.filter(p=>S.solved[p]).length}/${v.must.length} 문제</em>`:""}</button>`).join("")}</section>`).join("")+`<section class="card"><p>지금 배우는 언어: <b>${LANG[S.lang]}</b></p><button class="soft" data-view="lang">언어 바꾸기</button> <button class="soft" data-view="level">시작하는 곳 바꾸기</button></section>`}
function boxView(){const b=boxOf(S),all=pathOf(S).flatMap(v=>[...v.must,...v.more]).filter(p=>S.solved[p]);return`<section class="card"><h2>나의 문제모음</h2><p>풀지 않고 넘어간 문제가 여기에 모여요. 풀고 나서 "풀었어요"를 누르면 빠져요.</p>${b.length?b.map(({v,ps})=>`<h3>${esc(v.name)}</h3><ul>${ps.map(p=>prob(p,S.keep[p])).join("")}</ul>`).join(""):'<p class="note">지금은 모인 문제가 없어요.</p>'}</section>${all.length?`<section class="card"><details><summary>지금까지 푼 문제 ${all.length}개</summary><ul>${all.map(p=>prob(p)).join("")}</ul></details></section>`:""}`}
const pick=()=>`<section class="card"><h2>어떤 언어로 ${S.lang?"바꿀까요":"시작할까요"}?</h2><p>${S.lang?"언어를 바꿔도 지금까지 한 기록은 지워지지 않아요.":"모르면 선생님께 물어봐요."}</p><div class="pick">${Object.entries(LANG).map(([k,t])=>`<button data-lang="${k}">${t}</button>`).join("")}</div></section>`;
// 어디까지 아는지 묻기: 단계 고르기 -> 그 단계에서 마지막으로 아는 수업 고르기 -> 확인
function level(){const L=pathOf(S);
  if(last){const i=last==="none"?-1:L.findIndex(v=>v.id===last),nx=L.slice(i+1).find(v=>S.done[v.id]!==1);return`<section class="card"><h2>${i<0?"처음부터 시작해요!":`${esc(L[i].name)}까지 알고 있어요`}</h2><p class="note">${nx?`<b>${stages[nx.st][0]} ${esc(nx.name)}</b>부터 공부해요.`:"모든 수업을 알고 있어요. 코딩 길잡이를 다 마친 것으로 표시해요."}</p>${i<0?"":'<p>아는 수업도 "전체 길"에서 언제든 다시 볼 수 있어요.</p>'}<button class="next" data-start>시작하기</button><p class="mid"><button data-redo>다시 고르기</button></p></section>`}
  if(lvl!=null)return`<section class="card road"><div class="tag">${stages[lvl][0]} · ${esc(stageName(S,lvl))}</div><h2>마지막으로 아는 것은 무엇인가요?</h2><p>혼자서 할 수 있는 것 중에 가장 아래에 있는 것을 눌러요.</p>${L.filter(v=>v.st===lvl).map(v=>`<button data-last="${esc(v.id)}"><span class="n">${L.indexOf(v)+1}</span>${esc(v.name)}</button>`).join("")}<p class="mid"><button data-redo>단계 다시 고르기</button></p></section>`;
  return`<section class="card road"><h2>어디까지 알고 있나요?</h2><p>아는 곳 다음부터 시작해요. 잘 모르겠으면 선생님께 물어봐요.</p><button class="next" data-last="none">처음 배워요</button><h3>배운 적이 있어요. 어느 단계까지 배웠나요?</h3>${stages.map((s,i)=>{const a=L.filter(v=>v.st===i).slice(0,4).map(v=>v.name).join(", ");return`<button data-lvl="${i}"><span class="n">${i+1}</span><span><b>${esc(stageName(S,i))}</b><br><small>${esc(a)} …</small></span></button>`}).join("")}</section>`}
const showPw='<label class="ck"><input type="checkbox" data-show>비밀번호 보기</label>';
const auth=()=>form==="sent"?`<section class="card party"><h2>신청했어요!</h2><p>선생님이 승인하면 로그인할 수 있어요. 아이디 <b>${esc(keepUid)}</b>를 잊지 마세요.</p><button data-form="login">로그인 화면으로</button></section>`:form==="join"?`<section class="card"><h2>회원가입</h2><form id="join"><label>아이디 (영어 소문자와 숫자, 4~16글자)<input name="uid" required minlength="4" maxlength="16" pattern="[A-Za-z0-9]+" autocomplete="username" autocapitalize="none" spellcheck="false"></label><label>별명 (선생님이 알아볼 수 있게)<input name="nick" required maxlength="12" autocomplete="off"></label><label>비밀번호 (6글자 이상)<input name="pass" type="password" required minlength="6" maxlength="100" autocomplete="new-password"></label><label>비밀번호 한 번 더<input name="again" type="password" required maxlength="100" autocomplete="new-password"></label>${showPw}<p class="note">다른 사이트에서 쓰는 비밀번호는 쓰지 마세요. 전화번호나 주소도 적지 마세요.</p><button class="next">가입 신청하기</button></form><p class="mid"><button data-form="login">로그인으로 돌아가기</button></p></section>`
:`<section class="card"><h2>로그인</h2><form id="login"><label>아이디<input name="uid" required maxlength="16" value="${esc(keepUid)}" autocomplete="username" autocapitalize="none" spellcheck="false"></label><label>비밀번호<input name="pass" type="password" required maxlength="100" autocomplete="current-password"></label>${showPw}<label class="ck"><input type="checkbox" name="stay">내 컴퓨터예요. 계속 로그인해 둘래요</label><button class="next">로그인</button></form><p class="mid">처음 왔나요? <button class="soft" data-form="join">회원가입</button></p><p class="mid sub">비밀번호를 잊었으면 선생님께 말해 주세요.</p></section>`;
// 첫 화면의 "이어서 공부하기"에 보여 줄 말
function note(){const c=S.lang&&currentOf(S);local.set("lp-now",me&&JSON.stringify({nick:me.nick,text:!S.lang?"어떤 언어로 시작할지 골라 봐요.":!S.start?"어디까지 아는지 알려 주세요.":c?`지금은 ${c.name} 차례예요.`:"모든 수업을 마쳤어요. 정말 대단해요!"}))}
// 수업 끝의 "다 봤어요"를 누르고 왔을 때: 남은 것이 있으면 그것을, 없으면 다음 수업을 보여 준다
let seen=new URLSearchParams(location.search).get("seen");
function arrive(){const k=seen,c=S.lang&&S.start&&currentOf(S);seen=null;if(!k||!c)return;const has=v=>[...v.lesson,...v.check].map(x=>x[0]).indexOf(k),i=has(c);view="today";look=null;bad=false;
  if(i<0){const v=pathOf(S).find(v=>has(v)>=0);msg=v&&S.done[v.id]?"이미 지나온 수업이에요. 지금 할 공부를 이어서 해요.":"지금 할 공부를 이어서 해요.";return}
  if(i<c.lesson.length+c.check.length-1)msg=i+1<c.lesson.length?"잘했어요! 다음 수업도 열어 봐요.":"잘했어요! 이제 확인문제를 풀어 봐요.";
  else if(c.must.some(p=>!S.solved[p]))msg="잘했어요! 이제 아래 문제를 한번씩 읽어 봐요.";
  else{put("done",c.id);msg=`${c.name}까지 마쳤어요! 다음 공부예요.`}}
addEventListener("pageshow",e=>e.persisted&&location.reload());
function draw(){note();
  $("say").innerHTML=(offline?'<p class="note bad">인터넷이 끊겼어요. 기록은 이 기기에 적어 두었다가 다시 이어지면 저장해요.</p>':"")+(msg?`<p class="note ${bad?"bad":"party"}">${esc(msg)}</p>`:"");
  $("nav").innerHTML=$("who").innerHTML="";
  if(!LP.url){$("main").innerHTML='<section class="card"><h2>준비 중이에요</h2><p>곧 만나요!</p></section>';return}
  if(!me){$("main").innerHTML=auth();return}
  $("who").innerHTML=`<span>안녕하세요, <b>${esc(me.nick)}</b>님!</span><button data-out>로그아웃</button>`;
  if(!S.lang){$("main").innerHTML=pick();return}
  if(!S.start){$("main").innerHTML=level();return}
  const n=boxN();$("nav").innerHTML=[["today","지금 할 공부"],["road","전체 길"],["box",`나의 문제모음${n?" "+n:""}`]].map(([k,t])=>`<button data-view="${k}" aria-pressed="${view===k}">${t}</button>`).join("");
  $("main").innerHTML={today,road,box:boxView,lang:pick,level}[view]()}
document.addEventListener("click",async e=>{const b=e.target.closest("button");if(!b||b.form)return;const d=b.dataset;let top=1;msg="";bad=false;
  if(d.form)form=d.form;
  else if("out"in d){await send();if(offline&&queue().length){msg="아직 저장하지 못한 기록이 있어요. 인터넷이 이어진 뒤에 로그아웃해 주세요.";bad=true}else{rpc("lp_logout",{ticket}).catch(()=>{});return leave()}}
  else if(d.lang){put("lang",d.lang);view="today";look=lvl=last=null}
  else if(d.lvl)lvl=+d.lvl;
  else if(d.last)last=d.last;
  else if("redo"in d)last?last=null:lvl=null;
  else if("start"in d){const L=pathOf(S),i=last==="none"?-1:L.findIndex(v=>v.id===last);put("start",last,1,L.slice(0,i+1).map(v=>v.id));view="today";look=lvl=last=null}
  else if(d.view){view=d.view;look=lvl=last=null}
  else if(d.look){look=d.look;view="today"}
  else if("back"in d)look=null;
  else if("next"in d){const v=currentOf(S),n=v.must.filter(p=>!S.solved[p]).length;put("done",v.id);look=null;if(n)msg=`안 푼 문제 ${n}개를 나의 문제모음에 넣었어요.`}
  else if(d.solve){top=0;const p=d.solve;put("solved",p,!S.solved[p]);if(S.solved[p]&&view==="box")msg=`${P[p][2]}, 해냈어요!`}
  else if(d.keep){top=0;put("keep",d.keep,!S.keep[d.keep])}
  else return;
  draw();
  if(top)scrollTo(0,0);else{const f=document.querySelector(d.solve?`[data-solve="${d.solve}"]`:`[data-keep="${d.keep}"]`);f&&f.offsetParent&&f.focus({preventScroll:true})}});
document.addEventListener("change",e=>{if("show"in e.target.dataset)e.target.form.querySelectorAll("[name=pass],[name=again]").forEach(i=>i.type=e.target.checked?"text":"password")});
document.addEventListener("submit",async e=>{e.preventDefault();const f=e.target,v=Object.fromEntries(new FormData(f)),b=f.querySelector("button.next");
  const say=m=>{msg=m;bad=true;$("say").innerHTML=`<p class="note bad">${esc(m)}</p>`;b.disabled=false;scrollTo(0,0)};
  if(f.id==="join"&&v.pass!==v.again)return say("비밀번호 두 개가 서로 달라요.");
  b.disabled=true;keepUid=v.uid.trim().toLowerCase();
  try{const r=f.id==="join"?await rpc("lp_join",{uid:v.uid,nick:v.nick,pass:v.pass}):await rpc("lp_login",{uid:v.uid,pass:v.pass});
    if(r.error)return say(ERR[r.error]||NET);
    msg="";bad=false;if(f.id==="join")form="sent";else{ticket=r.token;(v.stay?local:tab).set("lp-ticket",ticket);enter(r);arrive()}draw();scrollTo(0,0)}catch{say(NET)}});
(async()=>{const need=/[?&]need/.test(location.search);if(/[?&]join/.test(location.search))form="join";if(location.search)history.replaceState(null,"",location.pathname);
  if(LP.url)$("main").innerHTML='<section class="card"><p>불러오는 중이에요…</p></section>';
  if(LP.url&&!ticket&&(ticket=await fromTab()))tab.set("lp-ticket",ticket);
  if(!LP.url||!ticket){if(need)msg="회원가입하고 로그인하면 메뉴를 누를 수 있어요.";return draw()}
  try{const r=await rpc("lp_me",{ticket,ev:[]});if(r.error)return leave("다시 로그인해 주세요.");enter(r);arrive();draw()}
  catch{$("main").innerHTML=`<section class="card"><p>${NET}</p><button onclick="location.reload()">다시 해 보기</button></section>`}})();
