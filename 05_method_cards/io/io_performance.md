# Method card - Prestazioni I/O

Fonte: `dispensaIO.pdf`.

## Banda

Dati trasferiti per unita di tempo.

## Latenza

Tempo tra periferica pronta e dato trasferito.

## Tabella

| Tecnica | Banda | Latenza | CPU |
|---|---|---|---|
| Programmed I/O | alta | minima | occupata |
| Interrupt I/O | minore | maggiore | libera fino a interrupt |
| DMA | massima | minima | libera durante trasferimento |

## Lettura rapida

- Vuoi latenza minima ma accetti CPU sprecata: Programmed I/O.
- Vuoi evitare busy waiting: Interrupt I/O.
- Vuoi trasferire blocchi grandi con CPU libera: DMA.

## Interrupt

Rispetto al controllo di programma:

- banda passante minore;
- latenza maggiore.

Motivo:

- passaggio alla routine;
- save;
- identificazione periferica;
- handler;
- restore;
- ritorno.

## Confronto ufficiale 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

| Tecnica | Banda passante | Latenza |
|---|---|---|
| Programmed I/O | alta | minima |
| Interrupt I/O | minore | maggiore |
| DMA | massima | minima |

## Motivazioni ufficiali

Programmed I/O:

- poche istruzioni;
- CPU nota subito il ready bit;
- CPU bloccata in busy waiting.

Interrupt I/O:

- piu' operazioni da eseguire;
- overhead di gestione.

DMA:

- CPU non esegue istruzioni per il trasferimento dati.
