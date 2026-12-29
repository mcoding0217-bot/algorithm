// 첫 화면 검색. 띄어쓰기와 큰 글자, 작은 글자는 따지지 않는다. 낱말이 여러 개면 모두 맞는 것만 보여 준다
const $=i=>document.getElementById(i),flat=s=>s.toLowerCase().replace(/[\s·,.()?!]/g,''),SHOW=12;
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
// 쓰는 중인 글자("배여" → "배열")도 찾으려고 글자를 자음과 모음으로 푼다
const CHO='ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ',jamo=s=>s.replace(/[ㄱ-ㅎ]/g,c=>CHO.includes(c)?String.fromCharCode(0x1100+CHO.indexOf(c)):'').normalize('NFD');
const DB=L.map(([k,n,m,d,w,ck],i)=>({k,n,m,d,ck,i,name:flat(n),menu:flat(m),words:w.split(' ').map(flat),text:flat(d+w)}));
const J=DB.map(x=>({...x,name:jamo(x.name),menu:jamo(x.menu),words:x.words.map(jamo),text:jamo(x.text)}));
// 점수가 작을수록 앞에 나온다. -1은 맞지 않음
const one=(x,q)=>x.name===q||x.words.includes(q)?0:x.name.startsWith(q)?2:x.name.includes(q)?3:x.words.some(w=>w.startsWith(q))?4:x.menu.includes(q)?5:x.text.includes(q)?6:-1;
function look(D,ts){const o=[];for(const x of D){let s=0;for(const t of ts){const v=one(x,t);if(v<0){s=-1;break}s+=v}if(s>=0)o.push([s+(x.ck?3.5:0),x])}return o.sort((a,b)=>a[0]-b[0]||a[1].i-b[1].i).map(v=>DB[v[1].i])}
function search(s){const ts=s.trim().split(/\s+/).map(flat).filter(Boolean);if(!ts.length)return null;const all=flat(s);
 const add=(a,b)=>[...a,...b.filter(x=>!a.includes(x))],r=ts.length>1?add(look(DB,[all]),look(DB,ts)):look(DB,ts);
 if(r.length)return r;const js=ts.map(jamo).filter(Boolean);return js.length?ts.length>1?add(look(J,[jamo(all)]),look(J,js)):look(J,js):[]}
let every=false;
function show(){const r=search($('q').value);$('eg').hidden=!!(r&&r.length);$('eg').style.display=r&&r.length?'none':'';
 $('count').innerHTML=!r?'':r.length?`<b>${r.length}개</b>를 찾았어요.`:'찾는 것이 없어요. <b>짧은 낱말</b>로 다시 찾아봐요.';
 $('hits').innerHTML=(r||[]).slice(0,every?999:SHOW).map(x=>`<li><a href="./${x.k}/?v=${VER}"${x.ck?' class="ck"':''}><b>${esc(x.n)}</b><i>${esc(x.m)}</i>${x.d?`<p>${esc(x.d)}</p>`:''}</a></li>`).join('');
 $('more').hidden=every||!r||r.length<=SHOW;if(r)$('more').textContent=`${r.length}개 모두 보기`}
$('q').oninput=()=>{every=false;show()};
$('find').onsubmit=e=>{e.preventDefault();const a=$('hits').querySelector('a');if(a)a.click()};
$('more').onclick=()=>{every=true;show();const a=$('hits').children[SHOW];if(a)a.firstChild.focus()};
for(const b of $('eg').querySelectorAll('button'))b.onclick=()=>{$('q').value=b.textContent;every=false;show();$('q').focus()};
addEventListener('pageshow',show);
