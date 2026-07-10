# Esercizio - Frazione CPU per gestione interrupt

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Traccia

Dati:

```text
clock = 250 MHz
trasferimento = 4 Mbyte/s
blocchi = 4 word = 16 byte
costo interrupt = 500 cicli
```

## Metodo

1. Calcolare quanti interrupt al secondo.
2. Moltiplicare per cicli per interrupt.
3. Dividere per cicli disponibili al secondo.

## Soluzione

Interrupt al secondo:

```text
4 * 10^6 byte/s / 16 byte = 250000 interrupt/s
```

Cicli per gestire interrupt:

```text
250000 * 500 = 125000000 cicli/s
```

Cicli disponibili:

```text
250000000 cicli/s
```

Frazione CPU:

```text
125M / 250M = 50%
```

## Risultato

```text
50%
```

