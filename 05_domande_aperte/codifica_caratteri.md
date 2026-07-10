# Domande aperte - Codifica caratteri

Fonte primaria: `4 - NumeriDecimaliECaratteri.pdf`, slide 31-45. Affidabilita: primaria.

## QA-CU-001 - Differenza tra ASCII e Unicode

### Versione breve

ASCII e' uno standard storico per rappresentare caratteri con 7 bit, mentre Unicode e' uno standard piu ampio e indipendente da lingua, sistema operativo e programma.

### Versione da scritto/orale

ASCII standard rappresenta 128 simboli usando 7 bit, includendo lettere inglesi, cifre, punteggiatura e caratteri di controllo. ASCII esteso usa 8 bit, ma le estensioni possono dipendere da area geografica e software. Unicode nasce per rappresentare caratteri delle principali lingue del mondo, tramite code point, ed e' pensato per documenti multilingue.

### Collegamenti

[[../02_teoria/codifica_caratteri]], [[../03_method_cards/MC_ascii_unicode]]

## QA-CU-002 - Che cos'e' UTF-8?

### Versione breve

UTF-8 e' una codifica Unicode a lunghezza variabile, da 1 a 4 byte.

### Versione da scritto/orale

UTF-8 associa sequenze di byte a caratteri Unicode. I primi 128 caratteri coincidono con ASCII e sono codificati con un byte; gli altri caratteri richiedono due, tre o quattro byte. Questo rende UTF-8 compatto e compatibile con molto software pensato per ASCII.

### Collegamenti

[[../02_teoria/codifica_caratteri#utf-8]]

