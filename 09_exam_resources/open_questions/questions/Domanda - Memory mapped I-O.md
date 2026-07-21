# Domanda — Memory-mapped I/O

## Testo della domanda

> **Con riferimento al memory-mapped I/O, quale è il vantaggio che si può ottenere rispetto alla soluzione alternative?**

## Risposta concisa

Nel memory-mapped I/O i registri delle periferiche occupano indirizzi nello stesso spazio della memoria. Il vantaggio principale è usare le normali istruzioni di load/store, gli stessi modi di indirizzamento e la stessa logica di protezione, senza una ISA distinta di istruzioni I/O. Il decoder degli indirizzi seleziona memoria o dispositivo; l'aspetto da curare è che quegli indirizzi possono avere effetti laterali e non vanno trattati come RAM ordinaria.

## Fonti

- raw_assets/Mega/2 - Raccolta domande/ARCHI-RA-1819_Zetaexe_DomandeRagionamento.pdf
- 06_exam_training/open_questions/architettura_concetti_base.md

## Appendice

**Stato:** verificata.
