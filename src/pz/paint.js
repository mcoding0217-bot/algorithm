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
