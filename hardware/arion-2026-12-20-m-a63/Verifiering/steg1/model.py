import numpy as np, csv, itertools, math
from pathlib import Path
out=Path(__file__).parent
# uniform node spacing at midpoints, 2 power conductors, MOS pair between nodes, ideal equal central supplies
# cable resistance assumed 18.1 ohm/km/conductor at 20 C, scale by area and copper temp
# cut between nodes: separately fed radial branches; for no cut dual feed.
def solve(n,km,area,temp,vs,p,dual=False):
 if n==0:return np.array([]),0.
 # km for n nodes spacing (half at first and last boundaries)
 r=2*18.1*(1+.00393*(temp-20))*km/area/n
 x=np.arange(n)* (r+.148)+r/2
 R=x[-1]+r/2
 Z=np.minimum.outer(x,x)
 if dual: Z-=np.outer(x,x)/R
 v=np.full(n,vs)
 for i in range(500):
  nv=vs-Z@(p/v)
  if min(nv)<=0:return None,None
  if np.max(abs(nv-v))<1e-8:
   return nv,float(np.sum(p/nv))
  v=nv
 return None,None
rows=[]
for n,km,a,t,vs,p in itertools.product([10,25,50,100],[.5,2],[1,1.5,2.5],[20,85],[36,39.3],[.25,.5,.75,1,1.5,2]):
 for mode in ['one','both']:
  v,i=solve(n,km,a,t,vs,p,mode=='both'); rows.append([n,km,a,t,vs,p,mode,round(min(v),4) if v is not None else '',round(i,5) if i is not None else '', 'PASS_MODEL' if v is not None and min(v)>=22 and i<=1.2 else 'FAIL_MODEL'])
with open(out/'power.csv','w') as f:
 w=csv.writer(f);w.writerow(['N','km','mm2','temp_C','source_V','W_per_node_at_bus','feed','min_V','total_A','22V_and_1.2A']);w.writerows(rows)
for a in [1,1.5,2.5]:
 print('area',a)
 for p in [.25,.5,.75,1,1.5]:
  print(p,[(round(min(v),2),round(i,3)) if v is not None else None for v,i in [solve(25,2,a,85,39.3,p,d) for d in [False,True]]])
for vs in [36,39.3]:
 for a in [1,1.5,2.5]:
  lo,hi=0,3
  for _ in range(35):
   p=(lo+hi)/2; v,i=solve(25,2,a,85,vs,p)
   if v is not None and min(v)>=22 and i<=1.2:lo=p
   else:hi=p
  print('limit',vs,a,lo)
# all cut positions for base case, same module positions (half-spacing to first)
with open(out/'breaks.csv','w') as f:
 w=csv.writer(f);w.writerow(['N','P_W','cut_after_module','min_V','total_A','model_pass'])
 for p in [.5,.75,1,1.5]:
  for cut in range(26):
   a,ia=solve(cut,2*cut/25,1,85,39.3,p);b,ib=solve(25-cut,2*(25-cut)/25,1,85,39.3,p)
   if a is None or b is None:w.writerow([25,p,cut,'','','NO']);continue
   v=min(np.r_[a,b]);w.writerow([25,p,cut,v,ia+ib,v>=22 and ia+ib<=1.2])
# isolated matched transmission line step reflection only; not full multidrop eye
with open(out/'rc.csv','w') as f:
 w=csv.writer(f);w.writerow(['C_nF','tau_us','reflection_at_5us','reflection_at_20us','energy_40V_mJ','energy_80V_mJ'])
 for c in [47,100,110,220,235,330,470,1000]:
  tau=120*c/1000; w.writerow([c,tau,1-math.exp(-5/(2*tau)),1-math.exp(-20/(2*tau)),.5*c*1e-6*40**2,.5*c*1e-6*80**2])
