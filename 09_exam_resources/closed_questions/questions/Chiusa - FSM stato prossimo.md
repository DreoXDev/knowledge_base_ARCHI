---
type: closed-question
topic: fsm
subtopic: transizione-e-ingressi
priority: medium
frequency: media
correct_answer: il prossimo stato dipende da stato corrente e ingressi significativi
tools: [Python]
memory_dependency: C
sources:
  - 06_exam_training/closed_questions/sequenziali_filtri.md
---

# FSM: stato corrente, ingresso e prossimo stato

## Testo originale

> In una FSM, da quali elementi dipende la funzione di transizione?

## Opzioni originali

- [ ] solo dagli ingressi
- [ ] solo dallo stato corrente
- [x] **dallo stato corrente e dagli ingressi significativi**
- [ ] solo dall'uscita

## Risposta corretta

> Dallo stato corrente e dagli ingressi significativi.

## Spiegazione minima

La rete di next-state riceve stato corrente e ingressi; la sua uscita viene memorizzata nel registro di stato al clock. Un ingresso irrilevante non deve produrre righe distinte nella tabella: può essere indicato come don't care.

## Metodo da esame

Per ogni stato elenca solo gli ingressi che possono cambiare transizione o uscita. Poi controlla copertura, determinismo e stato iniziale.

## Trick utilizzabile

- **Python:** genera le combinazioni degli ingressi se la tabella è grande; verifica che non manchino casi.

## Cosa ricordare a memoria

- FSM = stato presente + ingressi → stato prossimo.
- Il clock aggiorna il registro di stato.

## Errori tipici

- Duplicare inutilmente righe per ingressi irrilevanti.
- Confondere output Moore e Mealy.

## Varianti note

> Le condizioni significative e gli ingressi don't care determinano il numero minimo di righe della tabella.

## Fonte

- 06_exam_training/closed_questions/sequenziali_filtri.md
