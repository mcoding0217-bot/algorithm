const $=i=>document.getElementById(i);
// 숫자를 읽었을 때 받침에 맞는 말을 붙여요
const J=(v,a,b)=>v+('013678'.includes(String(v).slice(-1))?a:b),eul=v=>J(v,'을','를'),eun=v=>J(v,'은','는'),iga=v=>J(v,'이','가'),ro=v=>v+(/[036]$/.test(v)?'으로':'로');
const cp=v=>Array.isArray(v)?v.map(cp):v&&typeof v==='object'?{...v}:v;
// 파이썬에서는 글자에 따옴표를 붙여 숫자와 구별해요
const val=x=>PY==='js'?(typeof x==='string'||x&&typeof x==='object'?show(x,1):x):PY&&typeof x==='string'?(x[0]==='\x01'?x.slice(1):`'${x}'`):PY&&typeof x==='boolean'?(x?'True':'False'):x;
// 파이썬의 실수: 3도 3.0으로 보여 줘요
// 딱 가운데(0.125)는 파이썬과 C++처럼 짝수 쪽으로 반올림해요
const fx=(v,n)=>{const m=10**n,x=v*m*2;return Number.isInteger(x)&&x%2?((r=>r%2?r-1:r)(Math.ceil(v*m))/m).toFixed(n):v.toFixed(n)};
const flo=v=>Number.isInteger(v)?v+'.0':String(v),F=v=>'\x01'+flo(v);
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const TOP=CL?'#include <stdio.h>\n\n':'#include <iostream>\nusing namespace std;\n\n',inMain=c=>TOP+'int main() {\n'+c.trim().split('\n').map(x=>x&&'    '+x).join('\n')+'\n\n    return 0;\n}';
// 입력 검사: 정수 n개, 저마다 lo부터 hi까지
const ints=(n,lo,hi)=>t=>t.length===n&&t.every(v=>/^-?\d{1,4}$/.test(v)&&+v>=lo&&+v<=hi)?'':`${lo}부터 ${hi}까지의 정수를 ${n}개 써 주세요.`;
const PROGS=[];
// 프로그램을 실행하며 단계를 모아요. p.run(s, 입력)에서 s.at(코드 조각, 설명)을 부르면 한 단계가 돼요
function trace(p,text){const L=p.code.split('\n'),st=[],lines=p.line?[[text]]:text.trim()?text.trim().split('\n').map(l=>l.trim().split(/\s+/)):[],t=lines.flat();
 const s={frames:[{name:'main',v:{}}],out:'',rd:0,li:0,str:null,m:{},
  // 파이썬의 input(): 한 줄을 통째로 읽어요
  ln(){const l=lines[this.li++];this.rd+=l.length;return l},get v(){return this.frames[this.frames.length-1].v},
  read(){return p.line?t[this.rd++]:/^-?\d+$/.test(t[this.rd])?+t[this.rd++]:t[this.rd++]},call(name,v){this.frames.push({name,v})},ret(){this.frames.pop()},
  at(c,h,nth=0){const f=L.map((x,i)=>x.includes(c)?i:-1).filter(i=>i>=0);if(f[nth]==null)throw Error('없는 줄: '+c);
   st.push({line:f[nth],h,rd:this.rd,out:this.out,str:this.str&&{...this.str},m:{...this.m},frames:this.frames.map(f=>({name:f.name,v:Object.fromEntries(Object.entries(f.v).map(([a,v])=>[a,cp(v)]))}))})}};
 p.run(s,t);st.lines=lines;return st}
function tracer(id,progs){PROGS.push(...progs);const el=$(id);let p=progs[0],text=p.inp||'',k=0,st;
 el.innerHTML=(progs.length>1?`<div class="pk" role="group" aria-label="프로그램 고르기">${progs.map((x,i)=>`<button class="btn b" data-k="${i}">${x.name}</button>`).join('')}</div>`:'')+
 `<div class="st" aria-live="polite"></div><div class="btns"><button class="btn pv">이전</button><button class="btn nx">다음</button><button class="btn b fs">처음부터</button></div>
 <div class="tr"><div class="code"><h4>${PY==='js'?'자바스크립트':PY?'파이썬':CL?'C언어':'C++'} 코드</h4><pre tabindex="0"><code></code></pre><div class="btns"><button class="btn b cp">코드 복사하기</button></div></div>
 <div><div class="bl bi"><h4>입력 데이터</h4><div class="in"></div></div><div class="bl bv"><h4>변수 상자</h4><div class="vs"></div></div><div class="bl bs"><h4></h4><div class="bx"></div></div><div class="bl"><h4>출력 화면</h4><div class="out"></div></div></div></div>
 <form class="own"><label><span></span><textarea spellcheck="false" autocapitalize="off"></textarea></label><button class="btn">이 입력으로 보기</button></form><p class="err" role="alert"></p>`;
 const q=s=>el.querySelector(s);
 const draw=()=>{const s=st[k],o=st[k-1];q('.st').innerHTML=`<p><b>${k+1} / ${st.length}</b></p><p>${s.h}</p>`;
  q('.pv').disabled=q('.fs').disabled=!k;q('.nx').disabled=k===st.length-1;
  el.querySelectorAll('.ln').forEach((x,i)=>x.classList.toggle('on',i===s.line));
  let n=0;q('.in').innerHTML=st.lines.map(l=>`<div>${l.map(v=>{const i=n++;return `<span class="${i<s.rd?(i>=(o?o.rd:0)?'now':'rd'):''}">${esc(v)}</span>`}).join('')}</div>`).join('');
  // p.addr가 있으면 상자의 주소를 적고, 포인터가 가리키는 상자에 테두리를 그려요
  const A=p.addr||{},ptr=x=>Object.keys(A).find(k=>A[k]===x),aim=s.frames.flatMap(f=>Object.values(f.v)).map(ptr);
  q('.vs').innerHTML=s.frames.map((f,i)=>{const pf=o&&o.frames[i],old=pf&&pf.name===f.name?pf.v:{},ob=v=>v&&typeof v==='object';
   // 값이 {멤버: 값}이면 구조체 카드로 그려요
   const p2=x=>ptr(x)?' → '+ptr(x):'',cells=(v,p,dot)=>`<div class="vb">${Object.entries(v).map(([a,x])=>`<div class="${x==null||x===''&&!PY?'no':val(p[a])!==val(x)?'now':''}${!dot&&A[a]&&aim.includes(a)?' tg':''}"><b>${x==null?'?':x===''&&!PY?'빈칸':esc(val(x))}</b><small>${dot==='['?`['${esc(a)}']`:dot+a}${p2(x)}${!dot&&A[a]?'<br>'+A[a]:''}</small></div>`).join('')||'아직 없어요.'}</div>`;
   // 리스트는 번호가 붙은 칸으로 그려요. m은 지금 보고 있는 칸이에요
   const list=(a,v,q0,m)=>{const kd=(p.kind||{})[a],row=(r,q,h)=>`<div class="bx">${r.map((x,i)=>`<div class="${val(q[i])!==val(x)?'now':'has'}${String(m)===h+i?' tgb':''}"><b>${esc(val(x))}</b>${kd==='집합'?'':`<small>${h?`[${h.slice(0,-1)}]`:''}[${i}]</small>`}</div>`).join('')}</div>`;
    return `<div class="fr lst" style="margin-top:8px"><p>${a} ${kd||(PY==='js'?'배열':'리스트')}</p>${!v.length?kd==='집합'?'비어 있어요. set()':'비어 있어요. []':Array.isArray(v[0])?v.map((r,i)=>row(r,q0[i]||[],i+',')).join(''):row(v,q0,'')}</div>`};
   const all=Object.entries(f.v),one=Object.fromEntries(all.filter(([,v])=>!ob(v))),card=all.filter(([,v])=>ob(v)),box=(card.length&&!Object.keys(one).length?'':cells(one,old,''))+card.map(([a,v])=>Array.isArray(v)?list(a,v,old[a]||[],s.m[a]):`<div class="fr top" style="margin-top:8px"><p>${a}${p.dict?' 딕셔너리':PY==='js'&&a!=='this'?' 객체':''}</p>${cells(v,old[a]||{},p.dict?'[':'.')}</div>`).join('');
   return p.fn?`<div class="fr ${i===s.frames.length-1?'top':''}"><p>${PY&&f.name==='main'?'함수 밖':f.name+' 함수'}</p>${box}</div>`:box}).join('');
  q('.bs').hidden=!s.str;if(s.str){q('.bs h4').textContent=`글자 칸 ${s.str.n}`;q('.bs .bx').innerHTML=[...s.str.t].map((c,i)=>`<div class="${i===s.str.i?'now':'has'}"><b>${c===' '?'빈칸':esc(c)}</b><small>[${i}]</small></div>`).join('')}
  q('.out').textContent=s.out||' '};
 // 파이썬은 input()마다 한 줄을 읽으니 줄을 나눈 모양도 맞아야 해요
 const rows=t=>{if(!PY||p.line)return '';const n=x=>x.trim().split('\n').map(l=>l.trim().split(/\s+/).length).join(),w=p.rows?p.rows(t.trim().split(/\s+/)):n(p.inp);return n(t)===w?'':'줄을 나눈 모양을 확인해 주세요. '+p.ask};
 const load=()=>{st=trace(p,text);k=0;q('pre code').innerHTML=p.code.split('\n').map(x=>`<span class="ln">${esc(x)}</span>`).join('');
  q('.bi').hidden=q('.own').hidden=!p.inp;q('.bv').hidden=!st.some(s=>s.frames.some(f=>Object.keys(f.v).length));el.querySelectorAll('.pk button').forEach(b=>b.setAttribute('aria-pressed',progs[b.dataset.k]===p));draw()};
 const pick=x=>{p=x;text=p.inp||'';q('.err').textContent='';q('.own textarea').value=text;q('.own span').textContent='내 입력으로 해 보기: '+(p.ask||'');load()};
 el.querySelectorAll('.pk button').forEach(b=>b.onclick=()=>pick(progs[b.dataset.k]));
 q('.pv').onclick=()=>{k--;draw()};q('.nx').onclick=()=>{k++;draw()};q('.fs').onclick=()=>{k=0;draw()};
 q('.own').onsubmit=e=>{e.preventDefault();const t=q('.own textarea').value.replace(/\s+$/,''),er=p.check(p.line?[t]:t.trim()?t.trim().split(/\s+/):[])||rows(t);q('.err').textContent=er;if(er)return;text=t;load();q('.st').scrollIntoView({block:'center'})};
 q('.cp').onclick=async()=>{const b=q('.cp'),t=p.code+'\n';let ok=true;try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();ok=document.execCommand('copy');a.remove()}
  b.textContent=ok?'복사했어요!':'복사가 안 돼요. 직접 선택해 주세요';setTimeout(()=>b.textContent='코드 복사하기',2000)};
 pick(p)}
// 퀴즈: [질문, 코드, 보기, 정답 번호, 설명, 점검용 입력(null이면 자동 점검 안 함)]
let QUIZ=[];
function quiz(Q,hint){QUIZ=Q;let right=0;const done=new Set(),score=()=>$('score').innerHTML=right===Q.length?`<b>${Q.length}문제를 모두 맞혔어요! 정말 잘했어요.</b>`:`${Q.length}문제 중 <b>${right}문제</b>를 맞혔어요.`;
 Q.forEach(([t,c,o,r,w],i)=>{const d=document.createElement('div');d.className='q';d.innerHTML=`<p><b>${i+1}. ${t}</b></p><pre tabindex="0"><code>${esc(c)}</code></pre><div class="btns">${o.map(x=>`<button class="btn b">${esc(x)}</button>`).join('')}</div><p class="ex" aria-live="polite"></p>`;
 d.querySelectorAll('button').forEach((b,j)=>b.onclick=()=>{if(done.has(i))return;if(j===r){b.classList.add('ok');done.add(i);right++;score();d.querySelector('.ex').innerHTML=`<b>맞았어요!</b> ${w}`}else{b.classList.add('x');d.querySelector('.ex').textContent='아쉬워요. '+hint}});$('quiz').append(d)});score()}
const opts=(a,d)=>a.map(x=>`<option${x===d?' selected':''}>${esc(x)}</option>`).join('');
