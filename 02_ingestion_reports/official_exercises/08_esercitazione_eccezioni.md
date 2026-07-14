# Ingestion Esercitazione - Eccezioni

Fonte: [[01_sources/official_exercises/Esercitazione-Eccezioni.pdf]]. Affidabilita: alta.

## Argomenti

- eccezioni sincrone e asincrone;
- passaggio al gestore in `0x80000180`;
- registri del coprocessore 0: Cause, EPC, Status e accesso con `mfc0`/`mtc0`;
- decodifica del registro Cause;
- gestione hardware di eccezioni nel datapath multiciclo;
- stati FSM per istruzione non valida e overflow;
- exception handler in QTSPIM;
- salvataggio registri, uso di `$k0`, `$k1`, `$at`, aggiornamento di EPC ed `eret`;
- esempio di overflow aritmetico.

## File generati o aggiornati

- [[04_exercises/datapath/18_esercitazione_eccezioni]]
- [[03_notes/datapath/26_eccezioni_interruzioni_intro]]
- [[03_notes/datapath/29_eccezioni_mips]]
- [[03_notes/datapath/30_coprocessore0_registri]]
- [[03_notes/datapath/32_tabella_eccezioni_mips]]
- [[03_notes/datapath/33_esempio_overflow_eccezione]]
- [[05_method_cards/datapath/exceptions_interrupts]]
- [[05_method_cards/datapath/mips_exception_handling]]
- [[05_method_cards/datapath/coprocessor0_registers]]
- [[05_method_cards/datapath/exception_register_values]]
- [[06_exam_training/closed_questions/datapath_filtri]]
- [[06_exam_training/open_questions/datapath_open_questions]]

## Stato ingestion

La lezione sulle eccezioni era gia' presente; questa fonte chiude la parte esercitativa ufficiale e aggiunge una pagina di pratica mirata.

## Punti da verificare

Alcune slide del gestore assembly sono estratte con caratteri sporchi; per copiare codice esatto usare il PDF o il file sorgente se disponibile.
