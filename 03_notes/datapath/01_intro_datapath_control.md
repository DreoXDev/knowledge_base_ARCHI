# Datapath e control unit

Fonte: `Cap5_Datapath.pdf`, sezioni 5.1-5.2. Affidabilita: alta.

## Obiettivo

Il processore esegue istruzioni usando due parti principali:

- datapath;
- control unit.

## Datapath

Il datapath e' l'insieme dei componenti che:

- contengono dati;
- leggono dati;
- elaborano dati;
- trasferiscono dati tra unita.

Esempi:

- PC;
- instruction memory;
- register file;
- ALU;
- data memory;
- adders;
- mux;
- sign extend.

## Control unit

La control unit genera i segnali che decidono:

- quale sorgente selezionare nei multiplexer;
- se scrivere nel register file;
- se leggere/scrivere data memory;
- quale operazione deve fare la ALU;
- come aggiornare il PC.

## Idea fondamentale

Il datapath muove ed elabora dati.

La control unit decide cosa deve fare il datapath per ogni tipo di istruzione.

## Procedura per realizzare un datapath

Fonte aggiuntiva: `Lezione4-Datapath-2025.pdf`.

Secondo la Lezione 4, per realizzare un datapath si procede cosi':

1. stabilire il set di istruzioni da implementare;
2. identificare i componenti del datapath:
   - ALU;
   - register file;
   - memoria;
   - PC;
   - multiplexer;
3. stabilire la metodologia di clocking;
4. assemblare il datapath;
5. identificare i segnali di controllo;
6. analizzare l'implementazione di ogni istruzione per determinare il setting dei segnali;
7. assemblare la logica di controllo.

## Regola da esame

Il datapath non si disegna a caso: parte dal set di istruzioni e dai componenti necessari per realizzarle.
