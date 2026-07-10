# Esercizi - Sottrazione in ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 12 e 22.

## Traccia tipo

Spiegare come la ALU puo' eseguire:

```text
a - b
```

usando un sommatore.

## Soluzione

In CA2:

```text
a - b = a + (b' + 1)
```

Quindi:

1. invertire `b`;
2. impostare `CarryIn = 1`;
3. usare il circuito di somma.

## Segnali

```text
Binvert = 1
CarryIn = 1
```

oppure:

```text
Bnegate = 1
```

