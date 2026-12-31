// 2교시 화면 점검: 정답 코드를 브라우저의 실행기로 채점해 만점이 나오는지 본다. LANG과 EX는 test.sh가 정한다
const bad=[],out=[];sessionStorage.clear();sessionStorage.setItem('koi-lang',LANG);
await Promise.all(EX.map(async m=>{const f=document.createElement('iframe');f.style.cssText=`width:${WIDE}px;height:800px`;f.src=`/koicode${m}/index.html`;const l=new Promise(r=>f.onload=r);document.body.append(f);await l;const d=f.contentDocument,W=f.contentWindow,E=s=>W.eval(s),$=i=>d.getElementById(i);W.confirm=()=>true;
 const Q=E('Q'),wait=async()=>{for(let i=0;i<550;i++){await new Promise(r=>setTimeout(r,100));if(!$('go').disabled)return}bad.push(m+' 끝나지 않음')};
 for(let i=0;i<3;i++){const q=Q[i];$('ns').children[i].click();if(d.documentElement.scrollWidth>WIDE)bad.push(`${m} ${q.n} 넘침`);const put=c=>{$('ta').value=c;$('ta').dispatchEvent(new W.Event('input'))};
  put(q[LANG]);$('run').click();await wait();if(($('fb').textContent.match(/결과가 같아요/g)||[]).length!==q.ex.length)bad.push(`${m} ${q.n} 예제: ${$('fb').textContent.slice(0,200)}`);
  const t=performance.now();$('go').click();await wait();const s=((performance.now()-t)/1000).toFixed(1);if(E('got')(i)!==q.p)bad.push(`${m} ${q.n} ${E('got')(i)}/${q.p}: ${$('fb').textContent.slice(0,240)}`);out.push(`${m}-${i+1} ${s}초`);
  if(d.documentElement.scrollWidth>WIDE)bad.push(`${m} ${q.n} 채점 뒤 넘침`)}
 $('fin').click();if($('rs1').textContent!=='400점')bad.push(m+' 총점 '+$('rs1').textContent);if(!$('sol').textContent.includes('정답 코드'))bad.push(m+' 풀이');if((await E('paper()')).width!==1200)bad.push('그림');
 if(m===1&&LANG==='cpp'){$('again').click();$('ns').children[2].click();$('ta').value=E('HEAD')+'int a[20000];\nint main(){int n,k,c=0;cin>>n>>k;for(int i=0;i<n;i++)cin>>a[i];for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(a[i]+a[j]==k)c++;cout<<c;}';$('ta').dispatchEvent(new W.Event('input'));$('go').click();await wait();const g=E('got')(2);out.push('느린 풀이 '+g+'점');if(g!==80)bad.push('느린 풀이 '+g)}
}));return {LANG,out:out.sort(),bad}
