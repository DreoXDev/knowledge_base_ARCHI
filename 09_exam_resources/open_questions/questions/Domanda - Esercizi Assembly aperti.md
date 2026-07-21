# Domanda — Esercizi Assembly aperti

## Testo della domanda

> **Si riportino nella risposta, con commenti esplicativi, le righe assembly da aggiungere a completamento del codice sotto. Il programma, che verificheremo in QtSpim, deve implementare la seguente logica: SE il numero in memoria all'indirizzo “num” è minore del valore presente in $t1 ALLORA stampa con syscall l'intero risultato della somma aritmetica dei valori con segno presenti in “num” e in $t1 ALTRIMENTI scrivi in memoria all'indirizzo “num” il numero 12.**
>
> **SE $t0 è uguale al doppio del numero che si trova in memoria all'indirizzo “num” ALLORA $t1 viene azzerato ALTRIMENTI fai exit con syscall.**

## Risposta concisa

Il metodo corretto è prima caricare la word con una load, poi usare istruzioni con segno per confronto e somma. Nella prima variante si salta al ramo “altrimenti” quando il confronto non vale; nel ramo vero si calcola la somma e si richiama la syscall di stampa, nell'altro si carica 12 e lo si memorizza.

Nella seconda variante si carica num, si ottiene il doppio con una somma del registro con sé stesso, si confronta con $t0 e si usa un branch per scegliere tra l'azzeramento di $t1 e la syscall di uscita. I registri temporanei e i codici syscall vanno scelti coerentemente con il frammento iniziale fornito nel compito.

## Fonti

- raw_assets/Mega/1 - Esami/Archi Foto Olcio/Olcio 18.jpeg
- raw_assets/Mega/1 - Esami/Archi Foto Olcio/Olcio 34.jpeg
- raw_assets/Mega/1 - Esami/Archi Foto Olcio/Olcio 35.jpeg
- 06_exam_training/open_questions/istruzioni_mips_open_questions.md

## Appendice

**Stato:** verificata da fotografie. Le istruzioni iniziali complete e i dettagli di impaginazione restano nelle immagini.
