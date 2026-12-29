"""보기를 돌려 정답 자리를 골고루 섞는다: shuf.py l 수업.html... | c 문제.txt..."""
import sys,re,json,pathlib,random
def mix(o,a,want): k=(want-a)%len(o); return o[-k:]+o[:-k] if k else o
for f in sys.argv[2:]:
    p=pathlib.Path(f); t=p.read_text(encoding='utf-8'); R=random.Random(p.stem)
    if sys.argv[1]=='l':
        h,j=t.split('<!--js-->\nquiz(',1); qs,i=json.JSONDecoder().raw_decode(j); w=[0,1,2,0,2] if R.random()<.5 else [2,0,1,2,0]; R.shuffle(w)
        for q,x in zip(qs,w): q[2]=mix(q[2],q[3],x); q[3]=x
        p.write_text(h+'<!--js-->\nquiz('+json.dumps(qs,ensure_ascii=False).replace('</','<\\/')+j[i:],encoding='utf-8',newline='\n')
    else:
        B=t.strip().split('\n---\n'); n=0
        for i,b in enumerate(B):
            m=re.search(r'^> opt: (.*)$',b,re.M)
            if not m: continue
            o=m[1].split(' ;; '); a=int(re.search(r'^> ans: (\d)',b,re.M)[1])-1; x=(n+(n//3))%len(o); n+=1
            b=b.replace(m[0],'> opt: '+' ;; '.join(mix(o,a,x))); B[i]=re.sub(r'^> ans: \d',f'> ans: {x+1}',b,flags=re.M)
        p.write_text('\n---\n'.join(B)+'\n',encoding='utf-8',newline='\n')
