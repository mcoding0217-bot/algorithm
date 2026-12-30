
// 이 파일을 Worker로 열면 받은 코드를 실행해 결과를 돌려줘요. 위의 실행기는 cpp-editor/src/engine.js와 같아요
if(typeof document==='undefined'){const K=CPP_ENGINE();onmessage=e=>{let o='',r;try{r=new K.Runner(e.data,false,s=>o+=s).go()}catch(x){r={st:'error',ph:'unsup',line:null,ko:''}}postMessage({st:r.st,ph:r.ph,line:r.line,ko:r.ko,o:K.un8(o)})}}
