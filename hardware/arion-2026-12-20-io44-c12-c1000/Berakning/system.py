"""Stationär provmodell. Kör med Python 3, alla indata nedan är antaganden."""
import csv
from pathlib import Path
from itertools import product

OUT=Path(__file__).parent
# Levererad spänning vid plint, varm koppar, resistans per ledare
TEMP=70
SUPPLY=37
R_KM=18.1
R_BOARD=0.180
BASE=0.085
# 5 V, 30 mA, 80 % verkningsgrad. Hög last är C11-exemplet minus 250 mW.
PROFILES={'vila':BASE,'en spole':BASE+0.15/0.8,'fyra spolar':BASE+0.6/0.8,
          'hög':1.40,'fyra marginal':0.110+4*5.25**2/(167*0.9*0.75),
          'lokal kraft, mål':0.050}

def save(file,header,rows):
    with (OUT/file).open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f,delimiter=';')
        writer.writerow(header.split(';'))
        writer.writerows(rows)

def solve(n,length,loads,source=SUPPLY):
    # First segment has wire only. Each following segment also crosses an isolator.
    wire=2*R_KM*length/1000/(n+1)*(1+0.00393*(TEMP-20))
    if not loads:
        return source,0
    voltage=[source]*len(loads)
    for iteration in range(1500):
        current=0
        drop=[]
        for i in reversed(range(len(loads))):
            current+=loads[i]/voltage[i]
            drop.append(current*(wire+(R_BOARD if i else 0)))
        node=source
        delta=0
        for i,d in enumerate(reversed(drop)):
            node-=d
            delta=max(delta,abs(voltage[i]-node))
            voltage[i]=node
        if node<20:
            return None,None
        if delta<1e-8:
            return node,current
    raise ArithmeticError('Ej konvergerat')

def case(n,length,cut,count,profile):
    # Concentrate loads at broken end of longest arm first.
    longest=max(cut,n-cut)
    values=[]
    for arm in [longest,n-longest]:
        active=min(count,arm)
        count-=active
        loads=[BASE]*(arm-active)+[PROFILES[profile]]*active
        values.append(solve(n,length,loads))
    if any(v is None for v,i in values):
        return ['','','under 20 V']
    v=min(v for v,i in values)
    amps=sum(i for v,i in values)
    status='över 1,2 A' if amps>1.2 else ('under 22 V' if v<22 else 'inom modellmål')
    return [round(v,4),round(amps,5),status]

def sweep():
    for n,length in [(100,2000),(50,1000),(25,500),(25,2000)]:
        for profile in PROFILES:
            counts=[n] if profile in ('vila','lokal kraft, mål') else sorted({1,2,4,8,11,n})
            for k,cut in product(counts,range(n+1)):
                yield [n,length,profile,k,cut,*case(n,length,cut,k,profile)]

def battery():
    # Entire example assumes 4 one-ended loops simultaneously; no battery selection.
    for profile in ('en spole','fyra spolar','fyra marginal','hög'):
        for active in (2,8,11,25):
            for other_w in (10,25,40):
                normal=case(25,500,0,25,'vila')
                alarm=case(25,500,0,active,profile)
                result=[profile,active,other_w,alarm[2]]
                if alarm[0]=='':
                    yield result+['']*7
                    continue
                # Assumed 90% boost, 5% reserve for losses between boost and terminal.
                watts=[4*SUPPLY*r[1]*1.05/0.90+other_w for r in (normal,alarm)]
                ah=(24*watts[0]+0.5*watts[1])/24
                # Charger budget uses 27.2 V float. Verify available current at all voltages.
                yield result+[round(x,3) for x in [*watts,watts[1]/21.5,watts[1]/27.2,
                             watts[1]/27.2+3.6,ah,ah/0.8]]

if __name__=='__main__':
    save('Slingor.csv','Kort;Meter;Profil;Aktiva;Brott efter kort;V min;A totalt;Resultat',sweep())
    save('Batteri.csv','Profil;Aktiva per ring;Övrig effekt W;Ringstatus;Vila W;Larm W;A vid 21,5 V;A vid 27,2 V;A inkl 3,6 A laddning;Ah vid 24 V;Ah med 80% tillgängligt',battery())
    for n,m in [(100,2000),(50,1000),(25,500),(25,2000)]:
        for mode in PROFILES:
            print(n,m,mode,case(n,m,0,n,mode),case(n,m,0,2,mode))
    assert abs(solve(25,500,[1.085]*25)[0]-23.009)<0.001
    assert solve(100,2000,[0.085]*98+[1.65]*2)==(None,None)

def capacity():
    for length in (500,1000,2000):
        for profile in PROFILES:
            for label in ('alla','två längst ut'):
                if label!='alla' and profile in ('vila','lokal kraft, mål'):
                    continue
                passing=[]
                for n in range(1,101):
                    k=n if label=='alla' else min(n,2)
                    v,amps,status=case(n,length,0,k,profile)
                    if status=='inom modellmål':passing.append([n,v,amps])
                yield [length,profile,label,*(passing[-1] if passing else [0,'',''])]

if __name__=='__main__':
    save('Kapacitet.csv','m;Profil;Aktiva;Högsta antal av 1–100 vid ensidig matning med marginalmål;V;A',capacity())
