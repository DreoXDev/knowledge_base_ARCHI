# Domanda — File oggetto ed eseguibile

## Testo della domanda

> **Con riferimento alla catena programmativa che porta da un programma sorgente scritto in un linguaggio di alto livello a un programma eseguibile caricato in memoria, si descrivano le differenze tra un file oggetto generato dall'assemblare e un file eseguibile generato dal linker.**

## Risposta concisa

Il file oggetto contiene codice macchina rilocabile, tabella dei simboli, informazioni di rilocazione e riferimenti esterni ancora non risolti. L'eseguibile prodotto dal linker unisce i moduli e le librerie richieste, assegna gli indirizzi finali o le informazioni necessarie al caricamento e risolve i riferimenti tra moduli. È quindi pronto per essere caricato ed eseguito dal loader.

## Fonti

- raw_assets/Mega/1 - Esami/Archi Foto Olcio/Olcio 17.jpeg
- 06_exam_training/open_questions/catena_programmativa_domande_aperte.md

## Appendice

**Stato:** verificata da fotografia. “assemblare” è riportato come compare nella fonte.
