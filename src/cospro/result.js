// 결과표: 시험을 끝낸 순간의 기록을 END에 담아 둬요. 끝낸 뒤에 더 푼 것은 들어가지 않아요
let END=null;try{END=JSON.parse(sessionStorage.getItem(KEY+'-end'))}catch(e){}
const NO=/\d+$/.exec(KEY)[0],LV='COS Pro {{LEVEL}}({{LANG}})',MARK={ok:'정답',no:'오답',see:'정답 봄','':'미제출'},clock=()=>{let t=null;try{t=JSON.parse(sessionStorage.getItem(KEY+'-timer'))}catch(e){}return t};
const span=ms=>ms===null?'재지 않음':ms>=6e4?`${ms/6e4|0}분 ${(ms/1000|0)%60}초`:`${ms/1000|0}초`;
function sums(){const by=Object.keys(KIND).map(x=>{const L=END.r.filter((_,i)=>Q[i].k===x);return{n:KIND[x],all:L.length,ok:L.filter(r=>r[0]==='ok').length}}),ok=by.reduce((a,b)=>a+b.ok,0),low=Math.min(...by.map(b=>b.ok/b.all)),weak=by.filter(b=>b.ok/b.all===low).map(b=>b.n);
 return{by,score:ok*100,tip:ok===10?'모든 문제를 맞혔어요. 정말 대단해요!':weak.length===by.length?'틀린 문제의 풀이를 읽고 다시 풀어 봐요.':`${weak.join(', ')} 문제를 더 연습하면 점수가 올라가요.`}}
function result(){const on=!!END;$('res').hidden=!on;document.body.classList.toggle('done',on);$('fin').textContent=on?'결과표 보기':'시험 끝내기';$('fin2').textContent=$('fin').textContent;if(!on)return;const s=sums(),pass=s.score>=600;
 $('rs1').textContent=`${s.score}점`;$('rs2').textContent=pass?'합격':'불합격';$('rs5').textContent=pass?'합격 점수 600점을 채웠어요!':`합격 점수 600점까지 ${600-s.score}점 남았어요.`;$('rs2').className=pass?'ok':'no';$('rs3').textContent=`걸린 시간 ${span(END.t)} · ${END.d}`;$('rs4').textContent=s.tip;
 $('rk').innerHTML=s.by.map(b=>`<li><b>${b.n}</b><span>${b.all}문제 중 ${b.ok}문제</span><i><u style="width:${b.ok/b.all*100}%"></u></i></li>`).join('');
 $('rt1').innerHTML=END.r.map(([c,n],i)=>`<tr><td>${i+1}</td><td><button type="button" data-i="${i}">${Q[i].n}</button><small>${KIND[Q[i].k]}</small></td><td><span class="mk ${c}">${MARK[c]}</span></td><td>${c==='ok'?100:0}점</td><td class="tr">${n?n+'번':'-'}</td></tr>`).join('')}
const see=()=>{$('res').scrollIntoView({block:'start'});$('rh').focus({preventScroll:true})};
function finish(){if(END)return;let c=clock();if(c&&c.st==='run'&&c.end>Date.now()){$('tg1').click();c=clock()}
 const ms=!c||c.st==='ready'?null:c.st==='over'||c.st==='run'?LIMIT:LIMIT-c.left,d=new Date();
 END={r:Q.map((_,i)=>[state(i),N[i]||0]),t:ms,d:`${d.getFullYear()}년 ${d.getMonth()+1}월 ${d.getDate()}일`};try{sessionStorage.setItem(KEY+'-end',JSON.stringify(END))}catch(e){}result();see()}
$('fin').onclick=$('fin2').onclick=()=>{if(END)return see();const n=Q.filter((_,i)=>!S[i]).length;if(!n||confirm(`아직 맞히지 못한 문제가 ${n}개 있어요. 시험을 끝내고 결과를 볼까요?`))finish()};
$('rt1').onclick=e=>{const b=e.target.closest('button');if(b)show(+b.dataset.i,true)};
// 50분이 지나면 타이머가 fin이 돼요. 그때 결과표를 저절로 보여 줘요
new MutationObserver(()=>{if($('tm').className==='fin'&&!END)finish()}).observe($('tm'),{attributes:true,attributeFilter:['class']});
const who=$('who');try{who.value=sessionStorage.getItem('cos-name')||''}catch(e){}who.oninput=()=>{try{sessionStorage.setItem('cos-name',who.value)}catch(e){}};
// 저장할 그림. 화면을 찍지 않고 캔버스에 직접 그려요
async function paper(){try{const all=$('res').textContent+who.value+'명문코딩컴퓨터학원 알고리즘 교실 COS Pro 급(C++파이썬) 모의고사 회 결과표 이름: 유형 600점부터 합격 정답 오답 정답 봄 미제출 0123456789';await Promise.all([document.fonts.load('40px Jua',all),document.fonts.load('26px "Gowun Dodum"',all)])}catch(e){}
 const c=document.createElement('canvas'),g=c.getContext('2d'),s=sums(),pass=s.score>=600,J='Jua,"Malgun Gothic",sans-serif',D='"Gowun Dodum","Malgun Gothic",sans-serif';c.width=1200;c.height=1560;
 const box=(x,y,w,h,f,r=26)=>{g.fillStyle=f;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()},put=(t,x,y,z,f=J,col='#1c2b3a',al='left',max)=>{g.font=`${z}px ${f}`;while(max&&z>16&&g.measureText(t).width>max)g.font=`${--z}px ${f}`;g.fillStyle=col;g.textAlign=al;g.textBaseline='middle';g.fillText(t,x,y)};
 box(0,0,1200,1560,'#eaf7ff',0);put('명문코딩컴퓨터학원 알고리즘 교실',60,62,28);put(`${LV} 모의고사 ${NO}회 결과표`,60,130,52);
 const nm=who.value.trim();put(nm?`이름: ${nm}`:'이름:',60,206,32,D,'#1c2b3a','left',620);if(!nm){g.fillStyle='#8aa0ae';g.fillRect(150,226,330,2)}put(END.d,1140,206,28,D,'#4a6072','right');
 box(60,250,520,270,'#fff');put('총점',100,300,32,J,'#4a6072');put(`${s.score}점`,320,358,96,J,'#1668c7','center');box(130,418,170,58,pass?'#bfe6cb':'#ffc3b0',29);put(pass?'합격':'불합격',215,448,34,J,pass?'#0c4a24':'#7a1c05','center');put('600점부터 합격',320,448,26,D,'#4a6072');put(`걸린 시간 ${span(END.t)}`,320,497,26,D,'#4a6072','center');
 box(600,250,540,270,'#fff');s.by.forEach((b,i)=>{const y=(s.by.length<3?322:292)+i*(s.by.length<3?100:78);put(b.n,630,y,28);put(`${b.all}문제 중 ${b.ok}문제`,1110,y,26,D,'#4a6072','right');box(630,y+22,480,16,'#e3edf3',8);if(b.ok)box(630,y+22,480*b.ok/b.all,16,'#1668c7',8)});
 box(60,540,1080,850,'#fff');put('번호',115,580,26,J,'#4a6072','center');put('문제',170,580,26,J,'#4a6072');put('유형',640,580,26,J,'#4a6072');put('결과',865,580,26,J,'#4a6072','center');put('점수',985,580,26,J,'#4a6072','center');put('제출',1085,580,26,J,'#4a6072','center');
 const col={ok:['#bfe6cb','#0c4a24'],no:['#ffc3b0','#7a1c05'],see:['#e3d6ff','#43258f'],'':['#e8eff4','#4a6072']};
 END.r.forEach(([k,n],i)=>{const y=642+i*76;g.fillStyle='#cfe3ef';g.fillRect(90,y-38,1020,2);put(i+1,115,y,28,D,'#1c2b3a','center');put(Q[i].n,170,y,28,D,'#1c2b3a','left',455);put(KIND[Q[i].k],640,y,26,D,'#4a6072');box(800,y-24,130,48,col[k][0],24);put(MARK[k],865,y+1,25,J,col[k][1],'center');put(k==='ok'?'100점':'0점',985,y,26,D,'#1c2b3a','center');put(n?n+'번':'-',1085,y,26,D,'#4a6072','center')});
 box(60,1410,1080,90,'#fff3b8');put(s.tip,600,1456,30,J,'#1c2b3a','center',1020);return c}
$('sv').onclick=async()=>{const b=$('sv');b.disabled=true;try{const c=await paper(),f=await new Promise(r=>c.toBlob(r,'image/png')),a=document.createElement('a');a.href=URL.createObjectURL(f);a.download=`${LV} 모의고사 ${NO}회 결과표${who.value.trim()?' '+who.value.trim().replace(/[\\/:*?"<>|]/g,''):''}.png`;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),9e3);$('sm').textContent='그림 파일로 저장했어요. 내려받은 파일을 확인해 보세요.'}catch(e){$('sm').textContent='저장하지 못했어요. 다시 눌러 보세요.'}b.disabled=false};
const again0=$('again').onclick;$('again').onclick=()=>{const e=!!END;if(e&&!S.some(Boolean)&&!C.some(Boolean)&&!confirm('결과표를 지우고 처음부터 다시 풀까요?'))return;again0();if(e&&!S.some(Boolean)&&!C.some(Boolean)){END=null;try{sessionStorage.removeItem(KEY+'-end')}catch(x){}$('sm').textContent='';result()}};
result();
