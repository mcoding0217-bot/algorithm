// 컴퓨터 사고력 그림 도구. 색은 r 빨강 b 파랑 y 노랑 g 초록 o 주황 p 보라 w 흰색 k 검정,
// 뒤의 숫자는 모양(0이나 없음 동그라미, 3 세모, 4 네모), 화살표는 그 색의 화살표, ':글'은 동그라미 안의 글
const CO={r:'#ff8a75',b:'#74b3ff',y:'#ffd84d',g:'#86d9a0',o:'#ffb35c',p:'#cda6ff',w:'#fff',k:'#4b5c69'},CN={r:'빨강',b:'파랑',y:'노랑',g:'초록',o:'주황',p:'보라',w:'흰색',k:'검정'},DN={'↑':0,'→':90,'↓':180,'←':270};
const shape=t=>{const m=/^([rbygopwk])(?:([034↑→↓←])|:(.+))?$/.exec(t);if(!m)return null;const f=`fill="${CO[m[1]]}" stroke="#1c2b3a" stroke-width="2.5" stroke-linejoin="round"`,k=m[2]||'0';
 return `<svg class="sh" viewBox="0 0 40 40" role="img" aria-label="${CN[m[1]]} ${m[3]||({0:'동그라미',3:'세모',4:'네모'}[k]||'화살표 '+k)}">${k==='0'?`<circle cx="20" cy="20" r="17" ${f}/>`:k==='3'?`<path d="M20 4L37 35H3z" ${f}/>`:k==='4'?`<rect x="4" y="4" width="32" height="32" rx="3" ${f}/>`:`<path transform="rotate(${DN[k]} 20 20)" d="M20 3L35 20H26V37H14V20H5z" ${f}/>`}${m[3]?`<text x="20" y="27" text-anchor="middle" font-size="19" font-weight="700" fill="#1c2b3a">${m[3]}</text>`:''}</svg>`};
const ic=t=>shape(t)||`<span class="em">${t}</span>`,sp=s=>s.split(' ');
// 한 줄로 놓기. '?'는 물음표 칸, now는 노랗게 칠할 칸, lab은 칸 아래에 쓸 글
const row=(s,x={})=>`<div class="tl">${sp(s).map((t,i)=>`<span class="${t==='?'?'q':(x.now||[]).includes(i)?'now':''}">${ic(t)}${x.lab?`<small>${sp(x.lab)[i]}</small>`:''}</span>`).join('')}</div>`;
const mini=s=>`<span class="mn">${sp(s).map(ic).join('')}</span>`;
// 번호를 붙인 명령
const cmds=s=>`<ol class="cm">${sp(s).map(t=>`<li>${t}</li>`).join('')}</ol>`;
// 바둑판. '.'은 빈칸. rl과 cl은 줄과 칸의 이름
const board=(R,x={})=>`<div class="bd" style="grid-template-columns:${x.rl?'auto ':''}repeat(${sp(R[0]).length},minmax(0,54px))">${x.cl?(x.rl?'<i></i>':'')+sp(x.cl).map(c=>`<i>${c}</i>`).join(''):''}${R.map((r,i)=>(x.rl?`<i>${sp(x.rl)[i]}</i>`:'')+sp(r).map(t=>`<span${t==='?'?' class="q"':t==='k4'?' class="dk"':t==='🌲'?' class="tr"':''}>${t==='.'||t==='k4'?'':ic(t)}</span>`).join('')).join('')}</div>`;
const tb=R=>`<div class="scroll"><table class="tb">${R.map((r,i)=>`<tr>${r.map(t=>i?`<td>${ic(String(t))}</td>`:`<th>${t}</th>`).join('')}</tr>`).join('')}</table></div>`;
// 켜진 전구 1, 꺼진 전구 0
const bulbs=(s,lab)=>`<div class="bl">${[...s].map((c,i)=>`<span class="${c==='1'?'on':''}" role="img" aria-label="${c==='1'?'켜짐':'꺼짐'}">${lab?`<small>${sp(lab)[i]}</small>`:''}</span>`).join('')}</div>`;
// 0과 1로 그린 그림. 줄은 /로 나눈다
const px=s=>{const R=s.split('/'),W=R[0].length;return `<svg class="px" style="width:${W*24+4}px" viewBox="-2 -2 ${W*24+4} ${R.length*24+4}" role="img" aria-label="칸 그림 ${s}">${R.map((r,i)=>[...r].map((c,j)=>`<rect x="${j*24}" y="${i*24}" width="24" height="24" fill="${c==='1'?'#2f7fd6':'#fff'}" stroke="#1c2b3a" stroke-width="1.5"/>`).join('')).join('')}</svg>`};
// 점과 선. P: '이름 x y 보일글|...', E: 'A-B:3 A>B' (:뒤는 선에 쓸 수, >는 한쪽 길). 글이 길면 네모 상자
const netP=s=>Object.fromEntries(s.split('|').map(t=>{const [k,x,y,...l]=sp(t);return [k,{x:+x,y:+y,l:l.join(' ')||k}]}));
const netE=s=>sp(s).map(t=>{const m=/^(.+?)([->])(.+?)(?::(.+))?$/.exec(t);return {a:m[1],b:m[3],d:m[2]==='>',w:m[4]}});
const net=(ps,es,x={})=>{const P=netP(ps),V=Object.values(P),em=t=>[...t].length<=2,hw=t=>em(t)?23:[...t].reduce((s,c)=>s+(/[가-힣]/.test(c)?17:9),0)/2+11,W=x.w||Math.max(...V.map(p=>p.x+hw(p.l)))+6,H=x.h||Math.max(...V.map(p=>p.y))+30;
 let s='';for(const e of netE(es)){const p=P[e.a],q=P[e.b],L=Math.hypot(q.x-p.x,q.y-p.y),u=(q.x-p.x)/L,v=(q.y-p.y)/L;s+=`<path d="M${p.x} ${p.y}L${q.x} ${q.y}" stroke="#7f9fb3" stroke-width="4.5"/>`;if(e.d){const X=q.x-u*27,Y=q.y-v*27;s+=`<path d="M${X} ${Y}L${X-u*17-v*9} ${Y-v*17+u*9}L${X-u*17+v*9} ${Y-v*17-u*9}z" fill="#1668c7"/>`}
  if(e.w){const X=p.x+(q.x-p.x)*(x.z||.5),Y=p.y+(q.y-p.y)*(x.z||.5),h=Math.max(14,[...e.w].length*8+4);s+=`<rect x="${X-h}" y="${Y-14}" width="${2*h}" height="28" rx="14" fill="#fff" stroke="#7f9fb3" stroke-width="2"/><text x="${X}" y="${Y+6}" text-anchor="middle" font-size="17" font-weight="700" fill="#1c2b3a">${e.w}</text>`}}
 for(const p of V){const h=hw(p.l);s+=(em(p.l)?`<circle cx="${p.x}" cy="${p.y}" r="23" fill="#fff7d6" stroke="#1c2b3a" stroke-width="2.5"/>`:`<rect x="${p.x-h}" y="${p.y-20}" width="${2*h}" height="40" rx="12" fill="#fff7d6" stroke="#1c2b3a" stroke-width="2.5"/>`)+`<text x="${p.x}" y="${p.y+(em(p.l)?8:6)}" text-anchor="middle" font-size="${em(p.l)?21:16}" font-weight="700" fill="#1c2b3a">${p.l}</text>`}
 return `<svg class="nt" style="max-width:${Math.round(W*(x.s||1.25))}px" viewBox="0 0 ${W} ${H}" role="img" aria-label="${x.t||'점과 선으로 그린 그림. '+es}">${s}</svg>`};
// 쌓기: 맨 위부터. n은 크기(1부터)
const pile=(s,big)=>`<div class="pl">${sp(s).map(t=>{const m=/^([rbygop])(\d)?$/.exec(t);return `<span style="background:${CO[m[1]]};width:${big?60+46*m[2]:150}px">${big?m[2]:CN[m[1]]}</span>`}).join('')}</div>`;
// 하는 시간을 막대로: [이름, 시작, 끝]
const bars=(A,M)=>{const U=300/(M-1),y=i=>34+i*36;let s='';for(let t=1;t<=M;t++)s+=`<path d="M${70+(t-1)*U} 26V${y(A.length)}" stroke="#cfe3ef" stroke-width="2"/><text x="${70+(t-1)*U}" y="18" text-anchor="middle" font-size="15" font-weight="700" fill="#4a6072">${t}시</text>`;
 A.forEach(([n,a,b],i)=>{s+=`<text x="4" y="${y(i)+22}" font-size="17" font-weight="700" fill="#1c2b3a">${n}</text><rect x="${70+(a-1)*U}" y="${y(i)+4}" width="${(b-a)*U}" height="26" rx="8" fill="${Object.values(CO)[i%6]}" stroke="#1c2b3a" stroke-width="2"/>`});return `<svg class="nt" style="max-width:520px" viewBox="0 0 392 ${y(A.length)+4}" role="img" aria-label="${A.map(a=>`${a[0]} ${a[1]}시부터 ${a[2]}시까지`).join(', ')}">${s}</svg>`};
// 거북이가 그린 선: F 앞으로, R 오른쪽으로 돌기, L 왼쪽으로 돌기. 처음에는 위를 본다
const DX=[0,1,0,-1],DY=[-1,0,1,0];
const turtle=(s,x=0,y=0,d=0)=>{const P=[[x,y]];for(const c of s.replace(/ /g,'')){if(c==='R')d=(d+1)%4;else if(c==='L')d=(d+3)%4;else{x+=DX[d];y+=DY[d];P.push([x,y])}}return {P,x,y,d}};
const trace=s=>{const P=turtle(s).P,a=Math.min(...P.map(p=>p[0])),b=Math.min(...P.map(p=>p[1])),U=34,Q=P.map(p=>[16+(p[0]-a)*U,16+(p[1]-b)*U]),W=Math.max(...Q.map(q=>q[0]))+16,H=Math.max(...Q.map(q=>q[1]))+16;return `<svg class="px" style="width:${W}px" viewBox="0 0 ${W} ${H}" role="img" aria-label="선 그림"><polyline points="${Q.map(q=>q.join()).join(' ')}" fill="none" stroke="#1668c7" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${Q[0][0]}" cy="${Q[0][1]}" r="9" fill="#ff8a75" stroke="#1c2b3a" stroke-width="2"/></svg>`};
// 정답을 다시 풀어 확인할 때 쓰는 도구(점검용)
const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i),perms=a=>a.length<2?[a]:a.flatMap((x,i)=>perms([...a.slice(0,i),...a.slice(i+1)]).map(p=>[x,...p])),subs=a=>a.reduce((r,x)=>[...r,...r.map(s=>[...s,x])],[[]]),sum=a=>a.reduce((x,y)=>x+y,0),pick=(X,f)=>X.map((x,i)=>f(x,i)?i+1:0).filter(Boolean);
const steps=(s,ok,nx)=>{let F=[s],n=0;const seen=new Set([JSON.stringify(s)]);while(F.length){if(F.some(ok))return n;n++;F=F.flatMap(nx).filter(y=>{const k=JSON.stringify(y);return !seen.has(k)&&seen.add(k)})}return null};
const adj=(es,k)=>netE(es).flatMap(e=>e.a===k?[[e.b,+e.w||1]]:e.b===k&&!e.d?[[e.a,+e.w||1]]:[]),nodes=es=>[...new Set(netE(es).flatMap(e=>[e.a,e.b]))];
const dists=(es,s)=>{const D={[s]:0};for(let i=0;i<30;i++)for(const k of Object.keys(D))for(const [b,w] of adj(es,k))if(D[b]==null||D[b]>D[k]+w)D[b]=D[k]+w;return D};
const MV={'→':[0,1],'←':[0,-1],'↑':[-1,0],'↓':[1,0]},find=(B,t)=>{for(let r=0;r<B.length;r++){const c=sp(B[r]).indexOf(t);if(c>=0)return [r,c]}},at=(B,r,c)=>B[r]&&sp(B[r])[c];
const walk=(B,s,m)=>{let [r,c]=find(B,s);for(const k of m.replace(/ /g,'')){r+=MV[k][0];c+=MV[k][1]}return at(B,r,c)};
