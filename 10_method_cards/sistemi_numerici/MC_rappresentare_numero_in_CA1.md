# MC - Rappresentare un numero in CA1

Fonte: `3 - NumeriConSegno.pdf`, slide 28-30.

## Quando usarla

Quando devi rappresentare un numero con complemento a 1.

## Procedura

1. Se il numero e' positivo, scrivilo in binario.
2. Se il numero e' negativo, scrivi il modulo in binario.
3. Complementa tutti i bit.

## Errori tipici

- Aggiungere 1: quello e' CA2, non CA1.
- Dimenticare il doppio zero.

## Esempio svolto

```text
+3 su 4 bit = 0011
-3 in CA1 = 1100
```

## Domande chiuse probabili

- CA1 ha zero unico?
- Qual e' il complemento di 1001?

## Domande aperte probabili

- Spiega la differenza tra CA1 e CA2.

## Collegamenti

[[../../02_notes/02_sistemi_numerici/05_complemento_a_1]]

