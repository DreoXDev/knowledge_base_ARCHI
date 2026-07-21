# Domanda — DMA e registri del controllore

## Testo della domanda

> **Si descrivano i benefici dell'accesso diretto alla memoria (DMA) e gli elementi che consentono il controllo del trasferimento.**

## Risposta concisa

Con il DMA la CPU inizializza il trasferimento e il controllore sposta un blocco direttamente tra periferica e memoria. La CPU non deve eseguire un'istruzione per ogni parola: diminuiscono overhead e interrupt, e aumenta il throughput dei trasferimenti grandi.

Il controllore DMA espone tipicamente registri di indirizzo/buffer, conteggio, comando-controllo e stato. Durante il trasferimento può diventare bus master; al termine aggiorna lo stato e genera un interrupt. La CPU deve comunque gestire arbitraggio del bus, coerenza delle cache e protezione degli indirizzi.

## Fonti

- raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-2223_DomandeQuiz.pdf
- 06_exam_training/open_questions/architettura_concetti_base.md

## Appendice

**Stato:** verificata.
