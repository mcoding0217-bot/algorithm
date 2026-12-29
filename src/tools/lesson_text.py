"""les.py < 묶음글: "##### 이름" 마다 수업 한 편. !h 줄은 위쪽 그림(설명 :: 칸들), @LANG@ @QZ@ @MV@ @SOLVE@(이산수학의 풀이) @PLAY 안내@ 자리 채우기, 퀴즈는 "q 질문 :: 보조 :: 보기 | 보기 | 보기 :: 정답(0부터) :: 까닭" """
import sys,re,json,pathlib
T=sys.stdin.buffer.read().decode('utf-8').replace('\r','')
LANG='<div class="btns lang" role="group" aria-label="언어 고르기"><button class="btn b" type="button" data-l="cpp">C++</button><button class="btn b" type="button" data-l="py">파이썬</button></div>'
QZ='<section><h2>퀴즈로 확인해요</h2><p id="score" aria-live="polite"></p><div id="quiz"></div></section>'
MV='<section><h2>움직이는 그림과 소스코드</h2><p>프로그램을 고르고 "다음"을 눌러요. 지금 하는 일이 <b>코드의 노란 줄</b>에 보여요.</p><div id="t1"></div></section>'
SV='<section><h2>함께 풀어 보기</h2><p>문제를 고르고 먼저 스스로 생각해 봐요. 막히면 "다음 풀이 보기"를 눌러 <b>한 걸음씩</b> 풀어요.</p><div id="t1"></div></section>'
for part in re.split(r'^##### ',T,flags=re.M)[1:]:
    name,t=part.split('\n',1); name=name.strip()
    def hero(m):
        a,b=m[1].split(' :: '); return f'<div class="hr"><p>{a}</p><div class="bx">'+''.join(f'<div class="{"now" if c[0]=="*" else "no" if c[0]=="-" else "has"}"><b>{c.lstrip("*-")}</b></div>' for c in b.split())+'</div></div>'
    t=re.sub(r'^!h (.*)$',hero,t,flags=re.M)
    qs=[];
    for l in re.findall(r'^q (.*)$',t,re.M):
        q,c,o,r,w=l.split(' :: '); o=o.split(' | '); assert len(o)==3 and 0<=int(r)<3,l; qs.append([q,c.replace('\\n','\n'),o,int(r),w,None])
    assert len(qs)==5,(name,len(qs)); t=re.sub(r'^q .*\n?','',t,flags=re.M).rstrip()
    hint=re.search(r'^hint (.*)$',t,re.M)[1]; t=re.sub(r'^hint .*\n?','',t,flags=re.M).rstrip()
    t=t.replace('@LANG@',LANG).replace('@QZ@',QZ).replace('@MV@',MV).replace('@SOLVE@',SV); t=re.sub(r'@PLAY (.*?)@',r'<section><h2>직접 해 보기</h2><p>\1</p><div id="p1"></div></section>',t)
    assert '@' not in re.sub(r'<code>.*?</code>','',t),name; assert t.count('<section>')==t.count('</section>'),name
    pathlib.Path(name+'.html').write_text(t+'\n<!--js-->\nquiz('+json.dumps(qs,ensure_ascii=False).replace('</','<\\/')+','+json.dumps(hint,ensure_ascii=False)+');\n',encoding='utf-8',newline='\n'); print(name,[q[3] for q in qs])
import subprocess,os
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'shuffle_answers.py'),'l',*(p.split('\n')[0].strip()+'.html' for p in re.split(r'^##### ',T,flags=re.M)[1:])],check=True)
