"""Compare California's and New York's definitions word by word. Usage: check_twins.py <ny page text> <ca page text>"""
import re,sys,difflib
a,b=(open(p).read() for p in sys.argv[1:3])
A=a[a.index('"CATASTROPHIC RISK" MEANS'):]; A=A[:re.search(r'"DEPLOY"',A).start()]; B=b[b.index('“Catastrophic risk” means'):]; B=B[:B.index('“Deploy”')]
def n(t):
    t=re.sub(r"\n S\. 8828\s+\d+","",t).lower(); t=re.sub(r"(?<=[a-z])-\s*\n\s*","",t); t=re.sub(r"\([a-z0-9]+\)|\b\d\.\s","",t); return re.findall(r"[a-z0-9]+",t)
x,y=n(A),n(B); print(len(x),"words NY,",len(y),"words CA")
for o,p,q,r,s in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
    if o!="equal": print(o,"NY:"," ".join(x[p:q]),"| CA:"," ".join(y[r:s]))
