# Domanda — Pipeline e hazard

## Testo della domanda

> **Si spieghi il significato dell'affermazione “la pipeline aumenta il throughput ma non necessariamente riduce la latenza”.**
>
> **Si descrivano i data hazard e le tecniche per gestirli.**
>
> **Si descriva il ruolo di stall, bolle e predizione dei salti.**

## Risposta concisa

La pipeline sovrappone le fasi di istruzioni diverse: dopo il riempimento può completare circa un'istruzione per ciclo, quindi aumenta il throughput. Una singola istruzione attraversa comunque tutte le fasi e può avere latenza uguale o maggiore per registri di pipeline e squilibrio degli stadi.

Un data hazard nasce quando un'istruzione richiede un valore prodotto da una precedente non ancora disponibile. Il forwarding inoltra il risultato direttamente tra stadi; se non basta, la Control Unit inserisce uno stall, cioè una bolla che ritarda l'istruzione dipendente. I control hazard dei branch si limitano calcolando presto la destinazione, predicendo il salto e facendo flush delle istruzioni speculative errate.

## Fonti

- raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-2223_DomandeQuiz.pdf
- 06_exam_training/open_questions/pipeline_hazards_open_questions.md

## Appendice

**Stato:** verificata.
