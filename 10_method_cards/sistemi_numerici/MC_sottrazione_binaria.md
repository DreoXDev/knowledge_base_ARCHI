# MC - Sottrazione binaria

Fonte: `3 - NumeriConSegno.pdf`, slide 9-24.

## Quando usarla

Quando devi sottrarre due numeri in binario puro.

## Procedura

1. Allinea minuendo e sottraendo.
2. Sottrai bit di pari ordine.
3. Se devi fare $0-1$, chiedi un prestito al bit di ordine superiore.
4. Se il risultato sarebbe negativo, il binario puro non basta.

## Errori tipici

- Dimenticare che il prestito vale due unita del bit inferiore.
- Rappresentare un risultato negativo in binario puro.

## Esempio svolto

```text
11101 - 01110 = 01111
29 - 14 = 15
```

## Domande chiuse probabili

- Perche $21-52$ non e' rappresentabile in binario puro?

## Domande aperte probabili

- Spiega il borrow nella sottrazione binaria.

## Collegamenti

[[../../02_notes/02_sistemi_numerici/02_operazioni_binarie]]

