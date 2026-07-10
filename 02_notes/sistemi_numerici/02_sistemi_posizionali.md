# Sistemi numerici posizionali

Fonte: `2 - SistemiNumerici.pdf`, slide 7-11. Affidabilita: alta.

## Definizione

Un sistema numerico e' posizionale quando il valore di una cifra dipende dalla posizione che occupa nel numero. Nel sistema decimale, per esempio, `12` e `21` contengono le stesse cifre ma rappresentano valori diversi.

Un sistema non posizionale e' il sistema romano: `X` vale 10 indipendentemente dalla posizione.

## Formula generale

Un numero in base $r$ si puo scrivere come:

$$
N = d_{n-1}d_{n-2}\ldots d_1d_0,d_{-1}\ldots d_{-m}
$$

Il valore corrispondente e':

$$
N = d_{n-1}r^{n-1} + \ldots + d_0r^0 + d_{-1}r^{-1} + \ldots + d_{-m}r^{-m}
$$

oppure:

$$
N = \sum_{i=-m}^{n-1} d_i r^i
$$

Dove:

- $d_i$ e' la cifra;
- $r$ e' la base o radice;
- $n$ e' il numero di cifre della parte intera;
- $m$ e' il numero di cifre della parte frazionaria.

## Esempio decimale

$$
123,45 = 1\cdot10^2 + 2\cdot10^1 + 3\cdot10^0 + 4\cdot10^{-1} + 5\cdot10^{-2}
$$

## Risposta breve da esame

Un sistema numerico posizionale e' un sistema in cui ogni cifra contribuisce al valore complessivo in base alla propria posizione. Ogni posizione ha un peso pari a una potenza della base $r$. Per questo, in decimale, `12` e `21` hanno valori diversi pur usando le stesse cifre.

