# MC - Overflow in CA2

Fonte: `3 - NumeriConSegno.pdf`, slide 41-44.

## Quando usarla

Quando devi decidere se una somma o sottrazione in CA2 produce overflow.

## Procedura

1. Rappresenta gli operandi con lo stesso numero di bit.
2. Somma tutti i bit, incluso il segno.
3. Scarta eventuale carry oltre il MSB.
4. Controlla i segni:
   - segni discordi in input: nessun overflow;
   - segni concordi in input e segno risultato diverso: overflow.

## Errori tipici

- Pensare che il carry finale sia sempre overflow.
- Non controllare il segno del risultato.

## Esempio svolto

Con 4 bit:

```text
0111 (+7) + 0001 (+1) = 1000
```

Il risultato ha segno negativo, ma gli operandi erano entrambi positivi: overflow.

## Domande chiuse probabili

- Quando c'e' overflow nella somma CA2?
- Cosa si fa del carry oltre MSB?

## Domande aperte probabili

- Spiega come si riconosce overflow in CA2.

## Collegamenti

[[../../02_notes/02_sistemi_numerici/07_overflow_e_rappresentabilita]]

