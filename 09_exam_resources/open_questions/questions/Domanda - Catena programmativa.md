# Domanda — Catena programmativa

## Testo della domanda

> **Si descriva la catena programmativa che porta da un programma sorgente scritto in un linguaggio di alto livello a un programma eseguibile caricato in memoria.**
>
> **Si descriva il funzionamento del componente “compilatore”, “assemblatore”, “linker”, “loader” o “debugger” della catena programmativa, chiarendo quali siano gli ingressi, le uscite e chi predispone gli ingressi.**

## Risposta concisa

Il compilatore traduce il sorgente ad alto livello in assembly o codice oggetto; l'assembler genera il file oggetto con codice macchina rilocabile, simboli e riferimenti esterni. Il linker combina moduli e librerie, risolve i simboli e produce l'eseguibile. Infine il loader lo colloca in memoria, prepara il processo e trasferisce il controllo al punto di ingresso.

Gli ingressi del compilatore sono il sorgente e le opzioni predisposte dal programmatore; la sua uscita è assembly o file oggetto. L'assembler riceve l'assembly e produce un oggetto. Il linker riceve oggetti e librerie, scelti dal sistema di build o dal programmatore, e produce l'eseguibile. Il loader riceve l'eseguibile quando il sistema operativo avvia il programma e prepara lo spazio di memoria. Il debugger usa eseguibile, simboli e stato di esecuzione per fermare, osservare e controllare il programma.

## Fonti

- raw_assets/Mega/1 - Esami/[21-22] Foto Esami/ARCHI-Q-2122_4.jpg
- raw_assets/Mega/2 - Raccolta domande/ARCHI-RA-1920_DomandeQuiz.pdf
- 06_exam_training/open_questions/catena_programmativa_domande_aperte.md

## Appendice

**Stato:** verificata da fotografia.
