# Full-adder a 1 bit

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 5-10. Affidabilita: alta; testo OCR del libro riassunto in forma operativa.

## Perche serve CarryIn

Quando si sommano parole a piu' bit, ogni bit puo' ricevere un riporto dal bit precedente.

Quindi un sommatore a 1 bit deve ricevere:

```text
a
b
CarryIn
```

e produrre:

```text
Sum
CarryOut
```

## Tabella di verita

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

## CarryOut

Il `CarryOut` vale 1 quando almeno due tra i tre ingressi valgono 1.

Formula:

```text
CarryOut = b*CarryIn + a*CarryIn + a*b
```

Il termine `a*b*CarryIn` e' ridondante perche', quando tutti e tre valgono 1, sono gia' veri anche `a*b`, `a*CarryIn` e `b*CarryIn`.

## Sum

Il bit `Sum` vale 1 quando:

- esattamente uno tra `a`, `b`, `CarryIn` vale 1;
- oppure tutti e tre valgono 1.

Formula completa:

```text
Sum =
a*b'*CarryIn' +
a'*b*CarryIn' +
a'*b'*CarryIn +
a*b*CarryIn
```

Forma compatta:

```text
Sum = a XOR b XOR CarryIn
```

## Notazione del PDF

Il PDF usa anche la notazione `R-in` e `R-out`.

Nelle note:

```text
R-in = CarryIn
R-out = CarryOut
```

