# Esercizio - Programmed I/O con floppy e hard disk

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Traccia

Determinare la percentuale di tempo in cui la CPU e' effettivamente utilizzata per trasferire 1 word con gestione di programma.

Dati:

```text
20 cicli/byte
clock CPU = 50 MHz
word = 4 byte
floppy = 50 Kbyte/s
hard disk = 2 Mbyte/s
```

## Metodo generale

Cicli utili per trasferire 1 word:

```text
20 cicli/byte * 4 byte = 80 cicli
```

Tempo periferica per 4 byte:

```text
tempo = 4 byte / velocita
```

Cicli totali in quel tempo:

```text
cicli_totali = tempo * frequenza_clock
```

Percentuale:

```text
percentuale = cicli_utili / cicli_totali * 100
```

## Floppy disk

```text
50 Kbyte/s = 50 * 10^3 byte/s
```

Tempo per 4 byte:

```text
4 / (50 * 10^3) = 0,08 * 10^-3 s
```

Cicli totali:

```text
50 * 10^6 * 0,08 * 10^-3 = 4 * 10^3 cicli
```

Percentuale:

```text
80 / 4000 * 100 = 2%
```

## Hard disk

```text
2 Mbyte/s = 2 * 10^6 byte/s
```

Tempo per 4 byte:

```text
4 / (2 * 10^6) = 2 * 10^-6 s
```

Cicli totali:

```text
50 * 10^6 * 2 * 10^-6 = 100 cicli
```

Percentuale:

```text
80 / 100 * 100 = 80%
```

## Risultati

```text
Floppy: 2%
Hard disk: 80%
```

