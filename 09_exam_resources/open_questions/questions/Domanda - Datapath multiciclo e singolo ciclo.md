# Domanda — Datapath multiciclo e singolo ciclo

## Testo della domanda

> **Si chiarisca il motivo per cui una implementazione multi-ciclo del datapath MIPS32 sia più veloce di una implementazione singolo ciclo.**

## Risposta concisa

Nel datapath a singolo ciclo il periodo di clock deve essere lungo abbastanza per l'istruzione più lenta, di norma un load, anche quando si esegue un'istruzione breve. Nel datapath multiciclo ogni fase usa un ciclo separato: il clock può quindi essere più corto e le risorse, come ALU e memoria, vengono riutilizzate in fasi diverse.

Va precisato che non tutte le singole istruzioni terminano in meno tempo assoluto: un'istruzione multiciclo richiede più cicli. Il vantaggio è un periodo di clock più breve e un costo hardware più basso grazie al riuso delle risorse.

## Fonti

- raw_assets/Mega/1 - Esami/Archi Foto Olcio/Olcio 51.jpeg
- 06_exam_training/open_questions/mips_control_unit_domande_aperte.md

## Appendice

**Stato:** verificata da fotografia.
