import re,math
FB=re.compile(r'\n\t\(footprint "([^"]+)"\n.*?\n\t\)(?=\n)',re.S)
def load(p): return open(p).read()
def block(t,ref):
    for m in FB.finditer(t):
        if f'(property "Reference" "{ref}"' in m.group(0): return m
def pads(B):
    h=re.search(r'\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)',B); x0,y0=float(h.group(1)),float(h.group(2)); a=math.radians(float(h.group(3) or 0))
    out=[]
    for p in re.finditer(r'\(pad "([^"]*)" (\w+) (\w+)\s*\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)\s*\(size ([\d.]+) ([\d.]+)\)',B):
        i=p.start();d=0
        for j in range(i,len(B)):
            if B[j]=='(':d+=1
            elif B[j]==')':
                d-=1
                if d==0:break
        n=re.search(r'\(net (?:\d+ )?"([^"]*)"\)',B[i:j])
        px,py=float(p.group(4)),float(p.group(5))
        X=x0+px*math.cos(a)+py*math.sin(a);Y=y0-px*math.sin(a)+py*math.cos(a)
        pa=float(p.group(6) or 0)
        w,hh=float(p.group(7)),float(p.group(8))
        if abs(round(pa/90))%2==1: w,hh=hh,w
        out.append((p.group(1),round(X,3),round(Y,3),w,hh,n.group(1) if n else ''))
    return out
def segs(t):
    out=[]
    for m in re.finditer(r'\n\t\(segment\n(.*?)\n\t\)',t,re.S):
        b=m.group(1)
        s=tuple(map(float,re.search(r'\(start ([-\d.]+) ([-\d.]+)\)',b).groups()));e=tuple(map(float,re.search(r'\(end ([-\d.]+) ([-\d.]+)\)',b).groups()))
        w=float(re.search(r'\(width ([\d.]+)\)',b).group(1));L=re.search(r'\(layer "([^"]+)"\)',b).group(1);n=re.search(r'\(net (?:\d+ )?"([^"]*)"\)',b)
        out.append((m.span(),s,e,w,L,n.group(1) if n else ''))
    return out
def vias(t):
    out=[]
    for m in re.finditer(r'\n\t\(via\n(.*?)\n\t\)',t,re.S):
        b=m.group(1);x,y=map(float,re.search(r'\(at ([-\d.]+) ([-\d.]+)\)',b).groups());sz=float(re.search(r'\(size ([\d.]+)',b).group(1));n=re.search(r'\(net (?:\d+ )?"([^"]*)"\)',b)
        out.append((m.span(),(x,y),sz,n.group(1) if n else ''))
    return out
def fps(t):
    for m in FB.finditer(t):
        B=m.group(0);r=re.search(r'"Reference" "([^"]+)"',B).group(1)
        h=re.search(r'\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)',B)
        yield r,(float(h.group(1)),float(h.group(2)),float(h.group(3) or 0)),re.search(r'\n\t\t\(layer "([^"]+)"',B).group(1),B
