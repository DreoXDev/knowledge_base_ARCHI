# Esercizio - Percentuale CPU in Programmed I/O

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Traccia

Trasferire 1 dato word da tastiera con controllo di programma.

Dati:

```text
tastiera = 10 byte/s
clock CPU = 250 MHz
20 cicli per byte
word = 4 byte
```

## Metodo

1. Calcolare cicli CPU necessari per trasferire una word.
2. Calcolare tempo necessario alla periferica per produrre 4 byte.
3. Calcolare cicli totali disponibili in quel tempo.
4. Calcolare il rapporto `cicli utili / cicli totali`.

## Soluzione

Cicli per 4 byte:

```text
20 cicli/byte * 4 byte = 80 cicli
```

Tempo per 4 byte:

```text
4 byte / 10 byte/s = 0,4 s
```

Cicli totali in 0,4 s:

```text
250 * 10^6 * 0,4 = 100 * 10^6 cicli
```

Percentuale uso CPU:

```text
80 / (100 * 10^6) = 8 * 10^-7 = 0,00008%
```

## Nota

Il risultato mostra che la CPU e' usata pochissimo per il trasferimento effettivo, ma nel Programmed I/O puo' restare occupata in polling.

