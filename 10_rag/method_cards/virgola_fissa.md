# Method card - Virgola fissa

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 20-21.

## Decimale -> fixed point binario

1. Convertire la parte intera in binario.
2. Convertire la parte frazionaria moltiplicando per 2.
3. Scrivere 1 se il risultato e' almeno 1, altrimenti 0.
4. Continuare con la sola parte frazionaria.

## Esempio

```text
23.625:
parte intera 23 = 00010111
parte frazionaria 0.625 -> 101
risultato = 00010111.10100000_2
```

## Errore di approssimazione

$$
errore = numero - approssimante
$$

```text
14.888 approssimato a 14.9
errore = -0.012
```

