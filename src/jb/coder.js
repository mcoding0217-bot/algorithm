
// 직접 실행해 보기: 일꾼(worker) 안에서 돌려서 끝나지 않는 반복도 멈출 수 있어요
function runJS(code,input,ms=3000){return new Promise(res=>{const W='(()=>{'+show+`;onmessage=({data:d})=>{let n=0,k=0;const L=d.i?d.i.split('\\n'):[];console.log=(...a)=>{if(++n<=300)postMessage({p:a.map(x=>show(x)).join(' ')});else if(n===301)postMessage({p:'... 너무 많아서 여기까지만 보여 줘요.'})};self.prompt=()=>{if(k>=L.length){const e=Error('');e.name='NoInput';throw e}return L[k++]};
 const u=URL.createObjectURL(new Blob([d.c],{type:'text/javascript'}));try{importScripts(u);postMessage({ok:1})}catch(e){const m=String(e&&e.stack).match(new RegExp(u.split('/').pop()+':([0-9]+)'));postMessage({err:{type:e&&e.name||'Error',msg:String(e&&e.message||e),line:m?+m[1]:0}})}}})()`;
 const w=new Worker(URL.createObjectURL(new Blob([W],{type:'text/javascript'}))),out=[],end=async err=>{clearTimeout(t);w.terminate();if(err&&err.type==='SyntaxError'&&!err.line)err=await where(code,err);res({out,err})},t=setTimeout(()=>end({type:'Timeout',msg:''}),ms);
 w.onmessage=({data:d})=>d.p!=null?out.push(d.p):end(d.err);w.postMessage({c:code,i:input})})}
function coder(id,p){const el=$(id);el.innerHTML=`<div class="tr"><div><h4>자바스크립트 코드</h4><div class="ed"><textarea class="cd" spellcheck="false" autocapitalize="off" wrap="off" aria-label="자바스크립트 코드"></textarea></div><div class="btns"><button class="btn go">실행하기</button><button class="btn b rs">처음 코드로</button></div></div>
 <div><div class="own ip"><label>입력 데이터 (prompt가 한 줄씩 받아요)<textarea spellcheck="false"></textarea></label></div><h4 style="margin-top:12px">출력 화면</h4><div class="out" aria-live="polite"> </div><div class="er" role="alert"></div></div></div><h3>바꿔 보기</h3><ul>${p.try.map(x=>`<li>${x}</li>`).join('')}</ul>`;
 const q=s=>el.querySelector(s),ta=q('.cd'),ip=q('.ip textarea'),fit=()=>{ta.rows=Math.max(5,ta.value.split('\n').length+1);q('.ip').hidden=!/prompt/.test(ta.value)};
 const go=async()=>{const b=q('.go');b.disabled=true;q('.er').innerHTML='';q('.out').textContent=' ';const odd=lint(ta.value),r=odd?{out:[],err:odd}:await runJS(ta.value,ip.value.replace(/\r|\n+$/g,''));b.disabled=false;const e=r.err;
  q('.out').textContent=r.out.join('\n')||(e?' ':'(보여 줄 것이 없어요. console.log를 썼는지 확인해요.)');
  if(e)q('.er').innerHTML=`<p><b>${e.line?e.line+'번째 줄을 봐요.':'프로그램이 멈췄어요.'}</b> ${e.type==='NoInput'?'입력이 모자라요. 입력 데이터 칸에 한 줄을 더 써 주세요.':easy(e)}</p>`};
 q('.go').onclick=go;q('.rs').onclick=()=>{ta.value=p.code;ip.value=p.inp||'';q('.er').innerHTML='';q('.out').textContent=' ';fit()};ta.oninput=fit;
 ta.onkeydown=e=>{if(e.isComposing)return;const ins=t=>{e.preventDefault();if(!document.execCommand('insertText',false,t)){ta.setRangeText(t,ta.selectionStart,ta.selectionEnd,'end');fit()}},l=ta.value.slice(0,ta.selectionStart).split('\n').pop();
  if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();go()}else if(e.key==='Enter')ins('\n'+l.match(/^ */)[0]+(/[{(\[]\s*(\/\/.*)?$/.test(l)?'  ':''));else if(e.key==='Tab'&&!e.shiftKey)ins('  ');else if(e.key==='Escape')q('.go').focus()};
 el.set=(c,i='')=>{ta.value=c;ip.value=i;fit()};q('.rs').onclick()}
