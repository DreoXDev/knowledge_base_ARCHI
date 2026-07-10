# Bit e configurazioni

Fonte: `2 - SistemiNumerici.pdf`, slide 2-6. Affidabilita: alta.

## Perche il binario

I calcolatori lavorano con sequenze di bit perche fisicamente e' piu semplice distinguere due stati elettrici, per esempio corrente presente/assente, che rappresentare direttamente dieci cifre diverse. La stessa sequenza di bit puo rappresentare un numero, un carattere, una stringa o un booleano: il significato dipende dallo standard di codifica usato.

## Unita principali

| Termine | Dimensione |
|---|---:|
| bit | unita minima, valore 0 o 1 |
| nybble | 4 bit |
| byte | 8 bit |
| halfword | 16 bit |
| word | 32 bit |
| doubleword | 64 bit |

## Configurazioni

Con $k$ bit il numero di configurazioni possibili e':

$$
2^k
$$

Esempio con 2 bit:

| a | b |
|---:|---:|
| 0 | 0 |
| 0 | 1 |
| 1 | 0 |
| 1 | 1 |

Quindi con 2 bit si ottengono $2^2 = 4$ configurazioni.

## Entita e rappresentazione

Una rappresentazione e' un modo per descrivere un'entita. Il valore sedici puo essere rappresentato come $16_{10}$ in decimale oppure come $10000_2$ in binario: le rappresentazioni cambiano, l'entita numerica resta la stessa.

## Domande probabili

- Perche i calcolatori usano il sistema binario?
- Con $k$ bit quante configurazioni diverse sono possibili?
- Qual e' la dimensione di byte, word, halfword e doubleword?
- Che differenza c'e' tra valore e rappresentazione?

