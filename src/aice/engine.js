const NUM='①②③④⑤⑥';
// ===== 블록 만들기 도우미 =====
const S=s=>({t:'str',s}),N=n=>({t:'num',n}),G=n=>({t:'get',n}),V=x=>typeof x==='string'?S(x):typeof x==='number'?N(x):x;
const say=(x,lang='한국어')=>({t:'say',lang,x:V(x)}),set=(n,x)=>({t:'set',n,x:V(x)}),stt=()=>({t:'stt',lang:'한국어'});
const cmp=(a,op,b)=>({t:'cmp',a:V(a),op,b:V(b)}),math=(a,op,b)=>({t:'math',a:V(a),op,b:V(b)}),mod=(a,b)=>({t:'mod',a:V(a),b:V(b)}),tonum=x=>({t:'tonum',x:V(x)});
const look=(d,k)=>({t:'look',d,k:V(k)}),NUL={t:'nul'},has=(l,x)=>({t:'has',l,x:V(x)}),len=l=>({t:'len',l}),item=(l,i)=>({t:'item',l,i:V(i)});
const join=(a,b)=>({t:'join',a:V(a),b:V(b)}),inc=(a,b)=>({t:'inc',a:V(a),b:V(b)}),api=(k,r)=>({t:'api',k,r:V(r)}),tr=(from,x,to)=>({t:'tr',from,x:V(x),to});
const alertB=x=>({t:'alert',x:V(x)}),img=()=>({t:'img'}),icls=m=>({t:'icls',m}),ires=m=>({t:'ires',m}),tcls=(m,x)=>({t:'tcls',m,x:V(x)}),tres=m=>({t:'tres',m});
const wake=(...b)=>({t:'wake',b}),IF=(c,a,e)=>({t:'if',c,a,e}),IF3=(c,a,c2,a2,e)=>({t:'if',c,a,c2,a2,e}),WH=(c,b)=>({t:'while',c,b}),RE=(n,b)=>({t:'rep',n:V(n),b});
const sel=()=>({t:'sel',o:'코디니'}),move=x=>({t:'move',x:V(x)}),chat=x=>({t:'chat',x:V(x)}),ANY=s=>({t:'str',s,any:1});
const B=id=>({t:'?',id,sh:'v'}),BS=id=>({t:'?',id,sh:'s'});

// ===== 블록 모양 (글자 / {d:펼침목록} / {v:값 자리} / {i:직접 쓰는 칸}) =====
// 언어·정보 이름은 진짜 코디니와 같게. 음성은 ‘영어(미국)’, 번역은 ‘영어’
const LANG=['한국어','영어','일본어','중국어간체'],VOICE=['한국어','일본어','영어(미국)','영어(영국)','중국어간체'],LN=l=>l.replace(/\(.*\)|간체/g,'');
const SPEC={
 sel:['alert','s','오브젝트 선택',{d:'o'}], move:['move','s','이동방향으로',{v:'x'},'만큼 이동'], chat:['alert','s','채팅창에',{v:'x'},'전송'],
 say:['tts','s','음성합성(TTS)',{d:'lang'},{v:'x'}], set:['var','s',{d:'n'},'를',{v:'x'},'로 설정'], get:['var','v',{d:'n'}],
 str:['str','v','“',{i:'s'},'”'], num:['num','v',{i:'n'}], stt:['stt','v','음성 인식(STT)',{d:'lang'}],
 cmp:['cmp','v',{v:'a'},{d:'op'},{v:'b'}], math:['num','v',{v:'a'},{d:'op'},{v:'b'}], mod:['num','v',{v:'a'},'÷',{v:'b'},'의 나머지'], tonum:['num','v',{v:'x'},'을(를) 숫자로 변환'],
 look:['data','v',{d:'d'},'데이터 세트에서',{v:'k'},'키 값으로 조회'], nul:['cmp','v','빈 값(NULL)'],
 has:['list','v',{d:'l'},'에',{v:'x'},'이 포함되어 있는가?'], len:['list','v',{d:'l'},'의 항목수'], item:['list','v',{d:'l'},'의',{v:'i'},'번째 항목'],
 join:['join','v','문장',{v:'a'},'에 글자',{v:'b'},'(을)를 덧붙이기'], inc:['var','v','문장',{v:'a'},'에 글자',{v:'b'},'포함 여부'],
 api:['api','v',{d:'k'},'지역',{v:'r'}], tr:['tr','v',{d:'from'},'을(를)',{v:'x'},{d:'to'},'로 번역하기'], alert:['alert','s','알림창에',{v:'x'},'표시'],
 img:['tts','s','이미지','[삽입하기]'], icls:['cls','s',{d:'m'},'모델로 이미지 분류하기'], ires:['cls','v',{d:'m'},'모델의 분류 결과'],
 tcls:['cls','s',{d:'m'},'모델로',{v:'x'},'텍스트 분류하기'], tres:['cls','v',{d:'m'},'모델의 텍스트 분류 결과']};
const NOLIST='목록없음',NOSET='국가도시',NOMODEL='모델없음';
function opts(t,k,q){
 if(k==='lang')return VOICE;if(k==='from'||k==='to')return LANG;
 if(k==='n')return q.vars||[]; if(k==='l')return[NOLIST,...Object.keys(q.lists||{})]; if(k==='d')return[NOSET,...Object.keys(q.sets||{})];
 if(k==='m')return[NOMODEL,...Object.keys(q.models||{})]; if(k==='k')return['기온','강수확률','습도','하늘','낮최고기온'];
 if(k==='o')return['코디니'];
 if(k==='op')return t==='cmp'?['=','≠','<','≤','>','≥']:['+','-','×','÷'];
 return[];
}

// ===== 진짜로 실행해 보는 부분 =====
class Oops extends Error{}
function run(q,fills){
 const log=[],vars={},res={};let cur=null,pic=null,steps=0;
 const fail=m=>{throw new Oops(m)};
 const num=v=>{const n=Number(v);if(v===null||v===''||Number.isNaN(n))fail('숫자가 아닌 것으로 계산하려고 했어요.');return n};
 const txt=v=>v===null||v===undefined?'빈 값':String(v);
 function ev(n){
  if(!n)fail('블록 안에 빈 구멍이 남아 있어요.');
  if(++steps>20000)fail('프로그램이 멈추지 않아요! 반복이 끝나는 조건을 살펴보세요.');
  switch(n.t){
   case'?':if(!fills[n.id])fail('빈칸 '+NUM[n.id-1]+'이 아직 비어 있어요.');return ev(fills[n.id]);
   case'str':return String(n.s); case'num':return num(n.n); case'get':return n.n in vars?vars[n.n]:'';
   case'stt':if(n.lang!=='한국어')fail('우리말로 말하니까 음성 인식은 ‘한국어’로 들어야 해요.');if(cur===null)return'';log.push({w:'me',x:cur});return cur;
   case'cmp':{const a=ev(n.a),b=ev(n.b);if(n.op==='='||n.op==='≠'){const e=(a===null||b===null)?a===b:String(a)===String(b);return n.op==='='?e:!e}
     // 진짜 코디니처럼 글자끼리는 가나다·숫자 모양 차례로 견줌("90" > "120")
     const tt=typeof a==='string'&&typeof b==='string',x=tt?a:num(a),y=tt?b:num(b);return{'<':x<y,'≤':x<=y,'>':x>y,'≥':x>=y}[n.op]}
   case'math':{const a=ev(n.a),b=ev(n.b);if(n.op==='+')return typeof a==='number'&&typeof b==='number'?a+b:txt(a)+txt(b);const x=num(a),y=num(b);return n.op==='-'?x-y:n.op==='×'?x*y:x/y}
   case'mod':return num(ev(n.a))%num(ev(n.b)); case'tonum':return num(ev(n.x)); case'nul':return null;
   case'look':{if(n.d===NOSET)fail('데이터 세트 이름이 ‘국가도시’로 되어 있어요. ▼를 눌러 이름을 바꿔 주세요.');const k=txt(ev(n.k));return k in q.sets[n.d]?q.sets[n.d][k]:null}
   case'has':return L(n.l).includes(txt(ev(n.x))); case'len':return L(n.l).length;
   case'item':{const l=L(n.l),i=num(ev(n.i));if(!l[i-1])fail('리스트에 '+i+'번째 항목은 없어요.');return l[i-1]}
   case'join':return txt(ev(n.a))+txt(ev(n.b)); case'inc':return txt(ev(n.a)).includes(txt(ev(n.b)));
   case'api':{const r=txt(ev(n.r)),d=(q.api||{})[r];return d?d[n.k]:''}
   case'tr':{const x=txt(ev(n.x));if(n.from===n.to)return x;return n.from==='한국어'&&n.to==='영어'&&q.dict[x]?q.dict[x]:'('+n.to+' 번역 오류)'}
   case'ires':case'tres':if(n.m===NOMODEL)fail('모델 이름이 ‘모델없음’이에요. ▼를 눌러 모델을 골라 주세요.');if(!(n.m in res))fail('아직 분류하지 않았어요. ‘분류하기’ 블록이 먼저 나와야 해요.');return res[n.m];
  }
  fail('이 자리에는 맞지 않는 블록이에요.');
 }
 const yes=n=>{const v=ev(n);if(typeof v!=='boolean')fail('조건 자리에는 ‘맞나요?’ 하고 물어보는 블록이 들어가야 해요.');return v};
 const L=l=>l===NOLIST?fail('리스트 이름이 ‘목록없음’이에요. ▼를 눌러 리스트를 골라 주세요.'):q.lists[l];
 function ex(list){for(const n of list||[])one(n)}
 function one(n){
  if(++steps>20000)fail('프로그램이 멈추지 않아요! 반복이 끝나는 조건을 살펴보세요.');
  switch(n.t){
   case'?':if(!fills[n.id])fail('빈칸 '+NUM[n.id-1]+'이 아직 비어 있어요.');return one(fills[n.id]);
   case'say':log.push({w:'ai',x:txt(ev(n.x)),l:LN(n.lang)});return; case'alert':log.push({w:'al',x:txt(ev(n.x))});return;
   case'sel':return; case'move':log.push({w:'mv',x:num(ev(n.x))});return; case'chat':log.push({w:'ch',x:txt(ev(n.x))});return;
   case'set':vars[n.n]=ev(n.x);return;
   case'wake':for(const i of q.tests){cur=i;pic=null;log.push({w:'me',x:'지니야!'});ex(n.b)}return;
   case'if':if(yes(n.c))ex(n.a);else if(n.c2&&yes(n.c2))ex(n.a2);else ex(n.e);return;
   case'while':while(yes(n.c))ex(n.b);return;
   case'rep':{const k=num(ev(n.n));for(let i=0;i<k;i++)ex(n.b);return}
   case'img':pic=cur;log.push({w:'pic',x:cur});return;
   case'icls':if(n.m===NOMODEL)fail('모델 이름이 ‘모델없음’이에요. ▼를 눌러 모델을 골라 주세요.');if(pic===null)fail('이미지를 아직 넣지 않았어요. ‘이미지 삽입하기’가 먼저예요.');res[n.m]=q.models[n.m].test[pic];return;
   case'tcls':{if(n.m===NOMODEL)fail('모델 이름이 ‘모델없음’이에요. ▼를 눌러 모델을 골라 주세요.');const x=txt(ev(n.x));res[n.m]=q.models[n.m].test[x]||'(모르는 말)';return}
  }
  fail('이 자리에는 맞지 않는 블록이에요.');
 }
 try{ex(q.prog);return{log,err:null}}catch(e){if(!(e instanceof Oops)&&!(e instanceof RangeError))throw e;return{log,err:e.message}}
}
// 숫자만 살짝 바꾼 문제(alt)로도 확인해서, 답을 그냥 적어 넣은 것은 통과시키지 않음
const same1=(q,f)=>{const a=run(q,f),b=run(q,q.ans);return!a.err&&JSON.stringify(a.log)===JSON.stringify(b.log)};
const same=(q,f)=>(!q.need||JSON.stringify(f).includes('"t":"'+q.need+'"'))&&sameX(q,f);
const sameX=(q,f)=>q.ok?(r=>!r.err&&q.ok(r.log))(run(q,f)):same1(q,f)&&(!q.alt||same1({...q,...q.alt},f));
