# Virgola fissa

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 3-12. Affidabilita: primaria.

## Definizione

La rappresentazione in virgola fissa usa un numero fisso di bit per la parte intera e un numero fisso di bit per la parte frazionaria. La posizione della virgola e' implicita ed e' uguale per tutti i numeri.

## Campi

| Caso | Bit segno | Bit parte intera | Bit parte frazionaria |
|---|---:|---:|---:|
| Unsigned fixed point | 0 | `I` | `D = N - I` |
| Signed fixed point | 1 | `I` | `D = N - (I + 1)` |

Dove:

- `N`: bit totali;
- `I`: bit per la parte intera;
- `D`: bit per la parte frazionaria.

## Trade-off

- Piu bit alla parte intera -> maggiore intervallo rappresentabile.
- Piu bit alla parte frazionaria -> maggiore precisione.
- La scelta dipende dalle necessita applicative.

Esempio con 8 bit signed:

- 1 bit segno, 3 bit interi, 4 bit frazionari: piu precisione frazionaria;
- 1 bit segno, 5 bit interi, 2 bit frazionari: maggiore intervallo intero.

## Conversione binario frazionario -> decimale

$$
101.01_2 = 1\cdot2^2 + 0\cdot2^1 + 1\cdot2^0 + 0\cdot2^{-1} + 1\cdot2^{-2}
$$

$$
= 5.25_{10}
$$

## Conversione decimale frazionario -> binario

Procedura:

1. Convertire la parte intera in binario.
2. Prendere la parte frazionaria.
3. Moltiplicare ripetutamente per 2.
4. A ogni passo prendere la parte intera del risultato come bit successivo.
5. Fermarsi quando la parte frazionaria diventa 0 oppure quando finiscono i bit disponibili.

## Svantaggi

La virgola fissa e' rigida: i bit assegnati a parte intera e parte frazionaria sono decisi a priori. Se assegno molti bit alla parte intera riduco la precisione frazionaria; se assegno molti bit alla parte frazionaria riduco l'intervallo dei valori rappresentabili. Inoltre, numeri molto grandi o molto piccoli possono richiedere molti zeri, sprecando bit.

## Domanda aperta possibile

### Perche la rappresentazione in virgola fissa puo essere inefficiente?

Risposta breve: la virgola fissa assegna rigidamente un certo numero di bit alla parte intera e alla parte frazionaria. Questo rende semplice la rappresentazione, ma limita la flessibilita: molti bit per la parte intera riducono la precisione frazionaria, mentre molti bit per la parte frazionaria riducono l'intervallo. Numeri molto grandi o molto piccoli possono inoltre sprecare bit per rappresentare zeri.

