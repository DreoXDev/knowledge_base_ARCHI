# MC - Eccesso 128

Fonte: `3 - NumeriConSegno.pdf`, slide 51-52.

## Quando usarla

Quando una domanda chiede la codifica in eccesso con 8 bit.

## Procedura

1. Prendi il valore $X$.
2. Calcola $X + 128$.
3. Rappresenta il risultato unsigned su 8 bit.

## Errori tipici

- Confondere Eccesso 128 con CA2.
- Dimenticare che l'intervallo $[-128,127]$ viene mappato in $[0,255]$.

## Esempio svolto

```text
X = -3
-3 + 128 = 125
125 = 0111 1101
```

## Domande chiuse probabili

- Come si rappresenta -3 in Eccesso 128?
- Qual e' l'intervallo dell'Eccesso 128?

## Domande aperte probabili

- Spiega la rappresentazione in Eccesso 128.

## Collegamenti

[[../../02_notes/02_sistemi_numerici/09_eccesso_128]]

