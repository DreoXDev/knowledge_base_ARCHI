# MC - Conversioni in virgola fissa

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 9-11.

## Quando usarla

Quando devi convertire numeri con parte frazionaria tra base 2 e base 10.

## Caso A: binario frazionario -> decimale

Regola:

- parte intera: potenze positive o nulle di 2;
- parte frazionaria: potenze negative di 2.

Esempio:

$$
101.01_2 = 1\cdot2^2 + 0\cdot2^1 + 1\cdot2^0 + 0\cdot2^{-1} + 1\cdot2^{-2}
$$

$$
= 4 + 0 + 1 + 0 + 0.25 = 5.25_{10}
$$

## Caso B: decimale frazionario -> binario

Procedura:

1. Converti la parte intera in binario.
2. Prendi la parte frazionaria.
3. Moltiplica la parte frazionaria per 2.
4. Prendi la parte intera del risultato come bit.
5. Continua con la nuova parte frazionaria.
6. Fermati quando la frazione diventa 0 o quando finiscono i bit disponibili.

Esempio:

```text
9.6234_10
parte intera: 9 -> 1001_2

0.6234 * 2 = 1.2468 -> bit 1
0.2468 * 2 = 0.4936 -> bit 0
0.4936 * 2 = 0.9872 -> bit 0
0.9872 * 2 = 1.9744 -> bit 1
```

## Errori tipici

- Usare potenze positive anche dopo la virgola.
- Pensare che ogni frazione decimale termini in binario.
- Ignorare l'errore di approssimazione quando i bit disponibili finiscono.

## Domande chiuse probabili

- La posizione della virgola in fixed point e' esplicita o implicita?
- Cosa succede se la parte frazionaria non termina nei bit disponibili?

## Domande aperte probabili

- Spiega la conversione di un numero decimale frazionario in binario.

## Collegamenti

[[../02_teoria/virgola_fissa]]

