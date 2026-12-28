
// 자바스크립트 기초: 코드에 적어 둔 설명 줄로 "한 단계씩 보기"를 저절로 만들어요
// //> 설명: 바로 윗줄을 실행한 뒤, //< 설명: 바로 아랫줄을 실행하기 전, //@조각| 설명: 그 조각이 있는 줄. [a:i]를 붙이면 a의 i번 칸에 테두리
const yn=b=>b?'<b class="yes">참(true)</b>':'<b class="nope">거짓(false)</b>',pn=x=>x<0?`(${x})`:x;
function show(v,d=0){return typeof v==='string'?d?`"${v}"`:v:typeof v==='function'?`함수 ${v.name}`:Array.isArray(v)?d>3?'[...]':`[${v.map(x=>show(x,d+1)).join(', ')}]`:v&&typeof v==='object'?d>3?'{...}':`${v.constructor&&v.constructor!==Object?v.constructor.name+' ':''}{${Object.entries(v).map(([k,x])=>k+': '+show(x,d+1)).join(', ')}}`:String(v)}
function auto(p){const L=[],P=[];
 for(const x of p.src.split('\n')){const m=x.match(/^\s*\/\/([<>]|@(.+?)\|)(?:\[(\w+):(.+?)\])? ?(.*)$/);m?P.push({n:L.length,k:m[1],key:m[2],a:m[3],i:m[4],h:m[5]}):L.push(x)}
 // 함수가 어디부터 어디까지인지, 그 안에서 만든 이름은 무엇인지
 const F=[{from:0,to:L.length,names:new Set()}];
 L.forEach((x,i)=>{const m=x.match(/^(\s*)(?:function (\w+)|(?!if|for|while|else)(\w+))\((.*)\) \{$/);if(m)F.push({from:i,to:L.findIndex((y,j)=>j>i&&y===m[1]+'}'),name:m[2]||m[3],args:m[4],me:!m[2],names:new Set(m[4].split(', ').filter(Boolean))})});
 const at=i=>F.filter(f=>i>=f.from&&i<=f.to).at(-1);
 L.forEach((x,i)=>{for(const m of x.matchAll(/\b(?:let|const) (\w+|\[[^\]]+\])/g))m[1].replace(/\w+/g,n=>at(i).names.add(n))});
 F.forEach(f=>f.me&&f.names.add('this'));
 const step=q=>{let l=q.k==='>'?q.n-1:q.k==='<'?q.n:L.findIndex(x=>x.includes(q.key));if(l<0)throw Error('없는 줄: '+q.key);const f=at(q.k==='<'?q.n:q.n-1);const g=f.from&&q.n===f.to+1?F[0]:f;
  return `_s(${l},()=>\`${q.h}\`,{${[...g.names].map(n=>`${n}:()=>${n}`).join(',')}},${q.a?`{${q.a}:()=>${q.i}}`:'null'});`};
 const out=[];L.forEach((x,i)=>{P.filter(q=>q.n===i).forEach(q=>out.push(step(q)));F.forEach(f=>{if(f.name&&f.to===i)out.push('}finally{_r()}')});out.push(x);F.forEach(f=>{if(f.name&&f.from===i)out.push(`_c(\`${f.name}(${f.args.split(', ').filter(Boolean).map(a=>`\${show(${a},1)}`).join(', ')})\`);try{`)})});P.filter(q=>q.n===L.length).forEach(q=>out.push(step(q)));
 p.code=L.join('\n');const body=out.join('\n');
 p.run=s=>{const _s=(l,h,v,m)=>{const V={};for(const k in v)try{const x=v[k]();if(typeof x!=='function')V[k]=x}catch(e){}s.frames.at(-1).v=V;s.m={};if(m)for(const k in m)s.m[k]=String(m[k]());s.at(L[l],h(),L.slice(0,l).filter(x=>x.includes(L[l])).length)};
  Function('_s','_c','_r','prompt','console',body)(_s,n=>s.call(n,{}),()=>s.ret(),()=>s.ln().join(' '),{log:(...a)=>{s.out+=a.map(x=>show(x)).join(' ')+'\n'}})};
 return p}
