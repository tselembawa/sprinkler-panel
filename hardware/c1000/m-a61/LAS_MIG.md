# ARion C1000-M M-A61 • KiCad 10.0.8 • 16 december 2026

Öppna C1000/C1000.kicad_pro och använd M-A61-filerna för BOM och CPL. DRC.txt och ERC.txt gäller den levererade kopian med fyllda zoner. Projektets aktiverade kontroller gav 0 avvikelser, 0 oanslutna paddar och 0 skillnader mot schemat. Undantagna kontroller står i rapporterna.

## Skillnader från M-A60

C137 och C138 är de enda flyttade komponenterna i M-A61. CPL överensstämmer med PCB för båda. R147:s referens har flyttats. BOM och CPL har 910 gemensamma unika monteringsreferenser.

| Komponent | PCB X / Y i mm | Rotation | Förbindelse |
|---|---|---|---|
| C138 | 64,80 / 69,80 | 180° | 3,025 mm långt och 1,0 mm brett spår på F.Cu till L103 |
| C137 | 60,00 / 69,80 | 0° | 0,6 mm brett spår, två vior till +3V3-planet |

C137 och C138 har gemensam jordretur med två vior. Leveransrapportens uppgift om 1 mm ledare till båda behöver därför preciseras. [TI:s layoutanvisningar för U106, s. 34](https://www.ti.com/lit/ds/symlink/lmr36015.pdf#page=34)

## Rättat i den granskade kopian

C109, C137 och C138 är specificerade som 22 µF 25 V i schema, kort och BOM. Samma beställningsnummer C12891 som i originalet. C137 och C138 hade 10 V i KiCad och 16 V i BOM. C109 hade 16 V. Koppargeometrin har behållits och zonerna fyllts om. [Samsung CL31A226KAHNNNE hos JLCPCB](https://jlcpcb.com/partdetail/13537-CL31A226KAHNNNE/C12891)

## Extra kontroll vid C146

Ett lokalt KiCad-prov med en separat 0,20 mm-regel VSYS mot GND visar fyra avstånd under provgränsen. Två mätningar mot pad 1 på U106 ger 0,1859 mm och två mot jordviorna vid (76,0918 / 74,8932) och (76,7300 / 75,9550) ger 0,1760 mm. VSYS ligger i Power. Projektets generella anpassade regel anger 0,127 mm och dess särskilda HV-regel gäller en annan nätklass. Bestäm om 0,20 mm ska vara ett bindande konstruktionskrav för VSYS innan frisläppning. De separata provresultaten redovisas här utöver ordinarie DRC.

## Tidigare ändringar som ingår i M-A61

| Del | M-A59 | M-A60 |
|---|---|---|
| U106, FB3 | 40,86 mm, två vior | 5,97 mm på F.Cu, noll vior |
| U1167, V5O_ILIM | 25,85 mm, två vior | 1,96 mm på F.Cu, noll vior |
| U106, lokal avkoppling | C145 nära 10/11 | Dessutom C146, 100 nF 50 V, vid 1/2 |
| U105, R127 / R128 | 100 kΩ / 24,9 kΩ, 1 % | Samma nominella värden, 0,1 %, 25 ppm/°C |
| Monteringslista | 909 positioner | 910 positioner, 144 BOM-rader |

Längder är summerade mittlinjer på respektive nät. R131, R132 och C136 sitter nu intill återkopplingen. R1170 sitter vid stift 5. R126:s jordvia har flyttats 0,15 mm, referenserna C134/C135 och de flyttade småkomponenternas beteckningar ligger på F.Fab. C146 finns i schema, kort, BOM och CPL. C146 använder samma artikel som C145. Verifiera rippel med vald bestyckning. TI:s dimensioneringsexempel använder 220 nF. C137/C138 har flyttats i M-A61 enligt ovan.

## 5 V och matning av sex zonkort

R127 är Yageo RT0603BRD07100KL, C122538. R128 är RT0603BRD0724K9L, C136967. Den tidigare uppskattningen 4,87–5,18 V avsåg 1 %-motstånd. Den nya beräkningen ger 5,046 V nominellt. Vid PWM, VFB 0,987–1,017 V, motstånd med motriktade toleranser och konservativt ±6 mV för FB-ström blir intervallet 4,937–5,116 V. Med ytterligare 30 °C temperaturändring från 25 °C blir det 4,925–5,128 V. Beräkningen omfattar statiska bidrag. Mät även PFM vid låg last, start, rippel och laststeg.

Med tidigare uppskattade 50 mV på M och 202 mV i kedjan blir lägsta beräknade spänning 4,673 V före övriga förluster. För 4,75 V behövs lägre kabelresistans. Det bifogade kabelunderlaget är ett förslag för F-A14 och Z-A04. Inga ändringar på F eller Z ingår. Beställningsbeslut kräver kontroll av verklig kabel, kontakt och återstående spänningsfall.

## Kontroller inför prototyp

- Se ERC.txt och DRC.txt för KiCads resultat och avstängda kontroller. Projektreglerna styr kontrollerna. Ingen fullständig komponentkvalificering eller fysisk provning har utförts.
- Kontrollera i JLC:s monteringsvy att J1352 har rätt urtag och stift 1. CPL har 90° mot KiCads 0°. J1323 har ett Y-centrum som skiljer 1,40 mm från mittpunkten mellan yttersta numrerade stift. Båda kan bero på leverantörens komponentorigo. Behåll dessa värden tills JLC-modellerna har jämförts.
- U105 har 21 pläterade hål Ø0,20 mm i värmepadden. Begär bekräftelse från JLC på fyllning, kopparövertäckning och accepterad ring på innerlagren. Hålen är modellerade som komponentpaddar. Kontrollera uppvärmningen av U105, inklusive effekten av att NC-stiften lämnats öppna.
- Mät under full last, lamptest med 500 mA på J1173, övergång till batteri och 55 °C omgivning. Mål vid U105 4,90–5,15 V, varje zonkort minst 4,75 V och minst 3,20 V på 3,3 V-skenan. Kontrollera strömgräns, temperatur, larmprioritet och omstarter. Produktens EN 54-egenskaper måste provas separat.

## Källor

- [TI LMR36015 s. 23 och 34](https://www.ti.com/lit/ds/symlink/lmr36015.pdf#page=34)
- [TI TPS2553 s. 25](https://www.ti.com/lit/ds/symlink/tps2553.pdf#page=25)
- [TI LM76003 s. 4, 6 och 14](https://www.ti.com/lit/ds/symlink/lm76003.pdf#page=6)
- [JLC R127](https://jlcpcb.com/partdetail/YAGEO-RT0603BRD07100KL/C122538) och [R128](https://jlcpcb.com/partdetail/YAGEO-RT0603BRD0724K9L/C136967)
- [JLC viafyllning](https://jlcpcb.com/help/article/pcb-via-covering)
- C1000-M_M-A59_rapport.pdf, avsnitt 4–5 och C1000-M_M-A59_steg1_underlag.pdf, avsnitt 6.
