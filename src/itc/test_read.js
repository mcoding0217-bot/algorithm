// Python·C언어 화면 점검: 정답을 넣어 500점, 틀린 답을 넣어 0점이 나오는지, 넘치는 곳이 없는지 본다. WIDE와 EX는 test.sh가 정한다
const bad=[],out=[];sessionStorage.clear();
await Promise.all(EX.map(async m=>{const f=document.createElement('iframe');f.style.cssText=`width:${WIDE}px;height:800px`;f.src=`/${m}/index.html`;const l=new Promise(r=>f.onload=r);document.body.append(f);await l;const d=f.contentDocument,W=f.contentWindow,E=s=>W.eval(s),$=i=>d.getElementById(i);W.confirm=()=>true;const Q=E('Q');
 const over=t=>{if(d.documentElement.scrollWidth>WIDE)bad.push(`${m} ${t} 넘침 ${d.documentElement.scrollWidth}`)},click=x=>{const j=Q[E('k')].x.indexOf(x);$('op').children[j].click()},type=v=>{$('in').value=v;$('in').dispatchEvent(new W.Event('input'))};
 if(Q.length!==35||Q.reduce((a,q)=>a+q.p,0)!==500)bad.push(m+' 문항');
 for(const [i,q] of Q.entries()){$('ns').children[i].click();over(i+1);if($('nm').textContent!==`문제 ${i+1}`||!$('sol').hidden)bad.push(m+' 답이 보임');if($('cc').textContent!==q.s)bad.push(m+' 코드');if(q.x.length){if($('op').children.length!==5||new Set(q.x).size!==5||!q.x.includes(q.r))bad.push(`${m} ${i+1} 보기`);click(q.r)}else type(' '+q.r.replace(/ /g,'  ')+' ')}
 $('fin').click();if($('rs1').textContent!=='500점')bad.push(m+' 총점 '+$('rs1').textContent);over('결과');for(let i=0;i<35;i++){$('ns').children[i].click();over('풀이 '+(i+1));if(/\{ans\}|undefined|`/.test($('sol').textContent))bad.push(`${m} 풀이 ${i+1}`)}
 if((await E('paper()')).width!==1200)bad.push('그림');out.push(m+' '+[...$('rk').querySelectorAll('span')].map(x=>x.textContent.split('점')[0]).join('/'));
 $('again').click();for(const [i,q] of Q.entries()){$('ns').children[i].click();if(q.x.length)click(q.x.find(x=>x!==q.r));else type(q.r+'0')}$('fin').click();if($('rs1').textContent!=='0점')bad.push(m+' 틀린 답 '+$('rs1').textContent);f.remove()
}));return {out:out.sort(),bad}
