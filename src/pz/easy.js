// 오류를 쉬운 말로 풀어요
function easy(e){const m=e.msg||'';let r;
 if(e.type==='Timeout')return '끝나지 않는 반복이 있는 것 같아요. <code>while True</code> 대신, 1초에 60번 저절로 불리는 <code>update()</code>를 써요.';
 if(e.type==='IndentationError'||e.type==='TabError')return '줄 앞의 빈칸이 맞지 않아요. <code>def</code>나 <code>if</code> 다음 줄은 4칸 들여 써요.';
 if(e.type==='SyntaxError')return /expected ':'/.test(m)?'줄 끝에 쌍점(<code>:</code>)이 빠졌어요.':/never closed/.test(m)?'괄호를 열고 닫지 않았어요.':/unterminated string/.test(m)?'따옴표를 닫지 않았어요.':/==/.test(m)?'같은지 물어볼 때는 등호를 두 개(<code>==</code>) 써요.':'괄호, 따옴표, 쌍점(:)이 빠졌는지 살펴보세요. 바로 윗줄이 틀렸을 때도 있어요.';
 if(e.type==='UnboundLocalError')return `함수 안에서 함수 밖의 변수를 바꾸려고 했어요. 함수 첫 줄에 <code>global ${(r=m.match(/variable '(\w+)'/))?r[1]:'이름'}</code> 줄을 넣어요.`;
 if(e.type==='NameError')return `아직 없는 이름을 썼어요: <code>${(r=m.match(/name '(\w+)'/))?r[1]:'이름'}</code><br>철자와 대문자, 소문자를 확인해요. 글자라면 따옴표로 감싸요.`;
 if(/^No image/.test(m))return `그런 이름의 그림이 없어요. 쓸 수 있는 그림: ${Object.keys(IMGS).join(', ')}`;
 if(/^No sound/.test(m))return `그런 이름의 소리가 없어요. 쓸 수 있는 소리: ${SNDS.join(', ')}`;
 if(/invalid color/.test(m))return '색 이름을 확인해요. <code>"red"</code>처럼 쓰거나 <code>(255, 0, 0)</code>처럼 숫자 세 개로 써요.';
 if(/requires a rect/.test(m))return '네모는 <code>Rect((x, y), (너비, 높이))</code>로 만들어서 넣어요.';
 if(/^The key/.test(m))return '그런 키는 없어요. <code>keyboard.left</code>, <code>keyboard.space</code>처럼 소문자로 써요.';
 if(e.type==='AttributeError')return '점(.) 뒤의 이름을 확인해요. 철자가 틀렸거나 없는 기능이에요.';
 if(e.type==='TypeError')return '괄호 안에 넣은 것의 개수나 종류가 맞지 않아요. 글자와 숫자를 더할 때는 <code>str(숫자)</code>로 바꿔요.';
 if(e.type==='IndexError')return '리스트에 없는 번호를 썼어요. 번호는 0부터 시작해요.';
 if(e.type==='SystemExit')return '<code>exit()</code>로 게임을 끝냈어요.';
 return '이 줄을 천천히 다시 읽어 보세요.'}
