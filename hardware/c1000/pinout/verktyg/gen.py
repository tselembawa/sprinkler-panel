import re,os,csv,collections
from pins import load
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); B=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
OUT=B+'pinout/'; os.makedirs(OUT,exist_ok=True)
boards={'M':B+'m-a62/KiCad/C1000.kicad_pcb','F':B+'f-a14/C1000_FRONT/C1000_FRONT.kicad_pcb','Z':B+'z-a04/C1000_Z/C1000_Z.kicad_pcb','IO44':B+'../io44-b17/ARion_IO44.kicad_pcb'}
clean=lambda s:re.sub(r'_\d+$','',s)
PASS=('R','C','L','FB','TP','D','LED','H','FID','JP')
def peers(nets,n,ref):
    if not n or n.startswith('unconnected'): return '',''
    if len(nets[n])>14: return f'(matningsnät, {len(nets[n])} anslutningar)',''
    ics=[];pas=[]
    for r,num,fn,v in nets[n]:
        if r==ref: continue
        if re.match(r'^(U|Q|J|K|Y|SW|BZ|LS|X)\d',r):
            e=f'{r}.{clean(fn) or num} ({v})'
            if e not in ics: ics.append(e)
        else: pas.append(f'{r} {v}')
    return '; '.join(ics),'; '.join(pas[:6])+(' …' if len(pas)>6 else '')
def direction(n,nets,ref):
    if not n or n.startswith('unconnected'): return 'NC'
    if n in('GND','+3V3','+3V3A','+5V','VCAP') or n.startswith(('+','V3_')): return 'Matning'
    ty=[]
    for r,num,fn,v in nets[n]:
        if r==ref or not re.match(r'^U\d',r): continue
    return ''
md=['# ARion C1000 – stiftlistor för firmware','','Genererat 2026-12-18 ur kortfilerna (M-A62, F-A14, Z-A04). Nätnamn = schemats namn. "Kopplas till" visar IC/kontaktstift på samma nät; "Passiva" visar motstånd/kondensatorer (t.ex. pull-up/pull-down).','']
for b,p in boards.items():
    D,N=load(p)
    mcus=sorted([r for r in D if D[r][0].startswith(('STM32','TCA9535','TLC5925'))],key=lambda r:(D[r][0],r))
    for r in mcus:
        v,P=D[r]
        fn=f'{b}_{r}_{v}.csv'
        rows=[]
        for num,f,n,ty in sorted(P,key=lambda x:(len(x[0]),x[0])):
            if not num: continue
            ics,pas=peers(N,n,r)
            rows.append([num,clean(f),'' if n.startswith('unconnected') else n,ics,pas])
        with open(OUT+fn,'w',newline='') as fh:
            w=csv.writer(fh); w.writerow(['Stift','Stiftnamn','Nät','Kopplas till','Passiva']); w.writerows(rows)
        md+=[f'## Kort {b}: {r} {v}','',f'CSV: `{fn}`','','|Stift|Namn|Nät|Kopplas till|Passiva|','|---|---|---|---|---|']
        for x in rows:
            if v.startswith('STM32') and (x[2] in('GND','+3V3','+3V3A') ): continue
            md.append('|'+'|'.join(c.replace('|','/') for c in x)+'|')
        md.append('')
    # kontakter mellan kort
    for r in sorted(D):
        v,P=D[r]
        if r.startswith('J') and len(P)>=10 and any('IDC' in v or 'Box' in v or 'FLAT' in v.upper() or 'band' in v.lower() or 'ribbon' in v.lower() or '2x' in v.lower() for _ in [0]):
            fn=f'{b}_{r}_kontakt.csv'
            with open(OUT+fn,'w',newline='') as fh:
                w=csv.writer(fh); w.writerow(['Stift','Nät','Kopplas till'])
                for num,f,n,ty in sorted(P,key=lambda x:(len(x[0]),x[0])):
                    if num: w.writerow([num,'' if n.startswith('unconnected') else n,peers(N,n,r)[0]])
            md+=[f'Kontakt {b}:{r} ({v}): `{fn}`','']
open(OUT+'STIFTLISTOR.md','w').write('\n'.join(md))
print(sorted(os.listdir(OUT)))

# ---- C-headers för processorerna
def hdr(board,ref,val,P,N,fname,guard):
    L=[f'/* {fname} – genererad 2026-12-18 ur C1000-{board} kortfil. Ändra inte för hand. */',
       f'/* {ref} {val}. Format: PIN_<nät> = port, pinne. Se pinout/{board}_{ref}_{val}.csv för vad som sitter på nätet. */',
       f'#ifndef {guard}',f'#define {guard}','']
    seen=set()
    for num,f,n,ty in sorted(P,key=lambda x:(len(x[0]),x[0])):
        m=re.match(r'^P([A-K])(\d+)',clean(f))
        if not m or not n or n.startswith('unconnected'): continue
        name=re.sub(r'[^A-Za-z0-9]','_',n).upper().strip('_')
        if name in seen: name+=f'_{m.group(1)}{m.group(2)}'
        seen.add(name)
        L.append(f'#define PIN_{name:<24} GPIO{m.group(1)}, {m.group(2):>2}   /* stift {num} {clean(f)} */')
    L+=['',f'#endif']
    return '\n'.join(L)+'\n'
for b,p in boards.items():
    D,N=load(p)
    for r in sorted(D):
        v,P=D[r]
        if v.startswith('STM32'):
            fn=f'c1000_{b.lower()}_{r.lower()}_pins.h'
            open(OUT+fn,'w').write(hdr(b,r,v,P,N,fn,f'C1000_{b}_{r}_PINS_H'))
print(sorted(x for x in os.listdir(OUT) if x.endswith('.h')))
