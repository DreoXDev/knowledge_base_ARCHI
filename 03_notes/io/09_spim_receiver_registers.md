# SPIM Receiver registers

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Receiver Control register

Indirizzo:

```text
0xffff0000
```

## Bit 0 - keyboard ready bit

Caratteristiche:

- read-only;
- le scritture vengono ignorate;
- passa da 0 a 1 quando viene digitato un carattere da tastiera;
- resta a 1 finche' il carattere non viene prelevato.

Interpretazione:

```text
Ready = 0 -> nessun carattere disponibile
Ready = 1 -> carattere disponibile
```

## Bit 1 - keyboard interrupt enable bit

Caratteristiche:

- puo' essere letto e scritto;
- inizialmente vale 0;
- se messo a 1, abilita interrupt dal Receiver.

Quando e' abilitato, il terminale genera un interrupt ogni volta che viene digitato un carattere.

Attenzione:

```text
Perche' l'interrupt abbia effetto, devono essere abilitati anche gli interrupt nello Status register della CPU.
```

## Receiver Data register

Indirizzo:

```text
0xffff0004
```

Caratteristiche:

- read-only;
- contiene negli 8 bit meno significativi il codice ASCII dell'ultimo carattere digitato;
- il contenuto e' valido solo se il ready bit del Receiver Control vale 1;
- se il ready bit vale 0, il contenuto non e' definito;
- la lettura del Receiver Data riporta a 0 il ready bit del Receiver Control.

## Regola da esame

Per leggere da tastiera in busy wait:

1. leggere `Receiver Control`;
2. isolare bit 0;
3. aspettare che sia 1;
4. leggere byte da `Receiver Data`;
5. ricordare che la lettura azzera il ready bit.

## Receiver Control: primi due bit

Fonte aggiuntiva: `IOmemContrPr.pdf`.

Del Receiver Control sono utilizzati solo i primi due bit:

| Bit | Nome | Significato |
|---:|---|---|
| 0 | Ready | indica se il Receiver ha ricevuto un carattere |
| 1 | Interrupt Enable | abilita/disabilita interrupt del Receiver |

Nel controllo di programma interessa soprattutto il bit `Ready`; `Interrupt Enable` serve nella gestione ad interrupt.

## Ready bit

```text
Ready = 1 -> Receiver ha ricevuto un carattere
Ready = 0 -> Receiver non ha ricevuto alcun carattere
```

Il bit Ready e' a sola lettura.

Le scritture vengono ignorate.

Il bit Ready passa da 0 a 1 quando un carattere e' arrivato dalla tastiera ma non e' ancora stato prelevato dal registro Receiver Data.

Passa da 1 a 0 dopo che il carattere e' stato prelevato dal Receiver Data.

## Receiver Data: 8 bit ASCII

Il Receiver Data utilizza solo i primi 8 bit.

In questi 8 bit colloca il codice ASCII del tasto premuto.

Il codice e' valido solo se:

```text
Ready = 1
```

La lettura di un carattere richiede attesa del programma finche' il bit Ready non diventa 1.

