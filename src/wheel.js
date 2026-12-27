// 원형 게임판 그림. pos: 화살표 자리, goals: 목표 자리들, arc: 움직인 칸 수(+시계, -반시계)
function wheelSVG(n,pos,goals,arc,from,labels){
  const P=(r,a)=>[150+r*Math.sin(a),150-r*Math.cos(a)].map(v=>v.toFixed(1)).join(' '),T=2*Math.PI/n;
  let s='';
  for(let i=0;i<n;i++){
    const a=(i-.5)*T,b=(i+.5)*T,g=goals.includes(i);
    s+=n===1?`<circle cx="150" cy="150" r="140" fill="${g?'#ffd84d':'#dff3e6'}"/>`
     :`<path d="M150 150L${P(140,a)}A140 140 0 0 1 ${P(140,b)}Z" fill="${g?'#ffd84d':i%2?'#eef8f1':'#d9f0e2'}" stroke="#fff" stroke-width="3"/>`;
    const [x,y]=P(118,i*T).split(' ');
    s+=`<text x="${x}" y="${y}" text-anchor="middle" dominant-baseline="central" font-size="${n>16?14:21}" font-weight="700" fill="#1c2b3a">${labels?labels[i]:i}</text>`;
  }
  if(arc){
    const a=from*T,b=a+arc*T,c=arc>0?'#1668c7':'#c93b1c',big=Math.abs(arc*T)>Math.PI?1:0,d=arc>0?1:0;
    s+=`<path d="M${P(88,a)}A88 88 0 ${big} ${d} ${P(88,b)}" fill="none" stroke="${c}" stroke-width="9" stroke-linecap="round"/><circle cx="${P(88,b).split(' ')[0]}" cy="${P(88,b).split(' ')[1]}" r="10" fill="${c}"/>`;
  }
  const deg=pos*360/n;
  s+=`<g transform="rotate(${deg} 150 150)"><path d="M150 74L163 104H155V150H145V104H137Z" fill="#1c2b3a"/></g><circle cx="150" cy="150" r="17" fill="#fff" stroke="#1c2b3a" stroke-width="5"/>`;
  return `<svg viewBox="0 0 300 300" role="img" aria-label="${n}칸 원형 게임판, 화살표는 ${labels?'숫자 '+labels[pos]:pos+'번 자리'}">${s}</svg>`;
}
