# Method card - Full-adder

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 5-10.

## Input

```text
a, b, CarryIn
```

## Output

```text
Sum, CarryOut
```

## Regole rapide

```text
Sum = a XOR b XOR CarryIn
CarryOut = a*b + a*CarryIn + b*CarryIn
```

## Intuizione

- `CarryOut = 1` se almeno due ingressi valgono 1.
- `Sum = 1` se il numero di ingressi a 1 e' dispari.

