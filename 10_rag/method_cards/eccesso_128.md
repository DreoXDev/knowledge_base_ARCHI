# Method card - Eccesso 128

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 15-16.

## Codifica -> valore

$$
valore = codifica\_unsigned - 128
$$

## Valore -> codifica

$$
codifica\_unsigned = valore + 128
$$

## Esempi

```text
00000000_ecc128 = -128
00011100_ecc128 = 28 - 128 = -100
-20 -> 108 = 01101100_ecc128
20 -> 148 = 10010100_ecc128
```

