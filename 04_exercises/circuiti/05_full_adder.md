# Esercizi - Full-adder

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 5-10.

## Obiettivo

Saper ricavare `Sum` e `CarryOut` dati `a`, `b`, `CarryIn`.

## Tabella

| a | b | CarryIn | CarryOut | Sum |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

## Formula CarryOut

```text
CarryOut = a*b + a*CarryIn + b*CarryIn
```

## Formula Sum

```text
Sum = a XOR b XOR CarryIn
```

## Metodo rapido

- `Sum` = parita' dispari dei tre ingressi;
- `CarryOut` = 1 se almeno due ingressi valgono 1.

