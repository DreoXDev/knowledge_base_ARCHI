# Method card - Conversioni tra basi

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 1-4, 12-14.

## Hex -> Binario

Ogni cifra esadecimale corrisponde a 4 bit.

```text
0x52 = 0101 0010_2
```

## Binario -> Hex

Raggruppare da destra in gruppi da 4 bit. Aggiungere zeri a sinistra se necessario.

```text
110011101111011_2 = 0110 0111 0111 1011_2 = 677B_16
```

## Binario -> Ottale

Raggruppare da destra in gruppi da 3 bit.

```text
110011101111011_2 = 110 011 101 111 011_2 = 63573_8
```

## Decimale -> Base r

Divisioni successive per $r$. Leggere i resti dall'ultimo al primo.

```text
98_10 = 62_16
```

## Base r -> Decimale

Somma pesata:

$$
N = \sum d_i r^i
$$

## Somme in esadecimale

Sommare cifra per cifra da destra. Se il risultato e' almeno 16, scrivere il resto modulo 16 e propagare il riporto.

