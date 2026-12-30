
// 이 파일을 Worker로 열면 받은 코드를 실행해 결과를 돌려줘요. {c:코드, i:입력}을 받으면 입력을 cin에 넣어요(3급). 위의 실행기는 cpp-editor/src/engine.js와 같아요
if(typeof document==='undefined'){const K=CPP_ENGINE();onmessage=e=>{let o='',r;try{const d=e.data,s=typeof d==='string',R=new K.Runner(s?d:d.c,false,s=>o+=s);if(!s)R.C.inputs=[...d.i.split('\n').map(K.u8),null];r=R.go()}catch(x){r={st:'error',ph:'unsup',line:null,ko:''}}postMessage({st:r.st,ph:r.ph,line:r.line,ko:r.ko,o:K.un8(o)})}}
