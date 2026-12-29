"""짧게 쓴 문제를 src/checks 모양으로: 줄 하나가 문제 하나. 종류 ~ 질문 ~ 코드 ~ 정답 ~ 까닭 [~ 보기|보기|보기]  (정답은 c면 0부터, \n은 줄 바꿈)"""
import sys,pathlib
for part in sys.stdin.buffer.read().decode('utf-8').replace('\r','').split('##### ')[1:]:
    n,b=part.split('\n',1); out=[]
    for l in b.strip().split('\n'):
        x=l.split(' ~ '); assert len(x) in (5,6,7,8),l; t,q,c,a,w=x[:5]; e=x[5:]; r=f"{t} {q}\n"+c.replace('\\n','\n').replace('\\\n','\\n')+'\n'
        if t=='c': o=e.pop(0).split('|'); r+='> opt: '+' ;; '.join(s.strip() for s in o)+'\n'; a=str(int(a)+1); assert int(a)<=len(o)
        for z in e: r+='> '+z+'\n'
        out.append(r+f'> ans: {a}\n> why: {w}')
    assert len(out)==30,(n,len(out)); pathlib.Path(n.strip()+'.txt').write_text('\n---\n'.join(out)+'\n',encoding='utf-8',newline='\n')
