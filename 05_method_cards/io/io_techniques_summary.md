# Method card - Tecniche di gestione I/O

Fonte: `Lezione7-IO-Interrupt-2025.pdf`, A.A. 2025-2026.

## Programmed I/O

CPU controlla stato e trasferisce dati.

```text
pro: risposta veloce al ready bit
contro: CPU bloccata in busy waiting
```

## Interrupt I/O

La periferica segnala alla CPU tramite interrupt request.

```text
pro: niente busy waiting
contro: CPU gestisce comunque il trasferimento
```

## DMA

La periferica diventa autonoma nell'accesso alla memoria.

```text
pro: CPU non interviene nel trasferimento dati
contro: serve supporto hardware e registri aggiuntivi
```
