// 그림 조각들
const C={y:'#ffd84d',g:'#bfe6cb',b:'#cfe3fa',n:'#e6edf2',r:'#f5a592',ink:'#1c2b3a',sub:'#46586a',red:'#d8402a',blue:'#1668c7',green:'#1d8a4a'};
const tiles=(a,f)=>`<div class="tl">${a.map((v,i)=>{const [c,s,t]=f?f(v,i):[C.b];return `<span style="background:${c}">${t??v}${s!=null?`<small>${s}</small>`:''}</span>`}).join('')}</div>`;
const svg=(w,h,s)=>`<div class="pic"><svg viewBox="0 0 ${w} ${h}" aria-hidden="true">${s}</svg></div>`;
const tx=(x,y,t,z=16,c=C.ink,a='middle')=>`<text x="${x}" y="${y}" font-size="${z}" fill="${c}" text-anchor="${a}">${t}</text>`;
const ln=(a,b,c,d,o=C.ink,w=3,e='')=>`<path d="M${a} ${b}L${c} ${d}" stroke="${o}" stroke-width="${w}" fill="none" stroke-linecap="round" ${e}/>`;
const ci=(x,y,r,f,s=C.ink)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="${s}" stroke-width="2"/>`;
const M1='줄 수나 숫자 개수가 맞지 않아요. 예제 모양을 다시 봐 주세요.';
const within=(a,l,h)=>a.every(v=>v>=l&&v<=h);
// 예제와 내 입력을 단계로 보여 줘요. run은 {st:[{h,v}],out} 또는 안내 글을 돌려줘요
function play(ex,run,hero,parse=nums){const calc=t=>{const p=parse(t);return p?run(p):'숫자를 빈칸으로 나누어 써 주세요.'};
 const go=t=>{const r=calc(t);if(typeof r==='string')return r;stepper(r.st,s=>{$('say').innerHTML=s.h;$('map').innerHTML=s.v});return ''};
 $('t').value=ex;go(ex);$('hero').innerHTML=calc(ex).st.slice(hero)[0].v;
 ask(()=>{const e=go($('t').value);if(!e)$('say').scrollIntoView({block:'center'});return e});
 $('ex').onclick=()=>{$('t').value=ex;$('err').textContent=go(ex)};window.answer=t=>{const r=calc(t);return typeof r==='string'?'!'+r:r.out}}
