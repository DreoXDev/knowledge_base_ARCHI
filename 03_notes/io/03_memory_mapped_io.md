# Memory Mapped I/O

Fonte: `dispensaIO.pdf`.

## Idea

Nel Memory Mapped I/O una parte dello spazio di indirizzamento viene usata per comunicare con le periferiche.

Alcuni indirizzi non rappresentano celle RAM, ma registri di dispositivi.

## Conseguenza

La CPU comunica con le periferiche usando normali istruzioni di accesso alla memoria, come:

```mips
lw
sw
```

L'indirizzo usato non e' un indirizzo di memoria normale, ma un indirizzo associato alla periferica.

## Registri della periferica

### Registro di stato

Indica lo stato della periferica, per esempio:

```text
busy
ready
```

E' scritto dalla periferica, che normalmente e' piu' lenta della CPU.

### Registro dati

Contiene i dati di input o output della periferica.

## Ruolo della CPU

Nel caso elementare, la CPU interroga lo stato della periferica.

Se la periferica e' pronta, la CPU richiede o effettua il trasferimento del dato.

## Nota su sistema operativo e QTSPIM

In un sistema reale, lo spazio di indirizzamento delle periferiche non e' normalmente accessibile dai programmi utente, ma solo dal sistema operativo.

QTSPIM non implementa questa separazione.

Per gli esperimenti del corso, QTSPIM usa Memory Mapped I/O per mettere in comunicazione CPU e periferiche esterne.

## Memory Mapped I/O in SPIM

SPIM realizza solo alcune tecniche di gestione I/O:

- busy wait / Programmed I/O;
- interrupt.

SPIM non realizza DMA.

Per usare il terminal device di SPIM deve essere abilitata l'opzione:

```text
Enable Mapped I/O
```

Il terminal device permette al programma MIPS di:

- leggere caratteri digitati da tastiera;
- scrivere caratteri sulla console.

La periferica simulata e' divisa in due dispositivi indipendenti:

- Receiver;
- Transmitter.

## Memoria utente e spazio riservato

Fonte aggiuntiva: `IOmemContrPr.pdf`.

Finora si sono considerate locazioni di memoria del:

- Text segment;
- Data segment;
- Stack segment.

La memoria per i programmi utente arriva fino a:

```text
0x7FFFFFFC
```

La parte di memoria oltre questa locazione e' riservata al sistema e viene usata, tra le altre cose, per la comunicazione con le periferiche.

## Significato di Memory Mapped

Una periferica puo' avere uno spazio in memoria dedicato.

Questa porzione di memoria e' dedicata ai registri della periferica.

`Memory mapped` significa che ogni registro della periferica appare anche in memoria in una locazione a esso dedicata.

## Accesso alle periferiche

Poiche' i registri della periferica sono mappati in memoria, le operazioni di accesso alle periferiche sono simili a normali operazioni di lettura/scrittura in memoria.

Esempi:

- scrittura dati su disco;
- lettura da tastiera;
- scrittura su console.

## Nota su altre architetture

Non tutte le architetture adottano Memory Mapped I/O.

Alcuni processori Intel usano un bus per comunicazione con periferiche distinto dal bus processore-memoria.

## Versione ufficiale 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

Una parte della memoria riservata al sistema viene usata per la comunicazione con le periferiche.

Ogni periferica ha uno spazio dedicato nella memoria.

A ogni periferica viene assegnato un identificatore unico, cioe' un indirizzo unico.

I registri dell'interfaccia della periferica sono mappati in memoria.

## Accesso da programma utente

Questi registri non sono accessibili direttamente da un programma utente.

I programmi utente devono passare dal sistema operativo per accedere a questi registri riservati.

Nel modello reale, quindi, l'accesso diretto ai registri memory-mapped e' compito del sistema operativo.

Nel modello didattico SPIM/QTSPIM, invece, il simulatore puo' permettere a un programma assembly di accedere direttamente agli indirizzi memory-mapped per scopi didattici. Questo non va letto come separazione completa tra utente e kernel.

## Accesso dal punto di vista della CPU

Dal punto di vista della CPU, l'accesso alla periferica e' simile all'accesso alla memoria.

Esempi:

```mips
lw
sw
```

Non tutte le architetture degli elaboratori usano questa soluzione.
