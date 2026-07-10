# Modulo e Segno

Fonte: `3 - NumeriConSegno.pdf`, slide 26-27, 38-40. Affidabilita: alta.

## Rappresentazione

Con $n$ bit totali:

- 1 bit, il MSB, rappresenta il segno;
- gli altri $n-1$ bit rappresentano il modulo, cioe il valore assoluto;
- MSB = 0 indica numero positivo;
- MSB = 1 indica numero negativo.

Intervallo:

$$
[-(2^{n-1}-1), +(2^{n-1}-1)]
$$

Esempio con 4 bit:

```text
+0 = 0000
-0 = 1000
```

In MS lo zero ha doppia rappresentazione.

Esempio su 8 bit:

```text
-4_10 = 10000100_2
```

## Somma in MS

Se i bit di segno sono uguali:

- il segno del risultato resta lo stesso;
- si sommano i moduli;
- si controlla eventuale overflow.

Se i bit di segno sono diversi:

- si confrontano i moduli;
- si sottrae modulo minore da modulo maggiore;
- il segno e' quello dell'operando con modulo maggiore.

## Sottrazione in MS

Se i bit di segno sono uguali:

- si confrontano i moduli;
- il risultato ha il segno dell'operando con modulo maggiore;
- il modulo e' la differenza tra i moduli.

Se i bit di segno sono diversi:

- si sommano i moduli;
- il segno e' quello del minuendo;
- si controlla eventuale overflow.

## Overflow in MS

In MS puo esserci overflow solo quando:

- si sommano due operandi con segno concorde;
- si sottraggono due operandi con segno discorde.

## Errori tipici

- Dimenticare il doppio zero.
- Sommare sempre i moduli senza guardare i segni.
- Confondere il bit di segno con una potenza negativa.

