# Esercizio - Frazione CPU con DMA

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Traccia

Dati:

```text
clock = 250 MHz
blocco DMA = 8 kbyte
trasferimento = 4 Mbyte/s
inizializzazione DMA = 1000 cicli
interrupt finale = 500 cicli
```

## Metodo

1. Calcolare costo CPU per ogni trasferimento DMA.
2. Calcolare quanti DMA al secondo.
3. Calcolare cicli CPU usati al secondo.
4. Dividere per cicli disponibili al secondo.

## Soluzione

Cicli per DMA:

```text
1000 + 500 = 1500 cicli
```

DMA al secondo:

```text
4 Mbyte/s / 8 kbyte = 500 DMA/s
```

Cicli CPU usati:

```text
1500 * 500 = 750000 cicli/s
```

Frazione CPU:

```text
750000 / 250000000 = 0,003 = 0,3%
```

## Risultato

```text
0,3%
```

