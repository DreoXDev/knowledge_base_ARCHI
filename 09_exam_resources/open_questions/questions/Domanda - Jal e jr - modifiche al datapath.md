# Domanda — Estendere il datapath multiciclo con jal e jr

## Testo della domanda

> **Si descriva l'affermazione corretta su come si potrebbe modificare il datapath multi-ciclo, riportato in figura, e la logica della FSM di controllo visti a lezione nel caso di voler implementare l'istruzione “jal addr”.**
>
> **Si descriva l'affermazione corretta su come si potrebbe modificare il datapath multi-ciclo, riportato in figura, e la logica della FSM di controllo visti a lezione nel caso di voler implementare l'istruzione “jr rs”.**

## Risposta concisa

Per jal il datapath deve fare il salto come j e inoltre scrivere nel registro 31 (ra) l'indirizzo di ritorno, normalmente il valore di PC+4 già disponibile dopo il fetch. Servono quindi un valore selezionabile per il dato da scrivere nel register file, la scelta fissa di ra come destinazione e uno stato FSM aggiuntivo, oppure segnali combinati equivalenti.

Per jr il nuovo valore del PC deve poter provenire dalla prima uscita del register file (il registro rs). Occorrono un ingresso aggiuntivo al mux del PC e uno stato di controllo che abiliti la scrittura del PC senza scrivere registri o memoria.

## Fonti

- raw_assets/Mega/1 - Esami/Archi Foto Olcio/Olcio 22.jpeg
- raw_assets/Mega/1 - Esami/Archi Foto Olcio/Olcio 46.jpeg
- raw_assets/Mega/1 - Esami/Archi Foto Olcio/Olcio 47.jpeg
- 06_exam_training/open_questions/mips_control_unit_domande_aperte.md

## Appendice

**Stato:** verificata da fotografie; la figura di riferimento resta nella fonte.
