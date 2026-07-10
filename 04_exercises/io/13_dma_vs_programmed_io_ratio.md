# Esercizio - Rapporto tempo CPU DMA / Programmed I/O

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Traccia

Trasferire un testo da:

```text
2 Mbyte
```

Dati:

```text
clock CPU = 500 MHz
velocita device = 1 KB/s = 1000 byte/s
setup DMA = 10 cicli
prologo/epilogo Programmed I/O trascurabile
```

## Tempo CPU per DMA

Cicli CPU:

```text
10 cicli
```

Tempo:

```text
10 / (500 * 10^6) = 2 * 10^-8 s
```

## Tempo CPU per I/O a controllo di programma

Tempo di trasferimento:

```text
2 * 10^6 byte / 1 * 10^3 byte/s = 2 * 10^3 s
```

Cicli CPU:

```text
2 * 10^3 * 500 * 10^6 = 10^12 cicli
```

## Rapporto

Rapporto cicli:

```text
10 / 10^12 = 10^-11
```

Rapporto tempi:

```text
(2 * 10^-8) / (2 * 10^3) = 10^-11
```

## Risultato

```text
tempo CPU DMA / tempo CPU programmed I/O = 10^-11
```

## Nota

Il risultato mostra quanto il busy wait sia inefficiente quando la periferica e' molto lenta e il trasferimento e' grande.

## Variante IO_DMA - setup DMA 8 cicli

Fonte: `IO_DMA.pdf`.

Dati:

```text
testo = 2 Mbyte = 2 * 10^6 byte
clock CPU = 500 MHz = 500 * 10^6 Hz
device = 1 KB/s = 1000 byte/s
setup DMA = 8 cicli
prologo/epilogo Programmed I/O trascurabile
```

Tempo CPU DMA:

```text
8 / (500 * 10^6) = 1,6 * 10^-8 s
```

Tempo CPU Programmed I/O:

```text
2 * 10^6 / 1000 = 2 * 10^3 s
```

Rapporto:

```text
(1,6 * 10^-8) / (2 * 10^3) = 0,8 * 10^-11 = 8 * 10^-12
```

Risultato:

```text
tempo_CPU_DMA / tempo_CPU_programmed = 8 * 10^-12
```

## Nota sulle varianti

L'esercitazione 9 usa una variante con 10 cicli di setup DMA, ottenendo `10^-11`.

`IO_DMA.pdf` usa 8 cicli, quindi il risultato diventa `8 * 10^-12`.

