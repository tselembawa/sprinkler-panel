# ARion C1000 – hårdvara (senaste revisioner 2026-12-18)

| Kort | Revision | KiCad-projekt | Tillverkning |
|---|---|---|---|
| Huvudkort C1000-M | **M-A61** | `m-a61/KiCad/C1000.kicad_pro` | `m-a61/CAM/C1000-M_M-A61_Gerber_2026-12-16.zip`, BOM/CPL i `m-a61/KiCad/` |
| Frontkort C1000-F | **F-A14** | `f-a14/C1000_FRONT/C1000_FRONT.kicad_pro` | `f-a14/CAM/C1000-F-A14_Gerber_Borr.zip` |
| Zonkort C1000-Z | **Z-A04** | `z-a04/C1000_Z/C1000_Z.kicad_pro` | `z-a04/CAM/C1000-Z-A04_Gerber_Borr.zip` |

Öppna i KiCad 10. ERC/DRC 0 för alla tre (rapporter i respektive mapp).

## För firmware (Angelo) – C1000-M
- Provplan och programkrav: `m-a61/C1000-M_M-A61_forproduktionsgranskning_och_provplan_revD.pdf`, avsnitt 1 och 5.
- STM32H563ZIT6 (utan SMPS). SWD J235. HSE 25 MHz, LSE 32,768 kHz. Ethernet RMII, LAN8742A, extern 50 MHz.
- Slingprocessorer STM32G031 ×4, SWD J306/406/506/606 (1 3V3, 2 SWDIO, 3 SWCLK, 4 NRST, 5 GND).
- I2C1: TLA2528 0x10, TCA9535 0x21. Vakthund TPS3431 1,6 s (J239 bygel = av).
- Slingornas boost startar vid kallstart (BOOST_OFF låg via 100k). Programmet ska tidigt sätta BOOST_OFF och SHDN; SHDN släpps först efter godkänd PGOOD.
- OVP-återgång: vid FLT → fellarm, SHDN låg, BOOST_OFF hög ca 2 s, BOOST_OFF låg, SHDN hög. Fellarm kvarstår till kvittering.

Ingen fysisk provning är gjord än.

## Stiftlistor – `pinout/`
Genererade direkt ur kortfilerna, så de stämmer med det som tillverkas.
- `STIFTLISTOR.md` – alla processorer, portexpanderare (TCA9535), LED-drivare (TLC5925) och kontakter mellan korten i tabellform.
- `M_U201_STM32H563ZIT6.csv` – huvudprocessorn, alla 144 stift: stiftnamn, nät, vad nätet går till (IC/kontaktstift) och passiva delar (pull-up/pull-down).
- `M_U301/401/501/601_STM32G031C8T6.csv` – slingprocessorerna 1–4.
- `*_TCA9535PWR.csv`, `*_TLC5925IPWR.csv` – vilken port/utgång som styr vilket relä, vilken knapp och vilken lysdiod (M, F och Z).
- `M_J1352_kontakt.csv`, `F_J1/J4_kontakt.csv` – bandkablarna mellan korten.
- `c1000_m_u201_pins.h`, `c1000_m_u301…u601_pins.h` – färdiga C-definitioner `PIN_<nät> GPIOx, n` för varje använd GPIO.
- `verktyg/gen.py` – generatorn (Python 3). Kör igen om kortet ändras.
