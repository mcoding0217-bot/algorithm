"""g.py < 묶음: "##### 파일 | 제목 | 머리글들 [| INP | ASK | 검사]" 아래에 본문(@@ 앞은 함수), === py, === js"""
import sys,pathlib,re
for part in re.split(r'^##### ',sys.stdin.buffer.read().decode('utf-8').replace('\r',''),flags=re.M)[1:]:
    h,b=part.split('\n',1); n,name,inc,*opt=[x.strip() for x in h.split(' | ')]
    c,rest=b.split('=== py\n',1); fn=''
    if '@@\n' in c: fn,c=c.split('@@\n'); fn=fn.rstrip()+'\n\n'
    body='\n'.join(('    '+l if l else l) for l in c.rstrip('\n').split('\n')); o=''
    if opt: o=f'INP: {opt[0]}\nASK: {opt[1]}\n'+(('OK: '+opt[2]) if opt[2][0]=='^' else 'CHECK: '+opt[2])+'\n'
    pathlib.Path(n+'.txt').write_text('NAME: '+name+'\nVIEW: box\n'+o+'=== cpp\n#include <iostream>\n'+''.join('#include <'+i+'>\n' for i in inc.split())+'using namespace std;\n\n'+fn+'int main() {\n'+body+'\n    return 0;\n}\n=== py\n'+rest.rstrip()+'\n',encoding='utf-8',newline='\n')
