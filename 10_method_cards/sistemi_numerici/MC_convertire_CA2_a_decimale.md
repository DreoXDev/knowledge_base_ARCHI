# MC - Convertire CA2 a decimale

Fonte: `3 - NumeriConSegno.pdf`, slide 37.

## Quando usarla

Quando hai una sequenza di bit in CA2 e devi interpretarla come intero decimale.

## Procedura

1. Guarda il MSB.
2. Se MSB = 0, converti come binario puro.
3. Se MSB = 1, applica CA2 alla sequenza.
4. Converti il risultato come binario puro.
5. Aggiungi il segno meno.

## Errori tipici

- Convertire un negativo CA2 come unsigned.
- Dimenticare il segno meno dopo la conversione.

## Esempio svolto

```text
1001 su 4 bit:
MSB = 1, quindi negativo
CA2(1001) = 0111
0111 = 7
1001_CA2 = -7
```

## Domande chiuse probabili

- Quanto vale 1111 in CA2 su 4 bit?
- Quanto vale 1000 in CA2 su 4 bit?

## Domande aperte probabili

- Descrivi la conversione da CA2 a decimale.

## Collegamenti

[[../../02_notes/02_sistemi_numerici/06_complemento_a_2]]

