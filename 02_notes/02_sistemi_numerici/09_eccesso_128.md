# Eccesso 2^(n-1) ed Eccesso 128

Fonte: `3 - NumeriConSegno.pdf`, slide 51-52. Affidabilita: alta.

## Rappresentazione in eccesso

Nella rappresentazione in Eccesso $2^{n-1}$, un numero $X$ e' rappresentato come:

$$
X + 2^{n-1}
$$

Con $n$ bit l'intervallo e' asimmetrico come in CA2:

$$
[-2^{n-1}, +(2^{n-1}-1)]
$$

Lo zero ha rappresentazione unica.

Regola pratica: i numeri in Eccesso $2^{n-1}$ si ottengono da quelli in CA2 complementando il bit piu significativo.

## Eccesso 128

Con 8 bit:

$$
X + 128
$$

Esempi:

```text
X = 5
5 + 128 = 133
133 = 1000 0101

X = -3
-3 + 128 = 125
125 = 0111 1101
```

In Eccesso 128 i numeri da $[-128,127]$ si mappano su $[0,255]$.

## Convenzione del bit piu significativo

In Eccesso 128 la convenzione del bit piu significativo e' opposta rispetto a CA2:

- 0 per numeri negativi;
- 1 per numeri non negativi.

## Errori tipici

- Confondere Eccesso 128 con CA2.
- Dimenticare che il mapping e' $X + 128$.
- Interpretare il MSB come in CA2.

