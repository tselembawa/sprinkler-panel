# Matning via bandkabel • Förslag för sex Z-kort

Behåll den enda 26-poliga bandkabeln över gångjärnet. Behåll 14-polig kedja från F J4 till Z1 J1 och vidare från J2 till nästa J1. Använd en anpassad förgrening vid F J4 med en extra bandkabelgren inne i dörren till sista kortets lediga J2. Endast försörjning från samma 5 V-källa. Använd en förgrening avsedd för ledararea, ström och kontaktserie. Kontrollera stiftnumreringen från kontakternas parningssida och kontinuitetsmät kabeln före inkoppling.

| F-A14 J4 | Z-A04 sista J2 | Extra gren |
|---|---|---|
| 1, 14 | 1, 14 | +5 V, två parallella ledare, 1 till 1 och 14 till 14 |
| 2, 4, 6, 10 | 2, 4, 6, 10 | GND, fyra parallella ledare, samma stiftnummer |
| 3, 5, 7, 8, 9, 11, 12, 13 | öppna | Inga förbindelser i extragrenen |

En vanlig fullkopplad kabel på extragrenen skulle koppla ihop signalutgångar. Den ordinarie kedjan ska vara fullkopplad. Matningen kommer nu från båda håll. Kontrollera felindikering vid avbrott, urkoppling och kortslutning. Prova servicefall med mellanliggande kort borttaget och bryt matningen före urkoppling.

## Beräkning för dimensionering

Antaget högst 0,153 Ω/m per ledare vid arbetstemperatur, kontaktmotstånd 10 mΩ per ände och ledare, M–F 0,30 m, sex sträckor à 0,15 m samt extra gren 0,90 m. Verifiera med vald kabel. M–F har tre plusledare och åtta jordledare. F–Z och extragrenen har två respektive fyra. Last till F inklusive zonkort 1,40 A, varav 181,5 mA per Z. Beräkningen omfattar 5 V-lastens retur. Andra jordströmmar, kretskortens resistans och gemensam förgreningskontakt måste räknas in vid verifiering.

M–F ger 42,3 mV. Slingresistansen för en sträcka i kedjan blir 32,21 mΩ och extragrenens 118,28 mΩ. Med lika last på alla sex kort blir strömmen genom extragrenen 0,394 A. Beräknade sammanlagda kabelspänningsfall från M till respektive kort är följande.

| Z1 | Z2 | Z3 | Z4 | Z5 | Z6 |
|---|---|---|---|---|---|
| 64,7 mV | 81,2 mV | 91,9 mV | 96,7 mV | 95,7 mV | 88,9 mV |

Med beräknade 4,925 V vid U105 och 50 mV på M återstår ca 4,778 V vid Z4 före övriga förluster. Det lämnar 28 mV till gränsen. Vid 4,90 V återstår bara 3 mV. Mät samtliga kort mot lokal jord. Kräv U105 minus det verkliga totala spänningsfallet ≥ 4,75 V även under transienter. Vid otillräcklig marginal behöver matningsfördelningen dimensioneras om. Fysisk kabel och provning ingår inte i projektfilen.
