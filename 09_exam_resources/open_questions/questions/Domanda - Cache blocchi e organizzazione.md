# Domanda — Dimensione e organizzazione dei blocchi cache

## Testo della domanda

> **Disponendo di una cache in grado di memorizzare 4 KB di dati in totale, come si scelgono la dimensione dei blocchi e l'assegnamento dei blocchi cache a specifici blocchi di memoria per minimizzare le miss?**
>
> **Si descriva brevemente il motivo per cui se una cache è costituita da pochi blocchi, anche se molto grandi, si ha una prestazione della gerarchia di memoria peggiore di quella che si avrebbe dedicando in cache meno spazio ai singoli blocchi, ma incrementando il numero dei blocchi.**

## Risposta concisa

La scelta è un compromesso. Blocchi più grandi sfruttano la località spaziale, ma riducono il numero di linee disponibili, aumentano il miss penalty e possono caricare dati inutili. Blocchi più piccoli consentono di mantenere più regioni di memoria attive e spesso riducono miss di capacità e conflitto, ma sfruttano meno la località spaziale.

Anche la mappatura conta: una cache diretta è semplice ma può produrre conflict miss sistematici quando array usati insieme cadono nella stessa linea; una cache associativa a insiemi riduce questi conflitti. Per un ciclo che legge un array e scrive due array, si scelgono blocchi adatti al passo di accesso e insiemi/associatività che evitino collisioni tra le tre aree.

## Fonti

- raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_22.jpeg
- raw_assets/Mega/1 - Esami/Archi Foto Olcio/Olcio 52.jpeg
- 06_exam_training/open_questions/cache_gerarchia_memoria.md

## Appendice

**Stato:** la seconda variante è verificata da fotografia. Nel primo testo fotografico alcuni dettagli sugli array sono poco nitidi, ma il quesito tecnico è leggibile.
