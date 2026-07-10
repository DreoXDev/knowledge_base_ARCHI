# Cache - calcolo della dimensione in bit

Fonte: `Esercitazione10-Cache.pdf`.

## Dimensione dati

La dimensione dati della cache include solo i dati memorizzati.

Esempio:

```text
16 KiB di dati
```

## Dimensione reale della cache

La dimensione reale deve includere anche:

- dati;
- tag;
- valid bit;
- eventuali altri bit di controllo, se richiesti.

## Formula direct-mapped

Per una cache direct-mapped:

```text
dimensione_totale_bit =
numero_blocchi * (bit_dati_per_blocco + tag_bits + valid_bits)
```

dove di solito:

```text
valid_bits = 1
```

## Attenzione

Se la traccia chiede "quanti bit sono necessari per la cache", non basta riportare la dimensione dati.

Bisogna aggiungere tag e valid bit.

## KiB e Kbyte

Nel materiale ufficiale:

```text
1 Kbyte = 1000 byte
1 KiB = 1024 byte = 2^10 byte
```

Negli esercizi con cache da `64 KiB` o `16 KiB`, usare `KiB` come potenza di 2.
