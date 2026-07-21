---
type: closed-question
topic: eccezioni
subtopic: epc-cause-e-vettore
priority: high
frequency: media
correct_answer: Cause salva causa; EPC salva PC-4 nel modello multiciclo
tools: [QtSPIM, Appendice A]
memory_dependency: C
sources:
  - 06_exam_training/closed_questions/datapath_filtri.md
---

# Eccezioni MIPS: EPC, Cause e vettore

## Testo originale

> Nel modello MIPS della lezione, la causa dell'eccezione viene salvata in:

## Opzioni originali

- [ ] EPC
- [x] **Cause**
- [ ] MDR
- [ ] ALUOut

## Risposta corretta

> Cause.

## Spiegazione minima

Cause registra il tipo di eccezione; EPC conserva l'indirizzo dell'istruzione da riprendere. Nel datapath multiciclo della lezione il PC è già PC+4 quando si riconosce l'eccezione, quindi viene salvato PC-4. Il vettore dell'handler mostrato è 0x80000180.

## Metodo da esame

Ricorda: “Cause dice perché, EPC dice dove tornare”. Controlla se il modello salva il PC prima o dopo il suo incremento.

## Trick utilizzabile

- **QtSPIM:** prova overflow o indirizzo disallineato e osserva PC/registri di eccezione se disponibili.
- **Appendice A:** verifica CP0 e percorso del gestore.

## Cosa ricordare a memoria

- CP0 13 = Cause; CP0 14 = EPC.
- Nel modello del corso: EPC ← PC-4.

## Errori tipici

- Confondere interrupt asincrono con eccezione sincrona.
- Salvare PC+4 senza considerare il momento della rilevazione.

## Varianti note

> AdEL è address error in load/fetch; Ov è overflow aritmetico. PCSource=11 seleziona il vettore dell'handler.

## Fonte

- 06_exam_training/closed_questions/datapath_filtri.md
