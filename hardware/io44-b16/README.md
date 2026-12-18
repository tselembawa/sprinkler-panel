# ARion IO44, αναθεώρηση IO-B16 (KiCad 10)

Η πλακέτα που παραγγέλνεται τώρα ως πρωτότυπο. Πάνω σε αυτή ξεκινά το firmware του IO44.
Ελεγμένη: ERC 0, DRC 0, 0 μη συνδεδεμένα (KiCad 10.0.8), 247 εξαρτήματα με κωδικό LCSC.

| Αρχείο | Τι είναι |
| --- | --- |
| `ARion_IO44.kicad_pro/.kicad_sch/.kicad_pcb` | Το έργο KiCad 10 (σχηματικό + PCB) |
| `IO44_B16_schema.pdf` | Σχηματικό σε PDF |
| `BOM_JLCPCB_B16.csv`, `CPL_JLCPCB_B16.csv` | Αρχεία για JLCPCB |
| `ANDRINGSLOGG_IO-B15/16.txt`, `IO44_IO-B16_rapport.pdf` | Αλλαγές (στα σουηδικά) |
| `ERC.rpt`, `DRC.rpt` | Αναφορές ελέγχου |
| `gerber-utan-pasta/` | Παλιό Gerber **χωρίς** στρώματα πάστας – μην το χρησιμοποιήσεις για παραγγελία |
| `firmware-forslag/display_b14.h` | Πρόταση (από ChatGPT) για τον χειρισμό της οθόνης στο B16 |

Για την παραγγελία ισχύει το `IO44_B16_Gerber_med_pasta_2026-12-18.zip` (11 στρώματα με F/B Paste).

Σημειώσεις για το firmware: [docs/io44/io44-b16-firmware.md](../../docs/io44/io44-b16-firmware.md).
Πρόταση για την επόμενη έκδοση IO-C01: [docs/io44/io44-c01-protasi.md](../../docs/io44/io44-c01-protasi.md).
