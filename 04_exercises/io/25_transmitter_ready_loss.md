# Esercizio - Transmitter Data e perdita carattere

Fonte: `IOmemContrPr.pdf`.

## Domanda tipo

Cosa succede se si scrive nel Transmitter Data quando Ready = 0?

## Risposta

Il carattere non viene visualizzato e va perso.

E' possibile scrivere correttamente nel Transmitter Data solo quando il bit Ready del Transmitter Control vale 1.

## Regola

```text
Ready = 1 -> si puo' scrivere
Ready = 0 -> non scrivere, dato perso
```

