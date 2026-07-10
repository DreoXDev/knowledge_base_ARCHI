# Method card - Conversione da base r a decimale

Fonte: `2 - SistemiNumerici.pdf`, slide 25. Affidabilita: alta.

## Quando usarla

Quando un numero e' scritto in una base qualsiasi $r$ e bisogna trovare il valore in base 10.

## Formula

$$
N_r = d_{n-1}r^{n-1} + \ldots + d_0r^0 = M_{10}
$$

## Procedura

1. Scrivi le cifre del numero.
2. Associa a ogni cifra il peso $r^i$.
3. Moltiplica cifra per peso.
4. Somma tutti i contributi.

## Esempio

$$
431_5 = 4\cdot5^2 + 3\cdot5^1 + 1\cdot5^0 = 100 + 15 + 1 = 116_{10}
$$

## Errori tipici

- Usare la base 10 al posto della base indicata.
- Dimenticare che la cifra piu a destra ha peso $r^0$.
- Usare cifre non ammesse per la base.

## Mini-esercizi

- Converti $1010_2$ in decimale.
- Converti $26_8$ in decimale.
- Converti $A1_{16}$ in decimale.

