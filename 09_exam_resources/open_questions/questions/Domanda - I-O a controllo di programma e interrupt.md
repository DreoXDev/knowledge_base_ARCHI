# Domanda — I/O a controllo di programma e a interrupt

## Testo della domanda

> **Si confrontino l'I/O a controllo di programma e l'I/O gestito tramite interrupt.**

## Risposta concisa

Nell'I/O a controllo di programma la CPU interroga ripetutamente il registro di stato della periferica e resta in attesa attiva finché il dato non è pronto: è semplice e può essere adatto a eventi molto rapidi, ma spreca cicli di CPU. Nell'I/O a interrupt la CPU avvia l'operazione e può eseguire altro lavoro; la periferica interrompe quando richiede servizio. Si guadagna uso della CPU, a costo di latenza e overhead per salvataggio/ripristino del contesto.

Per trasferimenti grandi il DMA evita anche il passaggio di ogni dato attraverso la CPU.

## Fonti

- raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-2223_DomandeQuiz.pdf
- 06_exam_training/open_questions/architettura_concetti_base.md

## Appendice

**Stato:** verificata.
