# Passi di I/O - versione semplificata

Fonte: `Lezione7-IO-Interrupt-2025.pdf`, A.A. 2025-2026.

## Passi

1. La CPU interroga lo stato della periferica.
2. La periferica restituisce il suo stato.
3. Se la periferica e' pronta a trasmettere o ricevere dati, la CPU richiede il trasferimento.
4. La CPU invia o riceve i dati.

## Schema

```text
CPU legge stato periferica
periferica restituisce stato
se ready:
    CPU richiede trasferimento
    CPU invia/riceve dati
else:
    CPU attende o usa un'altra tecnica di gestione
```

## Collegamento

Questa e' la versione base da cui derivano:

- Programmed I/O;
- Interrupt Driven I/O;
- DMA.
