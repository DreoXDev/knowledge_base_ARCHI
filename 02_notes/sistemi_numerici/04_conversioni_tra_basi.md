# Conversioni tra basi

Fonte: `2 - SistemiNumerici.pdf`, slide 25-35. Affidabilita: alta.

## Da base r a base 10

Procedura: espandere il numero usando i pesi delle posizioni.

$$
N_r = d_{n-1}r^{n-1} + \ldots + d_0r^0 = M_{10}
$$

Esempi ricalcolati:

$$
1010_2 = 1\cdot2^3 + 0\cdot2^2 + 1\cdot2^1 + 0\cdot2^0 = 10_{10}
$$

$$
26_8 = 2\cdot8^1 + 6\cdot8^0 = 22_{10}
$$

$$
431_5 = 4\cdot5^2 + 3\cdot5^1 + 1\cdot5^0 = 116_{10}
$$

## Da base 10 a base r

Procedura:

1. Dividere il valore $N$ per la base $r$.
2. Continuare fino a ottenere quoziente 0.
3. Leggere i resti dal basso verso l'alto.

Esempi:

$$
12_{10} = 1100_2
$$

Resti: 0, 0, 1, 1; letti dal basso: `1100`.

$$
120_{10} = 170_8
$$

Resti: 0, 7, 1; letti dal basso: `170`.

$$
1253_{10} = 4E5_{16}
$$

Resti: 5, 14, 4; $14_{10}=E_{16}$; letti dal basso: `4E5`.

## Binario ed esadecimale

Da binario a esadecimale:

1. Raggruppare i bit in gruppi da 4 partendo dai meno significativi.
2. Convertire ogni gruppo nella cifra hex corrispondente.

$$
0111\ 1111\ 0001\ 1010_2 = 7F1A_{16}
$$

Da esadecimale a binario:

1. Sostituire ogni cifra hex con 4 bit.

$$
AB2_{16} = 1010\ 1011\ 0010_2
$$

> Nota di controllo
> Nella slide 33 l'estrazione testuale associa `B` a `1110`, ma il valore corretto e' $B_{16}=11_{10}=1011_2$. La soluzione ricalcolata e' quindi `1010 1011 0010`.

## Ottale e binario

Da ottale a binario:

1. Sostituire ogni cifra ottale con 3 bit.

$$
516_8 = 101\ 001\ 110_2
$$

Da base $p$ a base $q$:

1. Convertire da base $p$ a base 10.
2. Convertire da base 10 a base $q$.

Quando le basi sono 2, 8 e 16 conviene spesso passare dal binario.

## Esercizi slide 35

### 1. $101011_2 = ?_8$

Raggruppo da destra a gruppi di 3 bit:

$$
101011_2 = 101\ 011_2 = 53_8
$$

### 2. $5371_8 = ?_2$

Sostituisco ogni cifra ottale con 3 bit:

$$
5_8=101_2,\quad 3_8=011_2,\quad 7_8=111_2,\quad 1_8=001_2
$$

$$
5371_8 = 101011111001_2
$$

### 3. $742_8 = ?_{16}$

Prima passo da ottale a binario:

$$
742_8 = 111\ 100\ 010_2
$$

Poi raggruppo da destra a gruppi di 4:

$$
111100010_2 = 0001\ 1110\ 0010_2 = 1E2_{16}
$$

Quindi:

$$
742_8 = 1E2_{16}
$$

