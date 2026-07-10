# RISC, CISC e MIPS

Fonte: `Lezione1-ISA1-2025.pdf`, slide 10-11. Affidabilita: alta.

## RISC

- Reduced Instruction Set Computing.
- Poche istruzioni semplici.
- Struttura circuitale piu semplice.
- Singola istruzione piu veloce.
- Servono piu istruzioni per compiti complessi.
- Esempi: MIPS, ARM, PowerPC.

## CISC

- Complex Instruction Set Computing.
- Istruzioni piu complesse.
- Struttura circuitale piu complicata.
- Singola istruzione potenzialmente piu lenta.
- Servono meno istruzioni per compiti complessi.
- Esempio: Intel x86.

## Perche MIPS

Nel corso si usa MIPS come architettura di riferimento perche e' RISC, semplice, uniforme e utile didatticamente. I simulatori citati sono SPIM e MARS.

## Caratteristiche MIPS

- 32 registri da 32 bit.
- Istruzioni sempre da 32 bit.
- Operazioni principali:
  - manipolazioni di dati solo sui registri;
  - trasferimento dati tra memoria e registri;
  - alterazione del flusso di controllo tramite salti.
- Tre formati principali:
  - R-type;
  - I-type;
  - J-type.

Attenzione: i tre formati non coincidono perfettamente con le tre categorie di operazioni.

