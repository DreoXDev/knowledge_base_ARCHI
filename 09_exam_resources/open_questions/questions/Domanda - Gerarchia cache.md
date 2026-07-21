# Domanda — Gerarchia di cache

## Testo della domanda

> **Si descriva il ruolo della cache nella gerarchia di memoria e i vantaggi di più livelli.**
>
> **Si motivi la separazione, quando presente, tra cache istruzioni e cache dati.**

## Risposta concisa

La cache conserva copie dei dati e delle istruzioni usati di recente, sfruttando località temporale e spaziale per ridurre il tempo medio di accesso rispetto alla memoria principale. Più livelli bilanciano velocità, capacità e costo: L1 è piccola e molto rapida; livelli successivi sono più grandi e più lenti ma riducono gli accessi alla RAM.

Una L1 separata per istruzioni e dati permette di eseguire nello stesso ciclo fetch e accesso ai dati, evitando conflitti strutturali nella pipeline. Il rovescio della medaglia è una capacità meno flessibile e la necessità di mantenere coerente il codice modificato in memoria quando rilevante.

## Fonti

- raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-2223_DomandeQuiz.pdf
- 06_exam_training/open_questions/cache_gerarchia_memoria.md

## Appendice

**Stato:** verificata.
