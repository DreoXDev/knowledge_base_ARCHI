# Virgola mobile

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 13-22. Affidabilita: primaria.

## Motivazione

La virgola mobile serve a rappresentare in modo piu flessibile numeri molto piccoli o molto grandi. Invece di fissare una posizione unica della virgola, il numero viene espresso con una mantissa e un esponente, come nella notazione scientifica.

## Forma generale

$$
N = \pm M \cdot B^{\pm E}
$$

Per numeri con segno:

$$
X = (-1)^S \cdot M \cdot B^E
$$

| Campo | Significato |
|---|---|
| `S` | segno |
| `M` | mantissa o significante |
| `B` | base |
| `E` | esponente |

## Accuratezza e intervallo

- Piu bit per la mantissa -> maggiore accuratezza.
- Piu bit per l'esponente -> maggiore intervallo rappresentabile.
- A parita di cifre, la virgola mobile estende l'intervallo rappresentabile rispetto alla virgola fissa.

## Normalizzazione

Un numero floating point puo essere scritto in molte forme. La forma normalizzata sceglie una forma standard.

Esempio in base 10:

```text
363.4 * 10^34
36.34 * 10^35
3.634 * 10^36   <- normalizzata
```

In base 2 la forma normalizzata e':

```text
1.xxx * 2^yy
```

Nei numeri binari normalizzati il primo bit della mantissa e' sempre 1. Questo permette a IEEE 754 di non memorizzarlo esplicitamente: e' il [[ieee_754#Bit nascosto|bit nascosto]].

