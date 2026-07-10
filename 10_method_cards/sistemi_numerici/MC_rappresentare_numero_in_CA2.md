# MC - Rappresentare un numero in CA2

Fonte: `3 - NumeriConSegno.pdf`, slide 31-36.

## Quando usarla

Quando devi codificare un intero positivo o negativo in Complemento a 2.

## Procedura

1. Se il numero e' positivo, rappresentalo in binario puro.
2. Se il numero e' negativo, rappresenta il modulo.
3. Complementa tutti i bit.
4. Somma 1.
5. Verifica l'intervallo $[-2^{n-1},2^{n-1}-1]$.

## Errori tipici

- Applicare CA2 a un positivo.
- Dimenticare il +1 dopo CA1.
- Usare un numero di bit insufficiente.

## Esempio svolto

```text
+7 su 4 bit = 0111
CA1 = 1000
CA1 + 1 = 1001
-7 in CA2 = 1001
```

## Domande chiuse probabili

- Come si rappresenta -7 in CA2 su 4 bit?
- CA2 ha zero unico?

## Domande aperte probabili

- Spiega il Complemento a 2.

## Collegamenti

[[../../02_notes/02_sistemi_numerici/06_complemento_a_2]]

