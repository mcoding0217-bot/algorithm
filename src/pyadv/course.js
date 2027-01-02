// 별 모으기: 맞힌 문제마다 별 하나. 수업 쪽이 남긴 기록(창을 닫을 때까지)을 읽어요
(()=>{const P='{{PLAN}}'.split(',').map(x=>x.split(':')),get=k=>{try{return JSON.parse(sessionStorage.getItem(k))||{}}catch(e){return{}}};
const RANK=[[0,'알'],[9,'갓 깬 아기 뱀'],[40,'호기심 많은 뱀'],[100,'날쌘 뱀'],[200,'똑똑한 뱀'],[320,'마법사 뱀'],[432,'파이썬 왕']];
const draw=()=>{let sum=0,all=0;for(const [k,n] of P){const v=Object.values(get(k)).filter(x=>x===1).length;sum+=v;all+=+n;const a=document.querySelector(`.cards a[href*="/${k}/"]`);let s=a.querySelector('.st1');if(!s){s=document.createElement('p');s.className='st1';a.append(s)}s.textContent=v?`★ ${v} / ${n}`+(v>=n?' 완성!':''):`☆ 0 / ${n}`}
 const i=RANK.findLastIndex(r=>sum>=r[0]),nx=RANK[i+1];document.getElementById('star').innerHTML=`<img src="../pyadv/pai_${sum?'yay':'hi'}.png" alt="아기 뱀 파이" width="96" height="96"><div><p><b>별 ${sum}개</b> / ${all}개 · 지금은 <b>${RANK[i][1]}</b></p><div class="bar"><i style="width:${sum/all*100}%"></i></div><p>${nx?`${nx[0]-sum}개를 더 모으면 <b>${nx[1]}</b>이 돼요!`:'모든 별을 모았어요! 정말 대단해요!'} 별은 창을 닫으면 처음으로 돌아가요.</p></div>`};
draw();addEventListener('pageshow',draw)})();
