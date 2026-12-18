Till Claude – ARion IO44, revision IO-C01

Projektbeslut och utvecklingsuppdrag från Ro · 18 december 2026

Claude, vidareutveckla min befintliga IO44 från IO-B16 till IO-C01. Börja med en separat kopia av det granskade KiCad-projektet. Återanvänd konstruktionen, gör lokala ändringar och bevara originalet så att jag kan följa varje skillnad. Jag vill kunna driftsätta och konfigurera en modul på plats med bara två knappar och displayen. Samma modul ska också kunna konfigureras från C1000 och med ett handverktyg.

Det här dokumentet beskriver planerna. IO-C01, centralens nya funktioner, handverktyget och teststationen återstår att utveckla och verifiera.

1. Underlag och första arbetssteg

• Använd IO44_B16_KiCad_granskad.zip, projektmapp IO44_IO-B16, KiCad 10, ARion_IO44.kicad_pro, .kicad_sch och .kicad_pcb. Ta med projektbibliotek, egna regler och 3D-modeller.
• SHA-256 för den granskade arkivkopian är ef79907ccbd5ce901c14f71533d986409987d51930850ec05c8b4cad03d2be6a. Om arkivet har packats om, jämför källfilerna.
• Produktionsreferens för B16 är IO44_B16_Gerber_med_pasta_2026-12-18.zip. Den äldre IO44_B16_Gerber.zip saknar pastalagren. Generera nya filer för C01 från den färdiga konstruktionen.
• Spara arbetskopian som IO44_IO-C01. Fyll zoner och dokumentera utgångslägets ERC, DRC, odragna förbindelser, schema–kort-överensstämmelse och programversion. Jämför samma kontroller efter ändringarna.
• Börja med en ändringslista och en placeringsskiss. Redovisa vilka nät och komponenter som påverkas. Arbeta sedan vidare med de beslutade ändringarna. Lyft avvikelser som kräver nya beslut innan du ändrar kortformat, anslutningar eller kraftdel.
• Systemreferenser är C1000-M M-A61, C1000-F F-A14 och C1000-Z Z-A04. Kontrollera mot senaste tillgängliga filer. Äldre M-A58 ligger i ett gemensamt CAM-paket. Ändringar på C1000-korten ingår i ett separat arbete.

2. Bevara grunden

Behåll 128 × 100 mm, fyra kopparlager, monteringshål, plintplacering, stiftordning, befintlig slingmatning, RS-485 i båda riktningarna, isolator, fyra övervakade ingångar, fyra växlande reläer, byglar för potentialfritt/24 V, 5 V- och 24 V-funktioner, U1 STM32G031C8T6, tresiffrig display och lysdioder. Bevara befintliga ledare, returvägar, skydd och isolationsavstånd så långt ändringen medger. Kontrollera plintnamn, 0 V, GND, AUX_0V och SHLD mot C1000. Likartad märkning får aldrig medföra att skilda nät kopplas ihop.

Utgå från kraftsteget i B16 med U14 LM5163DDAR, L1 SWPA5040S330MT 33 µH, R161 20 kΩ och R164 100 kΩ. B16-loggen anger 0,5 A regulatorström och uppskattad topplast cirka 0,37 A. Mät marginalen med alla fyra reläer, display, logik och definierad J9-last. Prova även start, spänningsfall, återstart och temperatur. Redovisa beräkningar och bänkmätningar var för sig.

3. Adressväljare och två knappar

Ta bort de tre mekaniska BCD-väljarna SW1, SW3 och SW4 samt skiftregistren U9 och U10, båda 74HC165D. Kontrollera R21–R28, R35–R38, R29 och dedikerad avkoppling mot schemat. Ta bort det som enbart betjänar den utgående adresskretsen. Städa föråldrade ledare, vior, nätetiketter och tryck.

Viktig rättelse från kontroll av B16-kortets nät. Två GPIO kan frigöras. Den tredje signalen används av displayen.

|U1-stift|Nät i B16  |Plan för C01                                                                                                  |
|--------|-----------|--------------------------------------------------------------------------------------------------------------|
|27      |SERVICE_BTN|Behåll SW2 och befintlig funktion i den nya knappmenyn                                                        |
|42      |ADDR_CLK   |Behåll klockvägen via U12 stift 3 till TM_CLK, inklusive R39 4,7 kΩ. Uppdatera namnet konsekvent om det ändras|
|43      |ADDR_Q     |Kandidat för ny knapp efter kontroll av pinfunktion och startläge                                             |
|44      |ADDR_LD    |Alternativ knappanslutning eller reserv efter samma kontroll                                                  |

Behåll även U12 PCA9306, DISP_DIO och adressindikeringen D58/R155. Verifiera att display, decimalpunkt, adressindikering och U13:s matningsstyrning fungerar även när skiftregistren har tagits bort.

Placera två tydligt märkta momentanknappar till höger om displayen där adressväljarna satt. Återanvänd gärna SW2 B3F-1000 och samma modell för knapp två. Kontrollera åtkomst genom kapslingen, kontaktstuds, definierade ingångsnivåer och påverkan av samtidig knapptryckning.

4. Lokal meny utan programmeringsverktyg

Alla lokala inställningar ska vara åtkomliga med två knappar. Samma parametrar, behörigheter och validering ska gälla från knapparna, handverktyget och C1000. Överföring av en ny firmwarefil kräver en extern källa.

Följande är ett förslag på handhavande att prova på den verkliga displayen.

|Manöver                   |Funktion                                        |
|--------------------------|------------------------------------------------|
|SELECT / + kort eller håll|Välj meny, höj siffra eller räkna snabbt        |
|SET / OK kort             |Öppna meny eller gå till nästa siffra           |
|SET / OK långt            |Bekräfta och spara efter validering             |
|Båda i fem sekunder       |Begär programmeringsläge med behörighetskontroll|
|60 sekunder utan aktivitet|Avsluta utan att spara ofullständiga ändringar  |

Visa exempelvis Adr, Mod, In1–In4, Ou1–Ou4, LED, tSt, Fir, SEr, Loc, rSt och End. Prova vilka tecken som går att läsa på sju segment. Visa slinga A/b/C/d och startadress växelvis vid service. Serienummer och version visas i sekvenser. Ge möjlighet att avbryta och gå tillbaka.

Inställningar ska omfatta adress, punktläge, ingångstyp och övervakning som hårdvaran stöder, utgångsfunktion och tider, indikering, identifiering, test, lås och bekräftad återställning. Fysiska byglars lägen behöver visas eller dokumenteras korrekt. Håll isär identifiering, lamptest och behörigt prov av verkliga utgångar. Långtryck ensamt är ingen behörighetskontroll. Beskriv hur service lämnas säkert även vid avbrott och hur larm hanteras under service.

5. Identitet, slingor och adresser

Skilj mellan processorns permanenta 96-bitars UID, modulens läsbara unika serienummer med QR-etikett, intern kommunikationsadress per fysisk modul och de punktadresser som användaren ser. Koppla serienumret till UID i produktionsloggen. Hantera processorbyte och ersättningskort spårbart.

• Fabriksläge 000 betyder oadresserad. Spärra normal utgångsaktivering tills modulen har godkänts. Vid Modbus RTU är 0 broadcast och får inte användas som gemensam svarande adress.
• C1000 har planerade slingor A, B, C och D. Varje slinga får ett eget punktområde 001–999. A010 och B010 får finnas samtidigt. Centralen kopplar slingbeteckningen till fysisk port. Kontrollera rätt slinga även vid kommunikation från andra änden av ringen.
• Användaren väljer valfri ledig startadress där hela blocket får plats. Ingen avrundning till jämna block. Reservera hela intervallet på aktuell slinga. Kontrollera även överlapp när läge eller adress ändras.
• 100 fysiska IO44 per slinga och 400 per central är dimensioneringsmål. Vid åtta punkter blir det 800 per slinga och 3 200 totalt. Verifiera matning, kabeldata, spänningsfall, lastfall, trafik, svarstider och drift vid avbrott innan kapaciteten fastställs.

|Föreslaget läge|Funktion                                     |Startadress|Exempel på slinga A              |
|---------------|---------------------------------------------|-----------|---------------------------------|
|IO44-2         |Två ingångar med två tillhörande utgångar    |001–998    |A010–A011                        |
|IO44-4         |Fyra ingångar med fyra tillhörande utgångar  |001–996    |A010–A013                        |
|IO44-8         |Fyra ingångar och fyra självständiga utgångar|001–992    |IN1–4 A010–A013, OUT1–4 A014–A017|

Förslaget är åtta punkter som standard. Ro vill kunna välja startadress fritt. Bekräfta lägenas slutliga beteende, särskilt oanvända kanaler i tvåpunktsläge och kopplingen mellan in- och utgångar. En gemensam punktbeteckning får inte i sig aktivera ett relä. Numreringen är ett ARion-förslag inspirerat av QIO850.

6. Automatisk upptäckt och driftsättning

Utveckla ett dokumenterat driftsättningsprotokoll för IO44 och C1000. Flera nya kort kan visa 000 samtidigt. Centralen behöver kunna upptäcka dem per UID, särskilja dem och låta teknikern bekräfta fysisk placering innan aktivering.

1. Definiera hur sökningen startas, hur flera svar särskiljs och hur förlorade svar upptäcks. Utvärdera UID-baserade tidsluckor med ny fördelning vid omsökning. Visa att enheter som kolliderar inte förblir osynliga. Dokumentera kompatibilitet med befintlig trafik.
2. Visa UID/serienummer, slinga, adress och status i centralen. Identifiera i båda riktningarna. Val i C1000 får rätt modul att blinka. En lokal knappbegäran ska markera rätt enhet i C1000 utan att aktivera reläer.
3. Föreslå ledigt adressblock, tillåt manuellt val och bekräfta med återläsning. Hantera samtidiga ändringar och strömavbrott så att central och modul återgår till en entydig konfiguration. Offline ska lokal inställning kunna sparas och vänta på konfliktkontroll vid anslutning.
4. Rapportera dubbla adresser, överlapp, saknad modul, okänd modul och fel slinga. Vid byte ska teknikern uttryckligen koppla ny identitet till den gamla placeringen och konfigurationen. Logga gammalt och nytt serienummer.
5. Skydda inställningar med versionsfält, CRC och återställningsbar lagring. Behåll identitet och konfiguration över omstart och uppdatering. Hantera skadade data med tydlig felindikering och definierat säkert beteende. Logga ändringar i C1000.

7. Programmering, handverktyg och uppdateringar

Ersätt J2:s fasta stiftrad med en åtkomlig Tag-Connect TC2030 No-Legs på framsidan, märkt ARion PROG. Planera sex kontaktytor och tre styrhål enligt tillverkarens aktuella ritning. Verifiera mekanisk frigång, håltoleranser, ytskikt, mask och pastafri kontaktyta samt åtkomst med kapslingen monterad.

B16 har J2 i ordningen 1 = +3V3 referens, 2 = SWDIO, 3 = SWCLK, 4 = NRST, 5 = GND. Översätt efter signalnamn mot den valda STDC14-kabelns faktiska koppling. Kontrollera stift 1, orientering och eventuell ledig sjätte signal. Dokumentera matning och undvik bakmatning. Verifiera anslutning, programmering, läsning och återställning med ST-LINK.

Målet är ett gemensamt ARion Service Tool för IO44 och senare C1000-M/F/Z. Skilj på SWD för fabrik och återställning samt behörig fältservice för adress, diagnostik, felhistorik, spänningsvärden, funktionsprov och firmware. Specificera hur verktyget kommunicerar och försörjs. Kontrollera varje kort separat innan kompatibilitet utlovas.

Utred firmwareuppdatering från C1000 över befintlig kommunikation. Redovisa tillgängligt flash/RAM på STM32G031C8T6, plats för startprogram, applikation och parametrar, verifiering av firmware, versionskontroll och säker återhämtning vid avbruten överföring. Behåll en fysisk återställningsväg. Markera eventuella behov av extra minne eller annan hårdvara innan layouten låses.

8. ARion ATS-100 – programmering och automatisk produktionskontroll

Förbered C01 för en station med utbytbara fixturer. Börja med IO44. Planera senare fixturer för C1000-M/F/Z med gemensam programvara och mätutrustning. Målet är att operatören placerar kortet, stänger en hållare, trycker START och får ett spårbart resultat.

Använd plana testytor för fjäderstift på undersidan, mekanisk styrning och stöd mot böjning. Kontrollera befintliga monteringshål innan nya styrhål införs. Beakta baksideskomponenter, genomgående stift, lödfogar och isolationsavstånd. Redovisa mätpunkternas referens, nät, X/Y i mm, sida, origo, diameter, fri höjd och tillåten belastning. Rita fixturens kontaktbild med tydlig spegling.

B16 har redan TP1 VIN_24V, TP2 +5V, TP3 +3V3 och TP4 GND. Kartlägg vilka ytterligare nät som kräver egna testytor och vilka som bäst provas via riktiga plintar. Kontrollera att fixturen bevarar avsedd isolation.

|Prov              |Vad stationen ska verifiera                                                                                        |
|------------------|-------------------------------------------------------------------------------------------------------------------|
|Före start        |Kortslutning, korrekt anslutning och strömbegränsad uppstart                                                       |
|Matning           |Viloström, topplast, TP1–TP4, J8 till J5 och J9 med lämplig provlast                                               |
|Processor         |UID, serienummer, programmering, verifiering, omstart och beständig konfiguration                                  |
|J11–J14           |Samtliga ingångar med verklighetsnära normalläge, larm, kabelbrott och kortslutning enligt vald övervakning        |
|J21–J24           |K1–K4, COM–NC och COM–NO i båda lägena, kontaktresistans, återkoppling och provlast. Beakta JP1–JP4                |
|J1/J10            |Kommunikation från båda håll, vidarekoppling, isolering, fel och återgång. Kontrollera K5 och matningsvägen separat|
|Användargränssnitt|Alla segment och lysdioder med kamera eller sensor, båda knapparna med tryckdon eller dokumenterat manuellt prov   |
|Avslut            |Lämna fabrikstest, kontrollera leveransfirmware, adress 000, bevarad identitet och definierade utgångslägen        |

För varje prov behövs metod, instrument, gränsvärde, tolerans, uppmätt värde, felkod och resultat. Mät fysiska utgångar oberoende av modulens egen återkoppling. Spara per UID och serienummer även revision, firmwareversion, datum, fixturversion och eventuell omprovning. Ogenomförda prov ska visas separat. Håll isär produktionskontroll, konstruktionsverifiering och eventuell EN 54-bedömning.

9. Enkelsidig montering och mekanik

Behåll dubbelsidig montering som utgångsläge. Undersök efter borttagning av adressväljarna om alla elva undersideskomponenter kan flyttas utan större omdragning eller sämre elektriska egenskaper.

• Kraftdelens tio komponenter är C2, C59–C61 och R159–R164. U13 TPS22917LDBVR hör till displaymatningen.
• Tidigare geometrisk provplacering på B16 gav plats utan kollisioner mellan komponenternas monteringsytor men 53 DRC-överträdelser och 25 odragna förbindelser före omdragning. Den kopian är endast ett prov.
• Prioritera korta strömslingor, avkoppling, återkoppling och returvägar runt U14. Jämför faktisk prisoffert och layoutkonsekvenser innan eventuell flytt. Hålförsedda plintar ger fortfarande utstickande stift och lödfogar.
• Kontrollera 8 mm distanser som preliminärt kapslingsmått mot verkliga stift, komponenthöjder och frigång. Verifiera 3D-modellerna för U13 och U14, som tidigare visades med förenklade kapslingar.

10. Leverans och beslutspunkter

Leverera ett samlat versionsmärkt paket med följande innehåll. Ange tydligt vad som är genomfört, beräknat, simulerat, bänktestat eller kvarstår.

1. Komplett redigerbart KiCad 10-projekt med schema, kort, regler, lokala bibliotek, 3D-underlag och ändringslogg B16 → C01. Bifoga schema i PDF, måttsatt kort och tydliga fram- och baksidesbilder.
2. ERC, DRC efter zonfyllning, kontroll mellan schema och kort, alla varningar och motiverade undantag. Målet är noll fel och noll odragna förbindelser. Kontrollera ledarbredder, ström, avstånd, pläterade hål, ringbredd, fotavtryck, polaritet, mask, pasta, tryck och DFM. Dokumentera avvikelser utan att sänka regler för att få grönt resultat.
3. Separat JLCPCB-zip för färdig layout. Gerber X2 i mm med Protel-ändelser och lödmask subtraherad från tryck. Exakt F.Cu, In1.Cu, In2.Cu, B.Cu, F.Mask, B.Mask, F.Paste, B.Paste, F.Silkscreen, B.Silkscreen och Edge.Cuts samt separata Excellon PTH/NPTH i mm med absolut origo. Kontrollera fyllda innerplan, borrning, mått och pastaytor i CAM. Vid enkelsidig montering ska eventuell tom baksidespasta förklaras.
4. Uppdaterade BOM och CPL med LCSC-nummer, sida och rotation. Stäm av mot faktisk bestyckning inklusive hålmonterade komponenter. Ta bort utgångna komponenter och kontrollera att testytor saknar bestyckningsrader.
5. I/O-lista, knappmeny, adress- och protokollspecifikation, minnesbudget, testpunktsritning, ATS-provplan samt lista över beroenden till C1000 och serviceverktyget. Redovisa firmwarekällor och testresultat där sådant faktiskt har utvecklats.
6. Ge ett separat besked om prototypbeställning respektive serieproduktion. Lista kvarstående hinder och underlag som saknas. Var särskilt tydlig om firmware, elsäkerhet, kommunikationskapacitet, EMC och bänkprov.

Prioritering: Börja med B16-jämförelsen, delad displayklocka, knappar, programmeringsyta och teståtkomst. Fastställ därefter adresslägen, fältservice och minnesbehov innan layouten fryses. Föreslå minsta möjliga ändring om ett mål kräver större omkonstruktion.

Tekniska referenser

• ST – STM32G031C8, datablad, s. 1 och kapselns stifttabell
• ST – AN4894, beständig lagring i flash
• ST – STM32CubeProgrammer, automatisering och verifiering
• ST – UM2910, STLINK-V3MINIE, STDC14 s. 11
• Tag-Connect – TC2030 No-Legs för STLINK-V3
• Tag-Connect – måttritning för kontaktytor och styrhål
• TI – LM5163, layoutanvisningar
• Modbus – seriell adressering och broadcast, s. 8
• QIO850 – produktbeskrivning av lägen med 2, 4 och 8 adresser