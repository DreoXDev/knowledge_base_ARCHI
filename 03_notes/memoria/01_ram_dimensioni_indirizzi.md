# RAM: dimensione, altezza e bit di indirizzo

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 1. Affidabilita: alta, con formula della slide normalizzata.

## Concetti

Una memoria puo' essere vista come una tabella:

```text
altezza = numero di parole/celle indirizzabili
larghezza = dimensione di una parola
capacita totale = altezza * dimensione parola
```

## Formula generale

```text
numero_parole = capacita_totale / dimensione_parola
```

Se:

```text
numero_parole = 2^n
```

allora servono:

```text
n bit di indirizzo
```

per indirizzare ciascuna parola.

## Esempio esercitazione 1

RAM:

```text
4096 Kbit
```

Parola:

```text
4 byte = 32 bit = 2^5 bit
```

Conversione:

```text
4096 Kbit = 4096 * 1024 bit = 2^12 * 2^10 bit = 2^22 bit
```

Numero parole:

```text
2^22 / 2^5 = 2^17 parole
```

Bit di indirizzo:

```text
17 bit
```

## Nota sulla formula nelle slide

La slide scrive una formula equivalente ma ambigua:

```text
2^22 / 4*8 bit
```

Nella KB scrivere sempre:

```text
2^22 / (4*8) = 2^22 / 2^5 = 2^17
```

per evitare errori di precedenza tra divisione e moltiplicazione.
