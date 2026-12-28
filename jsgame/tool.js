// 명문코딩 게임 도구: 파이게임 제로처럼 짧은 명령어로 자바스크립트 게임을 만들게 해 줘요.
// 그리기 명령을 모아 두면(_c) 화면을 맡은 쪽이 캔버스에 그려요. 학생 코드는 이 파일을 고치지 않아요.
(()=>{
const I={"apple": [40, 40], "ball": [40, 40], "balloon": [44, 64], "banana": [40, 40], "basket": [90, 50], "bomb": [40, 40], "boom": [64, 64], "cactus": [36, 54], "car": [76, 42], "cat": [64, 64], "cat_happy": [64, 64], "cloud": [90, 44], "coin": [32, 32], "dino1": [60, 64], "dino2": [60, 64], "dino_hit": [60, 64], "fish": [56, 36], "flag": [36, 38], "gem": [28, 26], "ghost": [38, 38], "heart": [32, 30], "hole": [110, 36], "laser": [10, 24], "mole": [70, 70], "mole_hit": [70, 70], "robot": [36, 36], "ship": [56, 60], "star": [40, 40], "tree": [60, 80], "ufo": [60, 40], "wall": [40, 40]},S=["boom", "coin", "jump", "laser", "over", "pop", "win"],COL=new Set('aliceblue antiquewhite aqua aquamarine azure beige bisque black blanchedalmond blue blueviolet brown burlywood cadetblue chartreuse chocolate coral cornflowerblue cornsilk crimson cyan darkblue darkcyan darkgoldenrod darkgray darkgreen darkgrey darkkhaki darkmagenta darkolivegreen darkorange darkorchid darkred darksalmon darkseagreen darkslateblue darkslategray darkslategrey darkturquoise darkviolet deeppink deepskyblue dimgray dimgrey dodgerblue firebrick floralwhite forestgreen fuchsia gainsboro ghostwhite gold goldenrod gray green greenyellow grey honeydew hotpink indianred indigo ivory khaki lavender lavenderblush lawngreen lemonchiffon lightblue lightcoral lightcyan lightgoldenrodyellow lightgray lightgreen lightgrey lightpink lightsalmon lightseagreen lightskyblue lightslategray lightslategrey lightsteelblue lightyellow lime limegreen linen magenta maroon mediumaquamarine mediumblue mediumorchid mediumpurple mediumseagreen mediumslateblue mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream mistyrose moccasin navajowhite navy oldlace olive olivedrab orange orangered orchid palegoldenrod palegreen paleturquoise palevioletred papayawhip peachpuff peru pink plum powderblue purple rebeccapurple red rosybrown royalblue saddlebrown salmon sandybrown seagreen seashell sienna silver skyblue slateblue slategray slategrey snow springgreen steelblue tan teal thistle tomato turquoise violet wheat white whitesmoke yellow yellowgreen'.split(' '));
let C=[],SD=[],now=0,jobs=[],ans=[],held=new Set(),logs=0;
const fail=(t,m)=>{const e=new Error(m);e.name=t;throw e};
const num=(what,...a)=>{for(const v of a)if(typeof v!=='number'||!isFinite(v))fail('NotNumber',`${what}: ${v}`)};
const col=c=>{if(typeof c!=='string'||!(COL.has(c.toLowerCase())||/^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(c)||/^rgba?\([\d\s.,%]+\)$/.test(c)))fail('NoColor',String(c));return c};
const fn=f=>{if(typeof f!=='function')fail('NotFunction',String(f));return f};
const get=n=>{try{return(0,eval)(n)}catch(e){}};
class Box{ // 네모의 위치 이름: Actor와 Rect가 함께 써요
 get left(){return this._x0} set left(v){this._x0=v} get top(){return this._y0} set top(v){this._y0=v}
 get right(){return this._x0+this.width} set right(v){this._x0=v-this.width}
 get bottom(){return this._y0+this.height} set bottom(v){this._y0=v-this.height}
 get centerx(){return this._x0+this.width/2} set centerx(v){this._x0=v-this.width/2}
 get centery(){return this._y0+this.height/2} set centery(v){this._y0=v-this.height/2}
 colliderect(o){if(!(o instanceof Box))fail('NotBox',Array.isArray(o)?'배열':String(o));return this.left<o.right&&this.right>o.left&&this.top<o.bottom&&this.bottom>o.top}
 collidepoint(x,y){num('collidepoint',x,y);return x>=this.left&&x<this.right&&y>=this.top&&y<this.bottom}
 distance_to(o){return Math.hypot(this.centerx-o.centerx,this.centery-o.centery)}
}
const hide=(o,k,v)=>Object.defineProperty(o,k,{value:v,writable:true,enumerable:false});
class Actor extends Box{
 constructor(image,x=0,y=0){super();hide(this,'_i','');this.image=image;num('위치',x,y);this.x=x;this.y=y;this.angle=0}
 get image(){return this._i} set image(n){if(!Object.hasOwn(I,n))fail('NoImage',String(n));this._i=n}
 get width(){return I[this._i][0]} get height(){return I[this._i][1]}
 get _x0(){return this.x-this.width/2} set _x0(v){this.x=v+this.width/2}
 get _y0(){return this.y-this.height/2} set _y0(v){this.y=v+this.height/2}
 draw(){num(this._i+'의 위치나 각도',this.x,this.y,this.angle);C.push(['a',this._i,this.x,this.y,this.angle])}
}
class Rect extends Box{
 constructor(x,y,width,height){super();num('네모',x,y,width,height);this.x=x;this.y=y;this.width=width;this.height=height}
 get _x0(){return this.x} set _x0(v){this.x=v} get _y0(){return this.y} set _y0(v){this.y=v}
}
const box=(w,a)=>{const[r]=a;if(r instanceof Rect){num(w,r.x,r.y,r.width,r.height);return[r.x,r.y,r.width,r.height,col(a[1])]}num(w,a[0],a[1],a[2],a[3]);return[...a.slice(0,4),col(a[4])]};
const screen={fill(c){C.push(['f',col(c)])},draw:{
 circle(x,y,r,c){num('동그라미',x,y,r);C.push(['c',x,y,r,col(c),0])},
 filled_circle(x,y,r,c){num('동그라미',x,y,r);C.push(['c',x,y,r,col(c),1])},
 rect(...a){const b=box('네모',a);C.push(['r',...b,0])},
 filled_rect(...a){const b=box('네모',a);C.push(['r',...b,1])},
 line(x1,y1,x2,y2,c){num('선',x1,y1,x2,y2);C.push(['l',x1,y1,x2,y2,col(c)])},
 text(t,x,y,o={}){num('글자의 위치',x,y);const f=o.fontsize??30;num('글자 크기',f);C.push(['t',String(t),x,y,o.center?'center':'topleft',f,col(o.color??'black'),0,'',[],'','',0])}}};
const NAMES=new Set(['LEFT','RIGHT','UP','DOWN','SPACE','RETURN','ESCAPE','BACKSPACE','LSHIFT','RSHIFT','LCTRL','RCTRL','COMMA','PERIOD','SLASH','MINUS','EQUALS','SEMICOLON',...'ABCDEFGHIJKLMNOPQRSTUVWXYZ',...[...'0123456789'].map(n=>'K_'+n),...Array.from({length:12},(_,i)=>'F'+(i+1))]);
const keys=new Proxy({},{get(_,k){if(typeof k!=='string')return;if(!NAMES.has(k))fail('NoKey','keys.'+k);return k}});
const keyboard=new Proxy({},{get(_,k){if(typeof k!=='string')return;const n=k.toUpperCase();if(k!==k.toLowerCase()||!NAMES.has(n))fail('NoKey','keyboard.'+k);return held.has(n)}});
const sounds=new Proxy({},{get(_,n){if(typeof n!=='string')return;if(!S.includes(n))fail('NoSound',n);return{play(){SD.push([n,'play'])},stop(){SD.push([n,'stop'])}}}});
const clock={
 schedule(f,t){num('시간',t);jobs.push({f:fn(f),t:now+t,v:0})},
 schedule_interval(f,t){num('시간',t);if(t<=0)fail('NotNumber','시간: '+t);jobs.push({f:fn(f),t:now+t,v:t})},
 unschedule(f){jobs=jobs.filter(j=>j.f!==fn(f))}};
const TW={linear:n=>n,accelerate:n=>n*n,decelerate:n=>-n*(n-2),accel_decel:n=>(n*=2)<1?.5*n*n:-.5*(--n*(n-2)-1),
 bounce_end:n=>n<1/2.75?7.5625*n*n:n<2/2.75?7.5625*(n-=1.5/2.75)*n+.75:n<2.5/2.75?7.5625*(n-=2.25/2.75)*n+.9375:7.5625*(n-=2.625/2.75)*n+.984375,
 out_elastic:n=>n<=0||n>=1?n:2**(-10*n)*Math.sin((n-.075)*2*Math.PI/.3)+1};
function animate(o,a){const{duration=1,tween='linear',on_finished,...to}=a||{};num('duration',duration);if(!Object.hasOwn(TW,tween))fail('NoTween',String(tween));
 const from={};for(const k in to){num(k,to[k],o[k]);from[k]=o[k];ans.forEach(x=>{if(x.o===o)delete x.to[k]})}ans.push({o,to,from,t:0,d:duration,w:TW[tween],e:on_finished&&fn(on_finished)})}
const random={randint(a,b){num('randint',a,b);return Math.floor(Math.random()*(b-a+1))+a},choice(l){if(!l||!l.length)fail('EmptyList','');return l[Math.floor(Math.random()*l.length)]}};
function remove(l,x){if(!Array.isArray(l))fail('NotList',String(l));const i=l.indexOf(x);if(i>=0)l.splice(i,1)}
Object.assign(globalThis,{Actor,Rect,keys,keyboard,sounds,clock,animate,random,remove});
Object.defineProperty(globalThis,'screen',{value:screen,writable:true,configurable:true});
const show=(v,d=0)=>typeof v==='string'?d?`"${v}"`:v:v instanceof Actor?`Actor(${v.image}, ${v.x}, ${v.y})`:v instanceof Rect?`Rect(${v.x}, ${v.y}, ${v.width}, ${v.height})`:typeof v==='function'?`함수 ${v.name}`:Array.isArray(v)?d>2?'[...]':`[${v.map(x=>show(x,d+1)).join(', ')}]`:v&&typeof v==='object'?d>2?'{...}':`{${Object.entries(v).map(([k,x])=>k+': '+show(x,d+1)).join(', ')}}`:String(v);
const G=globalThis._game={
 line:null,                     // 오류가 난 줄을 찾는 규칙. 화면을 맡은 쪽이 정해요
 log(print){console.log=(...a)=>{if(++logs<200)print(a.map(x=>show(x)).join(' '));else if(logs===200)print('... 너무 많아서 여기까지만 보여 줘요.')}},
 error(e){const m=G.line&&String(e&&e.stack).match(G.line);return{type:e&&e.name||'Error',msg:String(e&&e.message||e),line:m?+m[1]:0}},
 size(){return{W:get('WIDTH')||600,H:get('HEIGHT')||400}},
 start(run){try{run();return{...G.size(),go:1}}catch(e){return{err:G.error(e)}}},
 frame(dt,ev){C=[];SD=[];logs=0;const call=(n,...a)=>{const f=get(`typeof ${n}==='function'?${n}:null`);if(f)f(...a)};
  try{for(const[k,...a]of ev){
    if(k==='kd'){held.add(a[0]);call('on_key_down',a[0])}else if(k==='ku'){held.delete(a[0]);call('on_key_up',a[0])}
    else if(k==='md')call('on_mouse_down',a[0],a[1],a[2]);else if(k==='mu')call('on_mouse_up',a[0],a[1],a[2]);else call('on_mouse_move',a[0],a[1])}
   now+=dt;for(let i=0;i<1000;i++){const j=jobs.filter(x=>x.t<=now+1e-9).sort((a,b)=>a.t-b.t)[0];if(!j)break;if(j.v)j.t+=j.v;else jobs.splice(jobs.indexOf(j),1);j.f()}
   for(const a of[...ans]){a.t+=dt;const n=Math.min(1,a.t/a.d),w=n>=1?1:a.w(n);for(const k in a.to)a.o[k]=a.from[k]+(a.to[k]-a.from[k])*w;if(n>=1){ans.splice(ans.indexOf(a),1);if(a.e)a.e()}}
   call('update',dt);call('draw');return{c:C,s:SD,...G.size()}}catch(e){return{err:G.error(e),c:C,s:SD,...G.size()}}}};
})();
(()=>{
const IMGS={"apple": [40, 40], "ball": [40, 40], "balloon": [44, 64], "banana": [40, 40], "basket": [90, 50], "bomb": [40, 40], "boom": [64, 64], "cactus": [36, 54], "car": [76, 42], "cat": [64, 64], "cat_happy": [64, 64], "cloud": [90, 44], "coin": [32, 32], "dino1": [60, 64], "dino2": [60, 64], "dino_hit": [60, 64], "fish": [56, 36], "flag": [36, 38], "gem": [28, 26], "ghost": [38, 38], "heart": [32, 30], "hole": [110, 36], "laser": [10, 24], "mole": [70, 70], "mole_hit": [70, 70], "robot": [36, 36], "ship": [56, 60], "star": [40, 40], "tree": [60, 80], "ufo": [60, 40], "wall": [40, 40]},SNDS=["boom", "coin", "jump", "laser", "over", "pop", "win"];
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
// 그리기 명령을 캔버스에 그리기, 키 이름 바꾸기
const AT={topleft:[0,0],midtop:[.5,0],topright:[1,0],midleft:[0,.5],center:[.5,.5],midright:[1,.5],bottomleft:[0,1],midbottom:[.5,1],bottomright:[1,1]};
function paint(g,cs,pic){for(const c of cs){const k=c[0];
 if(k==='f'){g.fillStyle=c[1];g.fillRect(0,0,g.canvas.width,g.canvas.height)}
 else if(k==='a'){const i=pic[c[1]];if(!i||!i.naturalWidth)continue;g.save();g.translate(c[2],c[3]);g.rotate(-c[4]*Math.PI/180);g.drawImage(i,-i.naturalWidth/2,-i.naturalHeight/2);g.restore()}
 else if(k==='c'){if(c[3]<=0)continue;g.beginPath();g.arc(c[1],c[2],Math.max(.5,c[5]?c[3]:c[3]-.5),0,7);if(c[5]){g.fillStyle=c[4];g.fill()}else{g.strokeStyle=c[4];g.lineWidth=1;g.stroke()}}
 else if(k==='r'){if(c[6]){g.fillStyle=c[5];g.fillRect(c[1],c[2],c[3],c[4])}else{g.strokeStyle=c[5];g.lineWidth=1;g.strokeRect(c[1]+.5,c[2]+.5,c[3]-1,c[4]-1)}}
 else if(k==='l'){g.strokeStyle=c[5];g.lineWidth=1;g.beginPath();g.moveTo(c[1]+.5,c[2]+.5);g.lineTo(c[3]+.5,c[4]+.5);g.stroke()}
 else{const [,t,x,y,at,fs,col,ow,oc,sh,sc,bg,an]=c,L=t.split('\n'),e=fs*.6875,lh=Math.round(fs*.7);g.save();g.font=`bold ${e}px FreeSans,Arial,"Malgun Gothic","Apple SD Gothic Neo",sans-serif`;g.textBaseline='alphabetic';
  const w=Math.max(...L.map(s=>g.measureText(s).width)),h=lh*L.length,[ax,ay]=AT[at];g.translate(x,y);g.rotate(-an*Math.PI/180);g.translate(-w*ax,-h*ay);if(bg){g.fillStyle=bg;g.fillRect(0,0,w,h)}
  const put=(f,dx,dy)=>L.forEach((s,i)=>g[f](s,dx,dy+i*lh+fs*.56));if(sh.length){g.fillStyle=sc;put('fillText',sh[0]*fs/18,sh[1]*fs/18)}if(ow){g.strokeStyle=oc;g.lineWidth=ow*fs/9;g.lineJoin='round';put('strokeText',0,0)}g.fillStyle=col;put('fillText',0,0);g.restore()}}}
const KEY={ArrowLeft:'LEFT',ArrowRight:'RIGHT',ArrowUp:'UP',ArrowDown:'DOWN',Space:'SPACE',Enter:'RETURN',Escape:'ESCAPE',ShiftLeft:'LSHIFT',ShiftRight:'RSHIFT',ControlLeft:'LCTRL',ControlRight:'RCTRL',Backspace:'BACKSPACE',Comma:'COMMA',Period:'PERIOD',Slash:'SLASH',Minus:'MINUS',Equal:'EQUALS',Semicolon:'SEMICOLON'};
const keyOf=c=>KEY[c]||(/^Key[A-Z]$/.test(c)?c[3]:/^Digit\d$/.test(c)?'K_'+c[5]:/^F\d+$/.test(c)?c:null);
// 자바스크립트 오류를 쉬운 말로 풀어요
const GAME=typeof IMGS!=='undefined';
function easy(e){const m=e.msg||'',t=e.type;let r;const c=x=>`<code>${esc(x)}</code>`;
 if(t==='Timeout')return '끝나지 않는 반복이 있는 것 같아요. <code>while</code>이나 <code>for</code>의 조건을 확인해요.'+(GAME?' 게임을 움직일 때는 1초에 60번 저절로 불리는 <code>update()</code>를 써요.':'');
 if(t==='OneEqual')return '<code>=</code>는 "넣기"예요. 같은지 물어볼 때는 등호 세 개 <code>===</code>를 써요. 자바스크립트는 이 실수를 알려 주지 않아서 이 화면이 대신 찾아 줘요.';
 if(t==='ForComma')return '<code>for</code>의 괄호 안은 쉼표가 아니라 쌍반점(;)으로 나눠요. <code>for (let i = 0; i < 3; i++)</code>처럼 써요.'.replace('< 3','&lt; 3');
 if(t==='SyntaxError'){
  if(/shorthand property/i.test(m))return '객체의 중괄호 안에서는 <code>=</code> 대신 쌍점(:)을 써요. <code>{ age: 12 }</code>처럼 써요.';
  if(/Unexpected end|missing } |end of script/i.test(m))return '중괄호를 열고 닫지 않았어요. <code>{</code>의 개수와 <code>}</code>의 개수가 같은지 세어 봐요.';
  if(r=m.match(/Identifier '(\S+)' has already|redeclaration of \w+ (\S+)/))return `${c(r[1]||r[2])} 이름의 상자를 두 번 만들었어요. 처음 만들 때만 <code>let</code>을 쓰고, 값을 바꿀 때는 <code>let</code> 없이 써요.`;
  if(/missing \) after|Unexpected token '\{'/.test(m))return '소괄호를 닫지 않았어요. <code>(</code>와 <code>)</code>가 짝이 맞는지 봐요. 쉼표가 빠졌을 때도 있어요.';
  if(/Unexpected token '}'/.test(m))return '중괄호 <code>}</code>가 하나 더 있거나, 바로 앞줄이 끝나지 않았어요.';
  if(/Invalid or unexpected token|unterminated|not terminated/i.test(m))return '따옴표를 닫지 않았거나, 쓸 수 없는 글자가 들어 있어요.';
  if(/Missing initializer/.test(m))return '<code>const</code>는 만들 때 바로 값을 넣어야 해요.';
  if(/Unexpected identifier/.test(m))return '낱말 사이에 무엇이 빠졌어요. 쉼표, <code>+</code>, 괄호, 명령어의 철자를 확인해요.';
  return '괄호, 따옴표, 쉼표가 빠졌는지 살펴보세요. 바로 윗줄이 틀렸을 때도 있어요.'}
 if(r=m.match(/^(\S+) is not defined|Can't find variable: (\S+)/)){const n=r[1]||r[2];if(/^(true|false|if|for|function|let|const|console)$/i.test(n))return `${c(n)}. 대문자와 소문자를 확인해요. 자바스크립트는 <code>${n.toLowerCase()}</code>처럼 모두 소문자로 써요.`;return `아직 없는 이름을 썼어요: ${c(n)}<br>철자와 대문자, 소문자를 확인해요. 새 상자라면 앞에 <code>let</code>을 붙여 먼저 만들고, 글자라면 따옴표로 감싸요.`}
 if(/before initialization|uninitialized/.test(m))return '상자를 만들기 전에 먼저 썼어요. <code>let</code>이나 <code>const</code>로 만드는 줄을 위로 옮겨요.';
 if(/constant variable|const |readonly/.test(m)&&t==='TypeError')return '<code>const</code>로 만든 상자는 값을 바꿀 수 없어요. 바뀌는 값이면 <code>const</code> 대신 <code>let</code>으로 만들어요.';
 if(/without 'new'|requires 'new'/.test(m))return '<code>new</code>가 빠졌어요. '+(GAME?'<code>new Actor("cat", 300, 200)</code>처럼 앞에':'클래스로 객체를 만들 때는 이름 앞에')+' <code>new</code>를 써요.';
 if(/is not a constructor/.test(m))return '<code>new</code> 뒤의 이름을 확인해요. '+(GAME?'<code>Actor</code>, <code>Rect</code>처럼 첫 글자가 대문자예요.':'클래스의 이름과 철자, 대문자가 똑같아야 해요.');
 if(r=m.match(/^(.*?) is not a function/))return `${c(r[1])} 함수가 없어요. 점(.) 뒤의 철자를 확인해요.${GAME?' 배열에는 <code>draw()</code>를 쓸 수 없으니 <code>for</code>로 하나씩 꺼내요.':''}`;
 if(/undefined|null/.test(m)&&t==='TypeError')return '비어 있는 것(undefined)에 점(.)이나 대괄호를 붙였어요. 배열에 없는 번호를 꺼냈거나, 값을 아직 넣지 않았어요.';
 if(t==='NoImage')return `그런 이름의 그림이 없어요: ${c(m)}<br>쓸 수 있는 그림: ${Object.keys(IMGS).join(', ')}`;
 if(t==='NoSound')return `그런 이름의 소리가 없어요: ${c(m)}<br>쓸 수 있는 소리: ${SNDS.join(', ')}`;
 if(t==='NoColor')return `그런 색은 없어요: ${c(m)}<br><code>"red"</code>, <code>"skyblue"</code>처럼 영어 이름을 따옴표로 감싸서 써요.`;
 if(t==='NoKey')return `그런 키는 없어요: ${c(m)}<br><code>keyboard.left</code>는 소문자, <code>keys.LEFT</code>는 대문자로 써요.`;
 if(t==='NotNumber')return `숫자가 있어야 할 곳에 숫자가 아닌 것이 있어요. (${esc(m)})<br>괄호 안에 빠뜨린 것이 없는지, 순서가 맞는지 확인해요. <code>undefined</code>는 "없음", <code>NaN</code>은 "계산할 수 없음"이라는 뜻이에요.`;
 if(t==='NotFunction')return '함수 <b>이름만</b> 써야 해요. <code>tick()</code>이 아니라 <code>tick</code>이라고 써요.';
 if(t==='NotBox')return '<code>colliderect</code> 괄호 안에는 배우나 네모 <b>하나</b>를 넣어요. 배열이면 <code>for</code>로 하나씩 꺼내요. 마우스 위치라면 <code>collidepoint(x, y)</code>를 써요.';
 if(t==='NoTween')return '그런 움직임은 없어요. <code>"linear"</code>, <code>"accelerate"</code>, <code>"decelerate"</code>, <code>"accel_decel"</code>, <code>"bounce_end"</code>, <code>"out_elastic"</code> 가운데 하나를 써요.';
 if(t==='EmptyList')return '빈 배열에서는 고를 수 없어요.';if(t==='NotList')return '<code>remove(배열, 지울 것)</code>처럼 배열을 먼저 써요.';
 if(t==='RangeError'&&/call stack|recursion/.test(m))return '함수가 자기 자신을 끝없이 부르고 있어요.';
 return '이 줄을 천천히 다시 읽어 보세요.'}
// 내 컴퓨터에서 게임을 보여 주는 부분: tool.js의 끝에 붙어요 (index.html → tool.js → game.js 차례로 불러요)
window._play=()=>{const cv=document.querySelector('canvas'),g=cv.getContext('2d'),box=document.getElementById('msg'),G=window._game,{W,H}=G.size();
 const stop=e=>{on=false;box.innerHTML=`<b>${e.line?`game.js ${e.line}번째 줄을 봐요.`:'게임이 멈췄어요.'}</b> ${easy(e)}<br><small>${esc(e.type)}: ${esc(e.msg)}</small>`;box.hidden=false};
 let on=true,ev=[],last=0,mx=0,my=0,AC=null;const down=new Set(),au={},pic={};cv.width=W;cv.height=H;
 const snd=([n,w])=>{const a=au[n]||(au[n]=new Audio(`sounds/${n}.wav`));if(w==='stop'){a.pause();a.currentTime=0;return}const b=a.cloneNode();b.volume=.6;b.play().catch(()=>{})};
 const key=(e,d)=>{const k=keyOf(e.code);if(!k||e.ctrlKey||e.metaKey||/^F\d/.test(k))return;e.preventDefault();if(d?!down.has(k):down.has(k)){d?down.add(k):down.delete(k);ev.push([d?'kd':'ku',k])}};
 addEventListener('keydown',e=>key(e,1));addEventListener('keyup',e=>key(e,0));addEventListener('blur',()=>{down.forEach(k=>ev.push(['ku',k]));down.clear()});
 const pos=e=>{const b=cv.getBoundingClientRect();return[Math.floor((e.clientX-b.left)*W/b.width),Math.floor((e.clientY-b.top)*H/b.height)]},BN=['LEFT','MIDDLE','RIGHT'];
 cv.onpointermove=e=>ev.push(['mm',...pos(e)]);cv.onpointerdown=e=>{if(e.pointerType==='touch')ev.push(['mm',...pos(e)]);ev.push(['md',...pos(e),BN[e.button]||'LEFT'])};cv.onpointerup=e=>ev.push(['mu',...pos(e),BN[e.button]||'LEFT']);cv.oncontextmenu=e=>e.preventDefault();
 Promise.all(Object.keys(IMGS).map(n=>new Promise(r=>{const i=pic[n]=new Image();i.onload=i.onerror=r;i.src=`images/${n}.png`}))).then(()=>{last=performance.now();requestAnimationFrame(tick)});
 function tick(t){if(!on)return;requestAnimationFrame(tick);if(t-last<15.5)return;const dt=Math.min(.05,(t-last)/1000),e=ev;last=t;ev=[];const r=G.frame(dt,e);if(r.c)paint(g,r.c,pic);r.s&&r.s.forEach(snd);if(r.err)stop(r.err)}
 window._stop=stop};
_game.line=/game\.js[^:\s]*:(\d+)/;
// game.js를 읽다가 난 오류도 화면에 보여 줘요
let _bad=null;addEventListener('error',e=>{_bad=_bad||{type:e.error&&e.error.name||(/^Uncaught (\w+)/.exec(e.message)||[])[1]||'Error',msg:(e.error&&e.error.message||e.message).replace(/^Uncaught \w+: /,''),line:/game\.js/.test(e.filename)?e.lineno:0}});
addEventListener('load',()=>{if(_bad){window._game.size=()=>({W:600,H:400});const b=document.getElementById('msg');b.innerHTML=`<b>${_bad.line?`game.js ${_bad.line}번째 줄을 봐요.`:'game.js에 틀린 곳이 있어요.'}</b> ${/^Script error/.test(_bad.msg)?'F12 키를 누르고 Console을 보면 몇 번째 줄인지 나와요.':easy(_bad)}<br><small>${esc(_bad.type)}: ${esc(_bad.msg)}</small>`;b.hidden=false}else _play()});
})();
