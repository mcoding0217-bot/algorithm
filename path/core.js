/* 학생 화면과 선생님 화면이 함께 쓰는 것 */
const {stages,paths,P}=DATA,SITE=location.pathname.includes("/path/")?"../":"https://mcoding0217-bot.github.io/algorithm/",$=i=>document.getElementById(i);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const LANG={cpp:"C++언어",c:"C언어",py:"파이썬"};
const EMPTY=()=>({lang:"",start:"",done:{},solved:{},keep:{}});
/* 파이썬 길에는 STL 수업이 없어서 3단계 이름이 다르다 */
const stageName=(S,i)=>S.lang==="py"&&i===2?"정렬과 자료구조":stages[i][1];
const pathOf=S=>paths[S.lang]||paths.cpp;
const currentOf=S=>pathOf(S).find(v=>!S.done[v.id]);
/* 나의 문제모음: 학생이 넘어간 수업(1)에서 안 푼 꼭 풀 문제 + 직접 담은 더 풀 문제. 이미 알아서 건너뛴 수업(2)은 넣지 않는다 */
const inBox=(S,v,p)=>!S.solved[p]&&(S.done[v.id]===1&&v.must.includes(p)||!!S.keep[p]);
const boxOf=S=>pathOf(S).map(v=>({v,ps:[...v.must,...v.more].filter(p=>inBox(S,v,p))})).filter(x=>x.ps.length);
const count=b=>b.reduce((a,x)=>a+x.ps.length,0);
const LS=(s=>({get(k){try{return s().getItem(k)}catch{return null}},set(k,v){try{v==null?s().removeItem(k):s().setItem(k,v)}catch{}}}));
const local=LS(()=>localStorage),tab=LS(()=>sessionStorage);
/* 로그인했다는 표시(1 = 학생, 2 = 선생님). 알고리즘 사이트의 모든 쪽이 이것을 보고 메뉴를 열어 준다(src/gate.js). 입장표는 넣지 않는다 */
const pass=(on,days)=>{document.cookie=`lp-in=${+on}; path=${new URL("..",location).pathname}; SameSite=Lax${on?days?`; max-age=${days*86400}`:"":"; max-age=0"}`;const c=document.documentElement.classList;c.toggle("lp-in",!!on);c.toggle("lp-stu",+on===1)};
async function rpc(name,body){const c=new AbortController(),k=setTimeout(()=>c.abort(),12000);
  try{const r=await fetch(`${LP.url}/rest/v1/rpc/${name}`,{method:"POST",headers:{apikey:LP.key,"Content-Type":"application/json"},body:JSON.stringify(body),signal:c.signal,cache:"no-store"});
    if(!r.ok)throw Error("HTTP "+r.status);return await r.json()}finally{clearTimeout(k)}}
const ERR={uid:"아이디는 영어 소문자와 숫자로 4~16글자예요.",nick:"별명은 1~12글자예요.",pass:"비밀번호는 6글자 이상이에요.",same:"이미 있는 아이디예요. 다른 아이디를 써 봐요.",full:"지금은 신청이 꽉 찼어요. 선생님께 말해 주세요.",wrong:"아이디나 비밀번호가 맞지 않아요.",locked:"여러 번 틀려서 잠깐 잠겼어요. 1분 뒤에 다시 해 봐요.",wait:"아직 선생님 승인을 기다리고 있어요.",nopw:"선생님 비밀번호를 아직 정하지 않았어요."};
const NET="인터넷이 연결되지 않았어요. 잠시 뒤에 다시 해 봐요.";
