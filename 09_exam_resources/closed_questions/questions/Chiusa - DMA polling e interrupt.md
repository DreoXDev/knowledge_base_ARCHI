---
type: closed-question
topic: io
subtopic: polling-interrupt-dma
priority: high
frequency: alta
correct_answer: DMA trasferisce blocchi tra periferica e memoria con minimo intervento CPU
tools: [Calcolatrice Windows, Python, Appendice A]
memory_dependency: B
sources:
  - 06_exam_training/closed_questions/io_filtri.md
---

# Polling, interrupt e DMA

## Testo originale

> Quale è il vantaggio principale del DMA rispetto al trasferimento a controllo di programma?

## Opzioni originali

- [ ] la CPU esegue più istruzioni per ogni byte
- [x] **il controllore trasferisce blocchi tra periferica e memoria con minore intervento della CPU**
- [ ] elimina la memoria principale
- [ ] rende inutili i registri della periferica

## Risposta corretta

> Il controllore trasferisce blocchi tra periferica e memoria con minore intervento della CPU.

## Spiegazione minima

Nel polling la CPU interroga lo stato e attende attivamente. Con interrupt la CPU lavora fino alla richiesta della periferica. Con DMA inizializza indirizzo, conteggio e comando, poi il controllore trasferisce il blocco e segnala il completamento.

## Metodo da esame

Classifica la quantità di dati: un evento sporadico → interrupt; attesa continua → polling solo se accettabile; blocco grande → DMA.

## Trick utilizzabile

- **Calcolatrice Windows/Python:** confronta tempi CPU, frequenze e numero di trasferimenti.
- **Appendice A:** controlla ruoli di registri status, control e data.

## Cosa ricordare a memoria

- Polling spreca CPU; interrupt notifica; DMA sposta blocchi.

## Errori tipici

- Pensare che DMA non richieda inizializzazione CPU.
- Confondere I/O memory mapped con DMA.

## Varianti note

> I registri tipici sono dati, stato, controllo, indirizzo e conteggio; un dispositivo lento può perdere dati se il servizio arriva troppo tardi.

## Fonte

- 06_exam_training/closed_questions/io_filtri.md
