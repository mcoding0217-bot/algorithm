// SQL 실행기: 브라우저 안에서 SQLite(sql.js)를 돌려요. 실행할 때마다 표를 처음 모습으로 새로 만들어요
const SQLCDN='https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.13.0/';let SQLP;
const boot=()=>SQLP=SQLP||new Promise((ok,no)=>{const s=document.createElement('script');s.src=SQLCDN+'sql-wasm.js';s.onload=()=>initSqlJs({locateFile:f=>SQLCDN+f}).then(ok,no);s.onerror=()=>no(Error('net'));document.head.append(s)}).catch(e=>{SQLP=null;throw Error('SQL 실행기를 불러오지 못했어요. 인터넷이 연결되어 있는지 보고 다시 눌러 주세요.')});
// 따옴표와 설명(--, /* */)을 지키며 세미콜론에서 문장을 나눠요
const parts=t=>{const o=[];let s='';for(const m of t.matchAll(/'(?:[^']|'')*'|"[^"]*"|--[^\n]*|\/\*[\s\S]*?\*\/|;|[\s\S]/g)){const x=m[0];if(x===';'){o.push(s);s=''}else s+=/^(--|\/\*)/.test(x)?' ':x}o.push(s);return o.map(x=>x.trim()).filter(Boolean)};
const KO=[[/no such table: (?:main\.)?(.+)/,(_,a)=>`'${a}'라는 표가 없어요. 표 이름을 다시 봐요.`],[/no such column: (.+)/,(_,a)=>`'${a}'라는 세로줄이 없어요. 이름을 다시 보고, 글자 값이면 작은따옴표로 감쌌는지 봐요.`],[/near "(.+?)": syntax error/,(_,a)=>`'${a}' 근처의 모양이 이상해요. 빠진 낱말이나 쉼표, 쓰는 차례를 살펴봐요.`],[/incomplete input/,()=>'문장이 덜 끝났어요. 괄호와 따옴표를 잘 닫았는지 봐요.'],[/unrecognized token/,()=>'알 수 없는 글자가 있어요. 따옴표를 잘 닫았는지 봐요.'],
 [/UNIQUE constraint failed: (.+)/,(_,a)=>`${a}에 같은 값이 이미 있어요. 겹치면 안 되는 약속(기본키, UNIQUE)을 어겼어요.`],[/NOT NULL constraint failed: (.+)/,(_,a)=>`${a}은(는) 비워 둘 수 없어요. NOT NULL 약속을 어겼어요.`],[/CHECK constraint failed/,()=>'정해진 조건(CHECK)에 맞지 않는 값이에요.'],[/FOREIGN KEY constraint failed/,()=>'다른 표에 짝이 없는 값이거나, 다른 표가 쓰고 있어서 지울 수 없어요(외래키).'],
 [/no such function: (.+)/,(_,a)=>`'${a}'라는 함수가 없어요. 철자를 다시 봐요.`],[/wrong number of arguments/,()=>'함수 괄호 안에 쓴 것의 개수가 맞지 않아요.'],
 [/misuse of aggregate/,()=>'WHERE에는 COUNT, AVG 같은 집계 함수를 바로 쓸 수 없어요. HAVING이나 서브쿼리를 써요.'],[/ambiguous column name: (.+)/,(_,a)=>`'${a}'이(가) 두 표에 모두 있어요. 표이름.${a}처럼 앞에 표 이름을 붙여요.`],[/already exists/,()=>'같은 이름이 이미 있어요. 다른 이름을 써요.'],[/SELECTs to the left and right.*same number/,()=>'위아래 SELECT의 세로줄 개수가 달라요. 개수를 똑같이 맞춰요.'],[/no transaction is active/,()=>'시작한 트랜잭션이 없어요. 먼저 BEGIN;을 써요.'],[/no such savepoint/,()=>'그런 이름의 저장 지점(SAVEPOINT)이 없어요.'],[/table (\S+) has (\d+) columns? but (\d+) values/,(_,a,b,c)=>`${a} 표의 세로줄은 ${b}개인데 값은 ${c}개를 썼어요.`],[/(\d+) values for (\d+) columns/,(_,a,b)=>`세로줄은 ${b}개인데 값은 ${a}개를 썼어요.`]];
const say=e=>{const m=String(e.message||e);for(const[r,f]of KO){const x=m.match(r);if(x)return f(...x)}return m};
function query(db,s){const st=db.prepare(s),R={cols:st.getColumnNames(),rows:[]};try{while(st.step())R.rows.push(st.get())}finally{st.free()}return R}
const ID='([^\\s(),;]+)',PRIV="CREATE TABLE IF NOT EXISTS 권한 (사용자 TEXT, 표 TEXT, 할수있는일 TEXT, 나눠주기 TEXT)";
const tidyname=s=>s.replace(/^["'`]|["'`]$/g,'');
// 문장 하나를 실행해요. SQLite에 없는 권한, 데이터 사전, TRUNCATE는 비슷하게 흉내 내요
function one1(db,s){let m;const has=t=>{if(!db.exec(`SELECT 1 FROM sqlite_master WHERE type IN ('table','view') AND name='${t.replace(/'/g,"''")}'`).length)throw Error('no such table: '+t)};
 if(m=s.match(RegExp(`^(GRANT|REVOKE)\\s+(GRANT\\s+OPTION\\s+FOR\\s+)?([\\s\\S]+?)\\s+ON\\s+(?:TABLE\\s+)?${ID}\\s+(TO|FROM)\\s+${ID}([\\s\\S]*)$`,'i'))){const give=/^g/i.test(m[1]),t=tidyname(m[4]),u=tidyname(m[6]),rest=m[7].trim().toUpperCase().replace(/\s+/g,' '),P=m[3].toUpperCase().replace(/ALL PRIVILEGES|^ALL$/,'SELECT, INSERT, UPDATE, DELETE').split(',').map(x=>x.trim());
  if(give!==(m[5].toUpperCase()==='TO'))throw Error(give?'권한을 줄 때는 TO를 써요.':'권한을 빼앗을 때는 FROM을 써요.');if(rest&&!(give?rest==='WITH GRANT OPTION':/^(CASCADE|RESTRICT)$/.test(rest)))throw Error(`near "${rest.split(' ')[0]}": syntax error`);
  for(const p of P)if(!['SELECT','INSERT','UPDATE','DELETE','REFERENCES','ALTER','INDEX'].includes(p))throw Error(`'${p}'라는 권한은 없어요. SELECT, INSERT, UPDATE, DELETE 같은 권한을 써요.`);
  has(t);db.run(PRIV);for(const p of P){if(!m[2])db.run('DELETE FROM 권한 WHERE 사용자=? AND 표=? AND 할수있는일=?',[u,t,p]);else db.run("UPDATE 권한 SET 나눠주기='안 돼요' WHERE 사용자=? AND 표=? AND 할수있는일=?",[u,t,p]);if(give)db.run('INSERT INTO 권한 VALUES (?,?,?,?)',[u,t,p,rest?'돼요':'안 돼요'])}
  return{msg:give?`${u}에게 ${t} 표의 ${P.join(', ')} 권한을 줬어요.`:`${u}에게서 ${t} 표의 ${P.join(', ')} 권한을 빼앗았어요.`}}
 if(/^(GRANT|REVOKE)\b/i.test(s))throw Error(/^G/i.test(s)?'GRANT 권한 ON 표 TO 사용자 모양으로 써요.':'REVOKE 권한 ON 표 FROM 사용자 모양으로 써요.');
 if(m=s.match(RegExp(`^TRUNCATE\\s+(?:TABLE\\s+)?${ID}$`,'i'))){db.run('DELETE FROM '+m[1]);return{msg:`${m[1]} 표를 비웠어요. 표는 남아 있어요.`,show:m[1]}}
 if(m=s.match(RegExp(`^(?:DESC|DESCRIBE)\\s+${ID}$`,'i'))){has(m[1]);s=`SELECT name AS 열, type AS 자료형, CASE pk WHEN 0 THEN '' ELSE 'PRI' END AS 기본키 FROM pragma_table_info('${m[1]}')`}
 if(/^ALTER\s+TABLE[\s\S]+\b(MODIFY|ALTER\s+COLUMN)\b/i.test(s))throw Error('자료형 바꾸기(MODIFY, ALTER COLUMN)는 이 연습장(SQLite)에서 할 수 없어요. 오라클과 MySQL에서는 MODIFY를 써요.');
 if(/[<>=]\s*(ALL|ANY|SOME)\s*\(/i.test(s))throw Error('ALL과 ANY는 이 연습장(SQLite)에서 쓸 수 없어요. > ALL은 MAX로, > ANY는 MIN으로 바꿔서 연습해요.');
 if(/^DROP\s+(TABLE|VIEW)/i.test(s))s=s.replace(/\s+(CASCADE|RESTRICT)(\s+CONSTRAINTS)?$/i,'');
 s=s.replace(/^START\s+TRANSACTION$/i,'BEGIN').replace(/^(ALTER\s+TABLE\s+\S+\s+ADD)\s*\(([\s\S]+)\)$/i,'$1 $2').replace(/^CREATE\s+OR\s+REPLACE\s+VIEW/i,'CREATE VIEW');
 if(/\b권한\b|(^|[^가-힣])권한([^가-힣]|$)/.test(s))db.run(PRIV);
 if(/INFORMATION_SCHEMA\s*\./i.test(s)){try{db.run("ATTACH ':memory:' AS INFORMATION_SCHEMA")}catch(e){}
  db.run("DROP TABLE IF EXISTS INFORMATION_SCHEMA.TABLES;DROP TABLE IF EXISTS INFORMATION_SCHEMA.COLUMNS;CREATE TABLE INFORMATION_SCHEMA.TABLES AS SELECT name AS TABLE_NAME, CASE type WHEN 'view' THEN 'VIEW' ELSE 'BASE TABLE' END AS TABLE_TYPE FROM main.sqlite_master WHERE type IN ('table','view') AND name<>'권한';CREATE TABLE INFORMATION_SCHEMA.COLUMNS AS SELECT m.name AS TABLE_NAME, p.name AS COLUMN_NAME, p.type AS DATA_TYPE FROM main.sqlite_master m JOIN pragma_table_info(m.name) p WHERE m.type IN ('table','view') AND m.name<>'권한'")}
 const R=query(db,s);if(R.cols.length)return R;const n=db.getRowsModified();
 if(m=s.match(RegExp(`^INSERT\\s+INTO\\s+${ID}`,'i')))return{msg:`${m[1]} 표에 ${n}줄을 넣었어요.`,show:m[1]};
 if(m=s.match(RegExp(`^UPDATE\\s+${ID}`,'i')))return{msg:`${m[1]} 표에서 ${n}줄을 고쳤어요.`,show:m[1]};
 if(m=s.match(RegExp(`^DELETE\\s+FROM\\s+${ID}`,'i')))return{msg:`${m[1]} 표에서 ${n}줄을 지웠어요.`,show:m[1]};
 if(m=s.match(RegExp(`^CREATE\\s+(?:UNIQUE\\s+)?(TABLE|VIEW|INDEX)\\s+(?:IF\\s+NOT\\s+EXISTS\\s+)?${ID}`,'i')))return{msg:`${m[2]} ${{TABLE:'표를',VIEW:'뷰를',INDEX:'인덱스를'}[m[1].toUpperCase()]} 만들었어요.`,show:/index/i.test(m[1])?'':m[2]};
 if(m=s.match(RegExp(`^ALTER\\s+TABLE\\s+${ID}(?:\\s+RENAME\\s+TO\\s+${ID})?`,'i')))return{msg:`${m[1]} 표의 모양을 고쳤어요.`,show:m[2]||m[1]};
 if(m=s.match(/^DROP\s+(TABLE|VIEW|INDEX)/i))return{msg:{TABLE:'표를 통째로 없앴어요.',VIEW:'뷰를 없앴어요. 진짜 표는 그대로예요.',INDEX:'인덱스를 없앴어요.'}[m[1].toUpperCase()]};
 if(/^BEGIN/i.test(s))return{msg:'트랜잭션을 시작했어요.'};if(/^COMMIT/i.test(s))return{msg:'완전히 저장했어요.'};if(/^ROLLBACK\s+TO/i.test(s))return{msg:'저장 지점까지 되돌렸어요.'};if(/^ROLLBACK/i.test(s))return{msg:'처음으로 되돌렸어요.'};if(/^SAVEPOINT/i.test(s))return{msg:'저장 지점을 만들었어요.'};
 return{msg:'실행했어요.'}}
// 글 전체를 새 창고에서 실행해요. check가 있으면 끝난 뒤에 그 SELECT의 결과도 가져와요
async function runsql(text,check){const S=await boot(),db=new S.Database(),out=[];let err='',got=null;try{db.run('PRAGMA foreign_keys=ON;'+SEED);const L=parts(text);if(!L.length)throw Error('SQL을 먼저 써 봐요.');
  for(const s of L){const r=one1(db,s);if(r.show&&!L.slice(L.indexOf(s)+1).some(x=>/^(SELECT|INSERT|UPDATE|DELETE|ROLLBACK|COMMIT|SAVEPOINT|DROP)/i.test(x)))try{r.after=query(db,'SELECT * FROM '+r.show)}catch(e){}out.push(r)}
  if(check)got=query(db,/권한/.test(check)?(db.run(PRIV),check):check);else got=out.filter(r=>r.cols).pop()||null}catch(e){err=say(e)}finally{db.close()}return{out,err,got}}
const hx=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const tbl=R=>`<div class="scroll"><table class="tb"><tr>${R.cols.map(c=>`<th>${hx(c)}</th>`).join('')}</tr>${R.rows.slice(0,100).map(r=>`<tr>${r.map(v=>`<td>${v===null?'<span class="nul">NULL</span>':hx(typeof v==='number'&&!Number.isInteger(v)?Math.round(v*1e4)/1e4:v)}</td>`).join('')}</tr>`).join('')}</table></div><p class="cnt">${R.rows.length?R.rows.length+'줄':'조건에 맞는 줄이 없어요. (0줄)'}</p>`;
const view=r=>r.out.map(x=>x.cols?tbl(x):`<p class="sm">${hx(x.msg)}</p>${x.after?tbl(x.after):''}`).join('')+(r.err?`<p class="er"><b>오류가 났어요.</b> ${hx(r.err)}</p>`:'');
// 실행 칸 하나를 만들어요. after는 실행이 끝난 뒤에 할 일(채점)
function pad(e,start,label,after){e.innerHTML=`<label class="sql"><span>${label}</span><textarea spellcheck="false" autocapitalize="off" autocomplete="off" rows="${Math.max(3,start.split('\n').length+1)}"></textarea></label><div class="btns"><button type="button" class="btn go">▶ 실행하기</button><button type="button" class="btn b rs">처음 글로</button></div><div class="ou" aria-live="polite"></div>`;
 const t=e.querySelector('textarea'),g=e.querySelector('.go'),o=e.querySelector('.ou');t.value=start;e.querySelector('.rs').onclick=()=>{t.value=start;o.innerHTML='';t.focus()};
 g.onclick=async()=>{g.disabled=true;o.innerHTML=SQLP?'':'<p class="sm">데이터베이스를 준비하고 있어요…</p>';try{const r=await runsql(t.value,after&&after.check);o.innerHTML=view(r);if(after)await after.done(r,t.value,o)}catch(x){o.innerHTML=`<p class="er">${hx(x.message)}</p>`}g.disabled=false};
 t.onkeydown=v=>{if((v.ctrlKey||v.metaKey)&&v.key==='Enter'){v.preventDefault();g.click()}};return t}
document.querySelectorAll('.try').forEach(e=>pad(e,e.dataset.s,'직접 고쳐 보고 실행해요'));
const flat=(R,sorted)=>{const L=R.rows.map(r=>JSON.stringify(r.map(v=>typeof v==='number'?Math.round(v*1e6)/1e6:v)));return JSON.stringify(sorted?L:L.sort())};
// 채점: 정답을 실행한 결과와 견줘요. 정답에 ORDER BY가 있으면 차례도 봐요. ''는 맞음, 아니면 알려 줄 말
async function judge(m,r,text){if(r.err)return'오류를 고치고 다시 실행해 봐요.';const w=await runsql(m.a[0],m.c);if(w.err)return'정답 오류: '+w.err;if(!r.got)return'SELECT로 결과를 보여 줘야 해요.';
 if(r.got.cols.length!==w.got.cols.length)return`세로줄이 ${w.got.cols.length}개 나와야 하는데 ${r.got.cols.length}개가 나왔어요.`;if(r.got.rows.length!==w.got.rows.length)return m.c?'표의 모습이 아직 달라요. 문제를 다시 읽어 봐요.':`${w.got.rows.length}줄이 나와야 하는데 ${r.got.rows.length}줄이 나왔어요.`;
 if(flat(r.got)!==flat(w.got))return'줄 수는 맞지만 내용이 달라요. 문제를 다시 읽어 봐요.';if(!m.c&&/ORDER BY/i.test(m.a[0])&&flat(r.got,1)!==flat(w.got,1))return'내용은 맞지만 차례가 달라요. ORDER BY를 살펴봐요.';
 const u=parts(text).join(' ; ').replace(/'(?:[^']|'')*'/g,"''").replace(/\s+/g,' ').toUpperCase(),no=m.need.filter(x=>!u.includes(x));return no.length?`결과는 맞아요! 이번에는 ${no.join(', ')}을(를) 써서 풀어 봐요.`:''}
function missions(M){const e=document.getElementById('ms'),K='sql-'+location.pathname.split('/').filter(Boolean).pop();let W={};try{W=JSON.parse(localStorage.getItem(K))||{}}catch(x){}
 e.innerHTML=`<p class="mc" aria-live="polite"></p>`+M.map((m,i)=>`<div class="mi"><h3>미션 ${i+1} <span class="dn"></span></h3><p>${m.q}</p><div class="pd"></div><div class="btns"><button type="button" class="btn b hb">힌트 보기</button><button type="button" class="btn b ab">정답 보기</button></div><p class="ht" hidden></p></div>`).join('');
 const tell=()=>{const n=M.filter((_,i)=>W[i]).length;e.querySelector('.mc').innerHTML=n===M.length?`<b>미션 ${n}개를 모두 해냈어요! 정말 멋져요!</b>`:`미션 ${M.length}개 중 <b>${n}개</b>를 해냈어요.`;e.querySelectorAll('.dn').forEach((d,i)=>d.textContent=W[i]?'해냈어요!':'')};
 e.querySelectorAll('.mi').forEach((d,i)=>{const m=M[i],h=d.querySelector('.ht');pad(d.querySelector('.pd'),'','SQL을 써 봐요',{check:m.c,done:async(r,t,o)=>{const x=await judge(m,r,t);o.insertAdjacentHTML('afterbegin',x?`<p class="vd no">${hx(x)}</p>`:'<p class="vd"><b>맞았어요!</b> 참 잘했어요.</p>');if(!x){W[i]=1;try{localStorage.setItem(K,JSON.stringify(W))}catch(y){}tell()}}});
  d.querySelector('.hb').onclick=()=>{h.hidden=false;h.textContent='힌트: '+m.h};d.querySelector('.ab').onclick=()=>{h.hidden=false;h.innerHTML='정답: '+m.a.map(a=>`<code>${hx(a)}</code>`).join('<br>또는 ')}});tell()}
