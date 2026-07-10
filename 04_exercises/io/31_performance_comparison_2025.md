# Esercizio - Prestazioni I/O

Fonte: `Lezione7-IO-Interrupt-2025.pdf`, A.A. 2025-2026.

## Domanda tipo

Confronta Programmed I/O, Interrupt I/O e DMA in termini di banda e latenza.

## Risposta

| Tecnica | Banda passante | Latenza | Motivazione |
|---|---|---|---|
| Programmed I/O | alta | minima | CPU controlla subito ready bit e trasferisce con poche istruzioni |
| Interrupt I/O | minore | maggiore | ogni trasferimento richiede piu' operazioni di gestione |
| DMA | massima | minima | CPU non esegue istruzioni per il trasferimento dati |

## Definizioni

Banda passante:

```text
quantita di dati trasferiti per unita di tempo
```

Latenza:

```text
tempo tra periferica pronta e dato trasferito
```
