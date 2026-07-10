# Overflow e rappresentabilita

Fonte: `2 - SistemiNumerici.pdf`, slide 36-37. Affidabilita: alta.

## Idea centrale

La rappresentabilita dei valori dipende dal numero di cifre o bit disponibili. Nei sistemi reali il numero di bit e' limitato, quindi non tutti i risultati possibili possono essere rappresentati.

## Overflow

Si ha overflow quando il risultato di un'operazione non puo essere rappresentato con il numero di cifre o bit disponibili.

Esempio unsigned con 4 bit:

$$
2^4 = 16 \text{ valori}
$$

L'intervallo rappresentabile e':

$$
[0, 15]
$$

Se un'operazione produce 16, quel valore non e' rappresentabile con 4 bit unsigned.

## Tabella

| n bit | valori rappresentabili $2^n$ | massimo valore unsigned $2^n-1$ |
|---:|---:|---:|
| 1 | 2 | 1 |
| 2 | 4 | 3 |
| 3 | 8 | 7 |
| 4 | 16 | 15 |
| 5 | 32 | 31 |
| 6 | 64 | 63 |

## Risposta breve da esame

L'overflow e' l'impossibilita di rappresentare il risultato di un'operazione con il numero di bit disponibili. Per esempio, con 4 bit unsigned si rappresentano solo i valori da 0 a 15; se il risultato e' 16, servirebbe un bit in piu e quindi si verifica overflow.

