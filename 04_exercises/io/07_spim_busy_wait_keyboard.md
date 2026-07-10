# Esercizio ASM - Busy wait su tastiera SPIM

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Obiettivo

Realizzare un programma che legge un carattere da tastiera tramite Receiver Control/Data e lo stampa usando syscall.

## Registri usati

```mips
li $t0, 0xFFFF0000   # Receiver Control
li $t2, 0xFFFF0004   # Receiver Data
```

## Pattern busy wait

```mips
BusyWaitRead:
    lw   $t1, 0($t0)        # Receiver Control
    andi $t9, $t1, 0x1      # isola bit 0 ready
    beqz $t9, BusyWaitRead  # se ready=0, aspetta

    lb   $t3, 0($t2)        # legge byte da Receiver Data
```

## Spiegazione

- `lw` legge il registro di controllo;
- `andi 0x1` conserva solo il ready bit;
- `beqz` ripete il ciclo finche' ready bit = 0;
- `lb` legge il carattere ricevuto;
- la lettura di Receiver Data riporta il ready bit a 0.

## Fine programma

Nell'esempio il carattere `q` viene usato per terminare.

## Nota

Il programma stampa il messaggio usando syscall e non usando il Transmitter Data register.

## Flowchart concettuale

```text
READY?
  no -> READY?
  si -> leggere Receiver Data
```

## Collegamento con Receiver

Per leggere un carattere da tastiera:

1. controlla il bit Ready del Receiver Control;
2. se Ready = 0, continua ad aspettare;
3. se Ready = 1, leggi Receiver Data;
4. il dato letto e' il codice ASCII del tasto premuto.

