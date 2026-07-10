# SPIM terminal device

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Definizione

SPIM simula una periferica di I/O chiamata terminal device.

Questa periferica permette a un programma MIPS di:

- leggere caratteri ASCII digitati da tastiera;
- scrivere caratteri ASCII sulla console.

Per usarla bisogna abilitare:

```text
Enable Mapped I/O
```

## Receiver e Transmitter

Il terminal device e' composto da due dispositivi distinti e indipendenti.

### Receiver

Legge caratteri ASCII dalla tastiera.

### Transmitter

Visualizza caratteri ASCII sulla console.

## Indipendenza

Receiver e Transmitter sono indipendenti:

- un tasto premuto sulla tastiera non viene mostrato automaticamente sulla console;
- un programma deve fare esplicitamente eco del carattere.

Per fare eco:

1. leggere il carattere dal Receiver;
2. scriverlo nel Transmitter.

## Registri memory-mapped

Per il controllo del terminal device sono usati 4 registri memory-mapped.

Ogni registro e' un'area di memoria di 32 bit a uno specifico indirizzo.

| Registro | Indirizzo | Funzione |
|---|---|---|
| Receiver Control | `0xffff0000` | stato tastiera + interrupt enable |
| Receiver Data | `0xffff0004` | byte ASCII ricevuto |
| Transmitter Control | `0xffff0008` | stato console + interrupt enable |
| Transmitter Data | `0xffff000c` | byte ASCII da trasmettere |

## Periferiche in PCSPIM

Fonte aggiuntiva: `IOmemContrPr.pdf`.

PCSPIM simula solo due periferiche:

- console alfanumerica;
- tastiera utente.

La tastiera simulata permette di leggere caratteri dalla tastiera reale.

La console permette di scrivere caratteri su un display alfanumerico simulato in una finestra apposita.

## Tastiera e console

La tastiera della console e' mappata sulla tastiera del calcolatore che esegue il simulatore.

Sia input sia output rispettano il modello dell'esempio della stampante.

In entrambi i casi l'interfaccia e' composta da:

- registro dati;
- registro di stato.

## Indipendenza in PCSPIM

I due dispositivi sono indipendenti.

Un tasto premuto sulla tastiera non viene automaticamente mostrato sulla console.

Il programma deve esplicitamente fare eco del carattere letto dal Receiver inviandolo al Transmitter.

