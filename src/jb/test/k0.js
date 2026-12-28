const LS=['jblog','jbvar','jbprompt','jbif','jbfor','jbwhile','jbfor2','jbarray','jbarray2','jbstring','jbfunction','jbrecursion','jbobject','jbclass'];
const open=(p,w=1200)=>new Promise(r=>{const f=document.createElement('iframe');f.style.cssText=`width:${w}px;height:800px;position:absolute;left:0;top:0`;f.src='/'+p+'/index.html';f.onload=()=>r(f);document.body.append(f)});
const pool=async(a,fn,n=8)=>{const q=a.map((x,i)=>[x,i]),o=[];await Promise.all([...Array(n)].map(async()=>{while(q.length){const [x,i]=q.shift();o[i]=await fn(x,i)}}));return o};
const bad=[];let cnt={};const inc=k=>cnt[k]=(cnt[k]||0)+1;
