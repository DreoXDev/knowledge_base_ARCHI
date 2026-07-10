# Method card - Registri SPIM terminal device

Fonte: `Esercitazione9-GestioneIO.pdf`.

| Registro | Indirizzo | Bit/dato importante |
|---|---|---|
| Receiver Control | `0xffff0000` | bit 0 ready, bit 1 interrupt enable |
| Receiver Data | `0xffff0004` | 8 bit ASCII ricevuti |
| Transmitter Control | `0xffff0008` | bit 0 ready, bit 1 interrupt enable |
| Transmitter Data | `0xffff000c` | 8 bit ASCII da trasmettere |

## Receiver Data

Leggere Receiver Data azzera il ready bit del Receiver Control.

Il dato ASCII e' valido solo se il Receiver ready bit vale 1.

## Transmitter Data

Scrivere Transmitter Data azzera il ready bit del Transmitter Control finche' il carattere non e' trasmesso.

Se il Transmitter ready bit e' 0, i dati scritti sono ignorati.

## PCSPIM

Receiver e Transmitter sono indipendenti: un tasto premuto non viene mostrato automaticamente sulla console. Serve eco esplicito.

