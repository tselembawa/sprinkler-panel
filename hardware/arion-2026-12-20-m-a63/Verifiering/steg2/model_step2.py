import csv, math, itertools
from pathlib import Path
D=Path(__file__).parent

def write(name,header,rows):
 with open(D/name,'w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f,delimiter=';');w.writerow(header);w.writerows(rows)
# Values below are engineering envelopes, not guaranteed maximum component currents.
# 5.15 V assumed maximum and -20 C winding with copper temp coefficient and -10% tolerance.
coil=lambda R:1000*5.15/(R*.9*(1+.00393*(-20-23)))
k4=math.ceil(4*coil(167)); k5=math.ceil(coil(125))
print('coils',k4,k5)
# 3V3 RX budget 50mA: MCU+peripherals 12, 2 RX 4.8, four shorted inputs 8.8,
# seven status LEDs 15, opto 7, pulls/other 2.4. TX budget replaces 1 RX with 70mA, round to 120.
rx=50; tx=120; leds=14; misc=2; display=205
cases=[('Kallstart minimal',0,0,0,0,0,0,0),('Vila (konservativ RX-budget)',0,0,0,0,rx,0,misc),('4 relä + O5 100 mA, RX',k4,leds,0,103,rx,0,misc),('4 relä + O5 100 mA, TX',k4,leds,0,103,tx,0,misc),('4 relä + O5 100 mA, K5, RX',k4,leds,k5,103,rx,0,misc),('4 relä + O5 100 mA, K5, TX',k4,leds,k5,103,tx,0,misc),('Alla samtidigt',k4,leds,k5,103,tx,display,misc),('4 relä + O5 40 mA, TX',k4,leds,0,43,tx,0,misc),('4 relä + O5 40 mA, K5, RX',k4,leds,k5,43,rx,0,misc),('4 relä + O5 40 mA, K5, TX',k4,leds,k5,43,tx,0,misc),('4 relä + display, RX, O5 av',k4,leds,0,0,rx,display,misc)]
rows=[]
for name,*parts in cases:
 if name.startswith('Kallstart'):continue
 total=sum(parts);rows.append([name,*parts,total,400-total,'Inom modellbudget' if total<=400 else 'Över modellbudget'])
write('lastfall.csv',['Fall','K1-K4_mA','ReläLED_mA','K5_mA','O5_inkl_LED_mA','3V3_inkl_LDO_mA','Display_mA','Övrigt_mA','Summa_mA','Marginal_mA','Status'],rows)
for r in rows:print(r[0],r[-3:])
# Bypass load-line, 0.4 V OR diode assumed; no cable loss in this sub-model.
b=[]
for v,vin,rtol in itertools.product([24,30,36,39.3,40],[16.5,20,22],[.95,1,1.05]):
 r=1100*rtol; vo=vin+.4; i=max(0,(v-vo)/r); b.append([v,vin,r,round(i*1000,3),round(i*vin*1000,3),round(i*vin*.75*1000,3),round(v*v/(4*r)*1000,3),round(v*v/3300,4)])
write('bypass.csv',['Källa_V','VIN_efter_diod_V','R_ohm','I_mA','Pin_mW','P5_mW_eta75','Maxeffekt_före_diod_mW','P_per_R_vid_kort_nom_W'],b)
# lumped cold start, converter modeled as constant power hysteretic load; not a SPICE model.
# C1+C2+C57 nominal 58 uF, sensitivity 30-58 uF; assumed UVLO off 15.0 or 16.0 V.
# pre-start leakage 0.1mA; no cable loss beyond bypass.
cs=[]
for vs,c,p,off in itertools.product([24,30,36,39.3],[30e-6,58e-6],[.085,.15,.25,.35,.45],[15.,16.]):
 v=0.; on=False; n=0; first=None; drops=0; minpost=100.; dt=.00002
 for k in range(25000):
  if not on and v>=16.5:
   on=True;n+=1
   if first is None:first=k*dt
  if on and v<off:on=False;drops+=1
  load=p/max(v,1) if on else .0001
  v=max(0.,v+dt*(max(0,(vs-.4-v)/1100)-load)/c)
  if on:minpost=min(minpost,v)
 cs.append([vs,c*1e6,p,off,round(first*1000,2) if first is not None else '',drops,round(v,3),'STABIL i modell' if on and drops==0 else 'OMSTART/INGEN START'])
write('kallstart.csv',['Källa_V','Ceff_uF','Påslagen_P_W_vid_VIN','UVLO_off_V_antagen','Första_start_ms','Omstarter_500ms','VIN_slut_V','Status'],cs)
# hold-up available at VIN after isolation of both sides; no further supply. Ceff and constant power assumption.
h=[]
for v,c,p in itertools.product([16.5,18,20,22,30,39.3],[30,58],[.25,.5,1,2.67]):
 e=.5*c*1e-6*max(0,v*v-16.5**2);h.append([v,c,p,round(e*1000,4),round(e/p*1000,4)])
write('halltid.csv',['VIN_start_V','Ceff_uF','P_W','Energi_till_16.5V_mJ','Tid_ms'],h)
