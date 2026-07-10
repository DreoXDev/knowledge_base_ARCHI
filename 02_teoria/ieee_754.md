# IEEE 754

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 21-30. Affidabilita: primaria.

## Standard

IEEE 754 e' lo standard per la rappresentazione dei numeri in virgola mobile. E' non proprietario, indipendente dall'architettura del calcolatore, e specifica formati, operazioni, conversioni ed eccezioni.

## Formati principali

| Formato | Segno | Esponente | Mantissa | Totale |
|---|---:|---:|---:|---:|
| Singola precisione | 1 | 8 | 23 | 32 |
| Doppia precisione | 1 | 11 | 52 | 64 |

## Formula single precision

Per numeri normalizzati in singola precisione:

$$
X = (-1)^S \cdot (1 + 0.M) \cdot 2^{E - 127}
$$

Dove:

- `S` e' il bit di segno;
- `E` e' l'esponente memorizzato su 8 bit;
- `E - 127` e' l'esponente reale;
- `M` e' la parte frazionaria della mantissa;
- il `1` iniziale e' implicito nei numeri normalizzati.

## Esponente in eccesso 127

L'esponente e' rappresentato in eccesso 127:

$$
e = E - 127
$$

Esempi:

```text
10100011_2 = 163_10 -> 163 - 127 = 36
00100111_2 = 39_10  -> 39 - 127 = -88
```

Collegamento: [[../02_notes/02_sistemi_numerici/09_eccesso_128|rappresentazione in eccesso]].

## Bit nascosto

Nei numeri normalizzati in base 2 la mantissa e' sempre nella forma:

```text
1.xxx
```

Il primo `1` non viene memorizzato perche e' sempre presente nei numeri normalizzati. I 23 bit della mantissa rappresentano solo la parte dopo la virgola.

Esempio:

```text
-53.5_10 = -110101.1_2 = -1.101011_2 * 2^5
S = 1
E reale = 5
E memorizzato = 5 + 127 = 132 = 10000100
mantissa memorizzata = 10101100000000000000000
```

> Nota di controllo
> La slide 21 parla di "esponente con segno", ma per IEEE 754 single precision l'esponente memorizzato e' in eccesso 127, come chiarito nelle slide 24-26.

## Esempio di decodifica

Input:

```text
1 10000001 01000000000000000000000
```

Calcolo:

```text
S = 1 -> negativo
E = 10000001_2 = 129
e = 129 - 127 = 2
1.M = 1.01_2 = 1.25
X = -1.25 * 2^2 = -5
```

## Esempio di codifica

Numero:

```text
8.5_10
```

Passaggi:

```text
8.5_10 = 1000.1_2 = 1.0001_2 * 2^3
S = 0
E = 3 + 127 = 130 = 10000010
M = 00010000000000000000000
```

Risultato:

```text
0 10000010 00010000000000000000000
```

## Perdita di precisione

IEEE 754 single precision ha 23 bit di mantissa piu 1 bit implicito, quindi ha 24 bit significativi. Rappresenta esattamente tutti gli interi consecutivi solo fino a $2^{24}-1$. Dopo $2^{24}$ non tutti gli interi consecutivi sono rappresentabili.

Con 32 bit, CA2 rappresenta esattamente tutti gli interi nell'intervallo:

$$
[-2^{31}, 2^{31}-1]
$$

IEEE 754 single precision, invece, usa parte dei 32 bit per segno ed esponente. Per questo non e' ideale per rappresentare interi grandi quando serve esattezza.

> Nota di controllo
> La slide 29 indica che `16.777.217` viene approssimato a `16.777.218`. Il punto sicuro per l'esame e': `16.777.217 = 2^24 + 1` non e' rappresentabile esattamente in single precision.

## Errore assoluto ed errore relativo

Dato un numero reale $n$ e il numero effettivamente rappresentato $n'$:

$$
e_A = n - n'
$$

$$
e_R = \frac{e_A}{n} = \frac{n-n'}{n}
$$

L'ordine di grandezza dell'errore assoluto dipende dal numero di cifre significative e dall'ordine di grandezza del numero. L'errore relativo dipende dal numero di cifre significative.

