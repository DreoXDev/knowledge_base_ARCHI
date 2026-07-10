# Sequenze di indirizzi e valori in memoria

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 5. Affidabilita: alta.

## Pattern dell'esercitazione

Indirizzi:

```text
0xFFFF0000
0xFFFF0020
0xFFFF0040
...
```

Ogni riga aumenta di:

```text
0x20
```

Valori:

```text
0xFFFFFFFF
0xFFFFFFFE
0xFFFFFFFD
...
```

Ogni riga diminuisce di:

```text
1
```

## Esempio

Per arrivare da:

```text
0xFFFF0000
```

a:

```text
0xFFFF0100
```

si fanno:

```text
0x0100 / 0x20 = 0x8 = 8 passi
```

Il valore iniziale:

```text
0xFFFFFFFF
```

diminuisce di 8:

```text
0xFFFFFFFF - 8 = 0xFFFFFFF7
```

Risultato:

```text
indirizzo 0xFFFF0100 -> valore 0xFFFFFFF7
```
