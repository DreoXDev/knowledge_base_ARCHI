# Prestazioni I/O: banda passante e latenza

Fonte: `dispensaIO.pdf`.

## Banda passante

La banda passante misura la quantita di dati trasferiti in una unita di tempo.

```text
banda = dati / tempo
```

E' una misura di flusso.

## Latenza

La latenza misura il tempo tra:

```text
periferica pronta
```

e:

```text
dato trasferito
```

E' una misura di tempo.

## Confronto

| Tecnica | Banda passante | Latenza | Uso CPU |
|---|---|---|---|
| Programmed I/O | alta | minima | CPU occupata in polling |
| Interrupt I/O | minore | maggiore | CPU libera finche' arriva interrupt |
| DMA | massima | minima secondo dispensa | CPU libera durante trasferimento |

## Programmed I/O

La CPU e' dedicata all'I/O, quindi puo' accorgersi subito del passaggio della periferica a `ready`.

Questo riduce la latenza, ma spreca tempo di CPU.

## Interrupt I/O

La CPU non resta in attesa, ma ogni trasferimento richiede risposta a interrupt, salvataggio contesto e handler.

Per questo la banda e' minore e la latenza maggiore rispetto al polling.

## DMA

Il trasferimento effettivo e' fatto da hardware dedicato.

Ogni dato non deve fare il percorso RAM -> CPU -> periferica, ma viene trasferito direttamente tra memoria e periferica.

Secondo la dispensa:

- banda passante massima;
- latenza minima;
- CPU libera durante il trasferimento.

## Prestazioni DMA secondo IO_DMA

Fonte aggiuntiva: `IO_DMA.pdf`.

Con DMA:

```text
latenza minima
banda passante massima
```

## Perche' la banda passante e' massima

La CPU non deve eseguire una istruzione per ogni dato trasferito.

Il trasferimento avviene direttamente tra periferica e memoria.

L'attesa residua e' legata all'arbitraggio del bus, cioe' al blocco del bus da parte della CPU.

Nel materiale viene indicato come caso pessimo un tempo dell'ordine di una istruzione.

## Perche' la latenza e' minima

Nessuna istruzione e' eseguita dalla CPU per il trasferimento elementare.

L'unica latenza rilevante e' il tempo per ottenere accesso al bus.

## Nota

La gestione dell'interruzione finale genera software a seguito del completamento del trasferimento, ma non riguarda ogni singolo dato trasferito.

## Banda passante e latenza nell'I/O ad interrupt

Fonte aggiuntiva: `IOinterruptSel.pdf`.

Per valutare l'efficienza della gestione ad interrupt ci si pone una domanda simile al controllo di programma:

```text
quanto codice bisogna attraversare per fare un trasferimento elementare?
```

Con interrupt esiste:

- overhead iniziale;
- overhead finale nel gestore degli interrupt;
- identificazione della periferica;
- passaggio di controllo dal programma utente alla routine di gestione;
- restore e ritorno al programma.

Per questo, rispetto al controllo di programma, in generale si ha:

- minore banda passante;
- maggiore latenza.

## Perche' minore banda passante

Per il trasferimento di ogni dato e' necessario piu' tempo, a causa delle operazioni aggiuntive di gestione interrupt.

## Perche' maggiore latenza

C'e' una quantita maggiore di operazioni da eseguire prima di completare il trasferimento.

## Prestazioni - definizioni ufficiali 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

Le misure principali per valutare l'efficienza della gestione delle operazioni di I/O sono:

- banda passante;
- latenza.

La banda passante rappresenta la quantita di dati che si puo' trasferire per unita di tempo.

La latenza rappresenta il tempo che intercorre tra:

```text
istante in cui una periferica e' pronta per il trasferimento
```

e:

```text
istante in cui il dato viene trasferito
```

## Confronto ufficiale 2025-2026

| Tecnica | Banda passante | Latenza | Motivazione |
|---|---|---|---|
| Programmed I/O | alta | minima | la CPU trasferisce subito il dato e la gestione richiede poche istruzioni |
| Interrupt I/O | minore | maggiore | ogni trasferimento richiede piu' operazioni di gestione |
| DMA | massima | minima | la CPU non deve eseguire istruzioni per il trasferimento dati |

Nel Programmed I/O, se si trasferiscono piu' dati, per esempio 1 KB, si ha:

- ciclo interno per il trasferimento di ogni byte;
- ciclo esterno per il trasferimento di tutti i byte.
