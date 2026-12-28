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
