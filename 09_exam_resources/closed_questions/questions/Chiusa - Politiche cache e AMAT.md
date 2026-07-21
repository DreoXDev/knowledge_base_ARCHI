---
type: closed-question
topic: cache
subtopic: replacement-write-e-amat
priority: high
frequency: alta
correct_answer: write-through aggiorna subito RAM; write-back usa dirty bit
tools: [Calcolatrice Windows, Python]
memory_dependency: B
sources:
  - 06_exam_training/closed_questions/cache_filtri.md
---

# Politiche cache e tempo medio

## Testo originale

> Quale affermazione descrive correttamente la write-back?

## Opzioni originali

- [ ] aggiorna sempre subito la RAM
- [x] **aggiorna il livello inferiore alla sostituzione di una linea dirty**
- [ ] non richiede alcun bit di stato
- [ ] elimina i cache miss

## Risposta corretta

> Aggiorna il livello inferiore alla sostituzione di una linea dirty.

## Spiegazione minima

Write-through aggiorna subito memoria/livello inferiore; write-back rimanda l'aggiornamento e usa un dirty bit. LRU sostituisce la linea usata meno di recente. Il tempo medio è hit time + miss rate × miss penalty.

## Metodo da esame

Per una sequenza annota per ogni accesso: hit/miss, contenuto della linea, ordine LRU, dirty. Poi conta miss e applica la formula AMAT.

## Trick utilizzabile

- **Python:** una breve simulazione evita errori nelle sequenze LRU.
- **Calcolatrice Windows:** percentuali, somme e AMAT.

## Cosa ricordare a memoria

- Through subito; back alla sostituzione.
- AMAT = hit time + miss rate × miss penalty.

## Errori tipici

- Confondere write-allocate con write-back.
- Aggiornare la RAM durante ogni store in write-back.

## Varianti note

> Cache piccola con blocchi enormi può peggiorare capacità e miss penalty; LRU riguarda la scelta della vittima.

## Fonte

- 06_exam_training/closed_questions/cache_filtri.md
