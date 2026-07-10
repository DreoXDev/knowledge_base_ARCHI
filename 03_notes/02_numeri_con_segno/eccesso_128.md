# Eccesso 128 - pratica

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 15-16. Affidabilita: esercitazione ufficiale verificata.

## Da codifica a valore

$$
valore = codifica\_unsigned - 128
$$

Esempi:

```text
00000000_ecc128 = 0 - 128 = -128
00011100_ecc128 = 28 - 128 = -100
```

## Da valore a codifica

$$
codifica\_unsigned = valore + 128
$$

Esempi:

```text
-20 -> -20 + 128 = 108 = 01101100_ecc128
20 -> 20 + 128 = 148 = 10010100_ecc128
```

Collegamento: l'esponente IEEE 754 single precision usa la stessa idea, ma con eccesso 127.

