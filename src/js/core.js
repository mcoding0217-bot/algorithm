// 명문코딩 게임 도구: 파이게임 제로처럼 짧은 명령어로 자바스크립트 게임을 만들게 해 줘요.
// 그리기 명령을 모아 두면(_c) 화면을 맡은 쪽이 캔버스에 그려요. 학생 코드는 이 파일을 고치지 않아요.
(()=>{
const I={{IMGS}},S={{SNDS}},COL=new Set('{{COLS}}'.split(' '));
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
