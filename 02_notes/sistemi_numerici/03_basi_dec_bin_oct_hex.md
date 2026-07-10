# Basi decimale, binaria, ottale, esadecimale

Fonte: `2 - SistemiNumerici.pdf`, slide 10-23. Affidabilita: alta.

## Sistema decimale

- Base: $r = 10$
- Cifre: $0,1,\ldots,9$
- Se la base non e' indicata, si assume base 10.
- Se la base e' diversa, viene indicata come pedice della cifra di peso piu basso.

Esempio:

$$
123,45 = 1\cdot10^2 + 2\cdot10^1 + 3\cdot10^0 + 4\cdot10^{-1} + 5\cdot10^{-2}
$$

## Sistema binario

- Base: $r = 2$
- Cifre: $0,1$
- Una cifra binaria e' un bit.
- Con $n$ bit si ottengono $2^n$ codifiche.
- Intervallo unsigned rappresentabile con $n$ bit:

$$
[0, 2^n - 1]_{10}
$$

Esempio:

$$
101_2 = 1\cdot2^2 + 0\cdot2^1 + 1\cdot2^0 = 5_{10}
$$

## MSB e LSB

In un byte, cioe una sequenza di 8 bit:

- MSB, Most Significant Bit: bit piu a sinistra;
- LSB, Least Significant Bit: bit piu a destra.

## Sistema ottale

- Base: $r = 8$
- Cifre: $0,1,\ldots,7$

Esempio:

$$
127_8 = 1\cdot8^2 + 2\cdot8^1 + 7\cdot8^0 = 87_{10}
$$

## Sistema esadecimale

- Base: $r = 16$
- Cifre: $0,1,\ldots,9,A,B,C,D,E,F$
- Notazioni comuni: pedice $16$, pedice $H$, prefisso `0x`.
- Abbreviazioni comuni: hex, esa.

| Hex | Decimale | Binario |
|---:|---:|---:|
| A | 10 | 1010 |
| B | 11 | 1011 |
| C | 12 | 1100 |
| D | 13 | 1101 |
| E | 14 | 1110 |
| F | 15 | 1111 |

> Nota di controllo
> La slide 17 mostra la corrispondenza tra A-F, decimale e binario; nell'estrazione testuale alcuni apici/pedici risultano schiacciati. La tabella qui sopra e' stata ricalcolata.

## Perche l'esadecimale e' importante

L'esadecimale e' piu compatto del binario e piu leggibile per sequenze lunghe. E' usato spesso per:

- indirizzi di memoria;
- codice macchina e assembly;
- colori in grafica, per esempio `#RRGGBB`.

Esempio MIPS dalle slide:

```text
001000 00000 01000 0000 0000 0000 0101
opcode: 001000 -> addi
registro sorgente: 00000 -> $zero
registro destinazione: 01000 -> $t0
immediato: 0000 0000 0000 0101 -> 5
codice hex: 0x20080005
assembly: addi $t0, $zero, 5
```

Collegamenti futuri:

- `02_notes/mips/`
- `05_method_cards/decodifica_istruzione_mips.md`

