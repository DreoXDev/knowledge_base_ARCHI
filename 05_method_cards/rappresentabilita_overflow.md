# Method card - Rappresentabilita e overflow

Fonte: `2 - SistemiNumerici.pdf`, slide 36-37. Affidabilita: alta.

## Quando usarla

Quando una domanda chiede quanti valori si possono rappresentare con $n$ bit, qual e' il massimo unsigned o quando si verifica overflow.

## Regole

Con $n$ bit:

$$
\text{valori rappresentabili} = 2^n
$$

Intervallo unsigned:

$$
[0, 2^n-1]
$$

Massimo valore unsigned:

$$
2^n-1
$$

## Overflow

Si ha overflow quando il risultato non rientra nell'intervallo rappresentabile.

## Esempi

- 3 bit unsigned: $2^3=8$ valori, intervallo $[0,7]$.
- 4 bit unsigned: $2^4=16$ valori, intervallo $[0,15]$.
- 6 bit unsigned: $2^6=64$ valori, intervallo $[0,63]$.

Se con 4 bit unsigned ottengo 16, il risultato non e' rappresentabile: overflow.

