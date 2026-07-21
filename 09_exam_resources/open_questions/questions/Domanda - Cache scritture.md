# Domanda — Scritture in cache

## Testo della domanda

> **Si descrivano i problemi collegati con la scrittura di un risultato in una variabile in memoria quando la architettura hardware preveda almeno un livello di cache e le più frequenti soluzioni a questi problemi.**

## Risposta concisa

Dopo una scrittura, la copia in cache e quella in memoria possono non coincidere. Con **write-through** ogni store aggiorna subito anche il livello inferiore: la memoria è sempre aggiornata, ma il traffico aumenta; un write buffer evita di bloccare la CPU. Con **write-back** si aggiorna soltanto la linea in cache e la si marca dirty; la memoria viene aggiornata quando la linea è sostituita, con meno traffico ma maggiore complessità.

In caso di write miss si può usare **write-allocate**, caricando la linea e poi scrivendola, oppure no-write-allocate, inoltrando direttamente la scrittura al livello inferiore. Con più cache o DMA occorrono inoltre protocolli di coerenza e invalidazioni/flush appropriati.

## Fonti

- raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_21.jpeg
- 06_exam_training/open_questions/cache_gerarchia_memoria.md

## Appendice

**Stato:** verificata da fotografia.
