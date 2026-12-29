"""확인문제 점검: 파이썬 코드는 실행, C++ 조각은 문법 확인, push/pop은 따라 해 본다"""
import sys,re,io,contextlib,heapq,subprocess,os,pathlib
sys.stdout.reconfigure(encoding='utf-8')
G=r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin"; ENV={**os.environ,"PATH":G+";"+os.environ["PATH"]}
def run(c,inp=''):
    o=io.StringIO(); it=iter(inp.replace('\\n','\n').split('\n'))
    with contextlib.redirect_stdout(o): exec(c,{'input':lambda:next(it)})
    return ' '.join(o.getvalue().split())
def cpp(c,inp=''):
    pre='#include <iostream>\n#include <string>\n#include <vector>\n#include <queue>\n#include <deque>\n#include <stack>\n#include <map>\n#include <set>\n#include <algorithm>\n#include <functional>\nusing namespace std;\n'
    ctx='struct Node{int v;Node*next;};Node*p;'
    f=os.path.join(os.environ['TEMP'],'q.cpp');e=f[:-4]+'.exe'; err=''
    for body in (pre+c if 'int main' in c else pre+'int main(){\n'+c+'\n}',pre+c+'\nint main(){}',pre+ctx+'int a[100],n,k,x,y,i,lo,hi,mid;int main(){\n'+c+'\n}',pre+'int a[1000],b[1000],s[1000],d[1000],n,m,k,x;'+c+'\nint main(){}'):
        open(f,'w',encoding='utf-8').write(body); r=subprocess.run([G+r'\g++',f,'-o',e],capture_output=True,text=True,env=ENV,errors='replace')
        if not r.returncode:
            if 'int main(){}' in body: return 'ok'
            if 'Node*p' in body: return 'ok'
            return ' '.join(subprocess.run([e],input=inp.replace('\\n','\n'),capture_output=True,text=True,timeout=10).stdout.split())
        err=err or r.stderr[:200]
    return 'ERR '+err
for n in sys.argv[1:]:
    B=pathlib.Path(n+'.txt').read_text(encoding='utf-8').strip().split('\n---\n'); K={}; skip=[]
    if len(B)!=30: print(n,'문제 수',len(B))
    for i,b in enumerate(B,1):
        ls=b.split('\n'); t,_,q=ls[0].partition(' '); m=dict(l[2:].split(': ',1) for l in ls[1:] if l.startswith('> ')); c='\n'.join(l for l in ls[1:] if not l.startswith('> ')); a=m['ans'].split(' ;; '); K[t]=K.get(t,0)+1
        if not c.strip() : print(n,i,'코드 없음')
        if t=='c': assert 1<=int(a[0])<=len(m['opt'].split(' ;; ')),(n,i); K['a'+a[0]]=K.get('a'+a[0],0)+1; continue
        iscpp=bool(re.search(r';\s*$|\{$',c,re.M)); full=c
        if t=='f': assert c.count('____')==1,(n,i); full=c.replace('____',a[0])
        if t=='e': L=c.split('\n'); k=int(a[0])-1; L[k]=re.match(' *',L[k])[0]+a[1].strip(); full='\n'.join(L)
        if t=='o' and re.search(r'^(push|pop)',c,re.M):
            h=[];o=[];s=-1 if '큰 수부터' in q else 1; st='스택' in q; dq='큐예요' in q and '우선' not in q
            for l in c.split('\n'):
                if l[:4]=='push': (heapq.heappush(h,s*int(l[5:])))
                else: o.append(str(s*heapq.heappop(h)))
            r=str(s*h[0]) if '맨 위' in q else ' '.join(o)
            if r!=a[0]: print(n,i,r,a)
            continue
        if iscpp: r=cpp(full,m.get('in',''))
        else:
            try: r=run(full,m.get('in',''))
            except Exception as e: r='ERR '+repr(e)
            if r.startswith('ERR') and t!='o':
                try: compile(full,'x','exec'); r='ok'
                except SyntaxError as e:
                    try: compile('while 1:\n'+re.sub('^',' ',full,flags=re.M),'x','exec'); r='ok'
                    except SyntaxError: pass
        w=m.get('out') if t!='o' else a[0]
        if r.startswith('ERR') and t=='o': skip.append(i)
        elif r.startswith('ERR') or (w is not None and r!='ok' and r!=' '.join(w.replace('\\n',' ').split())) or (r=='ok' and w): print(n,i,repr(r)[:200],'정답',w)
    print(n,K,'손으로 확인할 o:',skip)
