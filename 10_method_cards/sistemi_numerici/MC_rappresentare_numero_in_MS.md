# MC - Rappresentare un numero in Modulo e Segno

Fonte: `3 - NumeriConSegno.pdf`, slide 26-27.

## Quando usarla

Quando una domanda chiede una rappresentazione con MSB di segno e modulo separato.

## Procedura

1. Scegli il numero di bit $n$.
2. Usa il MSB per il segno: 0 positivo, 1 negativo.
3. Rappresenta il modulo nei restanti $n-1$ bit.
4. Verifica che il modulo sia rappresentabile.

## Errori tipici

- Dimenticare che MS ha due zeri.
- Usare tutti gli $n$ bit per il modulo.

## Esempio svolto

```text
-4 su 8 bit in MS = 10000100
```

## Domande chiuse probabili

- Qual e' l'intervallo MS con $n$ bit?
- In MS esistono due zeri?

## Domande aperte probabili

- Spiega la rappresentazione Modulo e Segno.

## Collegamenti

[[../../02_notes/02_sistemi_numerici/04_modulo_e_segno]]

