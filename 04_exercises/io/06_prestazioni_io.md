# Esercizio - Prestazioni I/O

Fonte: `dispensaIO.pdf`.

## Domanda tipo

Confronta Programmed I/O, Interrupt I/O e DMA in termini di banda, latenza e uso della CPU.

## Soluzione

| Tecnica | Banda | Latenza | Motivazione |
|---|---|---|---|
| Programmed I/O | alta | minima | CPU dedicata al controllo continuo |
| Interrupt I/O | minore | maggiore | overhead interrupt/context/handler |
| DMA | massima | minima | trasferimento diretto via hardware |

## Nota

Programmed I/O puo' avere latenza minima, ma questo non significa che sia sempre la soluzione migliore: tiene la CPU occupata in busy waiting.

