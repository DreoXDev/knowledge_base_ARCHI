# Domanda — Register file a due uscite

## Testo della domanda

> **Si spieghi perché il register file MIPS dispone di due porte di lettura e di una porta di scrittura.**

## Risposta concisa

Molte istruzioni MIPS leggono due operandi nello stesso ciclo, per esempio add, sub e beq: servono quindi due porte di lettura indipendenti, indicate da rs e rt. Il risultato viene normalmente scritto in un solo registro destinazione per istruzione, perciò basta una porta di scrittura. Il registro zero resta sempre a zero e una scrittura verso di esso viene ignorata.

## Fonti

- raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-2223_DomandeQuiz.pdf
- 06_exam_training/open_questions/mips_control_unit_domande_aperte.md

## Appendice

**Stato:** verificata.
