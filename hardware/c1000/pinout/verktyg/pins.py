import re,sys,csv,collections
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import fps
def padinfo(B):
    out=[]
    for m in re.finditer(r'\(pad "([^"]*)" ',B):
        i=m.start();d=0
        for j in range(i,len(B)):
            if B[j]=='(':d+=1
            elif B[j]==')':
                d-=1
                if d==0:break
        s=B[i:j]
        n=re.search(r'\(net (?:\d+ )?"([^"]*)"\)',s); f=re.search(r'\(pinfunction "([^"]*)"\)',s); ty=re.search(r'\(pintype "([^"]*)"\)',s)
        out.append((m.group(1),f.group(1) if f else '',n.group(1).split('/')[-1] if n else '',ty.group(1) if ty else ''))
    return out
def load(p):
    t=open(p).read(); D={}; nets=collections.defaultdict(list)
    for r,a,l,B in fps(t):
        v=(re.search(r'\(property "Value" "([^"]*)"',B) or [0,''])[1]
        P=padinfo(B); D[r]=(v,P)
        for num,fn,n,ty in P:
            if n: nets[n].append((r,num,fn,v))
    return D,nets
