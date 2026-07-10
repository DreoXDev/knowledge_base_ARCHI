# Esercizio - Sequenza di indirizzi e valori

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 5.

## Traccia

```text
0xFFFF0000 -> 0xFFFFFFFF
0xFFFF0020 -> 0xFFFFFFFE
0xFFFF0040 -> 0xFFFFFFFD
...
```

Trovare il valore a:

```text
0xFFFF0100
```

## Soluzione

Incremento indirizzo:

```text
0x20
```

Distanza:

```text
0xFFFF0100 - 0xFFFF0000 = 0x100
```

Numero passi:

```text
0x100 / 0x20 = 8
```

Il valore diminuisce di 1 a ogni passo:

```text
0xFFFFFFFF - 8 = 0xFFFFFFF7
```

Risultato:

```text
0xFFFF0100 -> 0xFFFFFFF7
```
