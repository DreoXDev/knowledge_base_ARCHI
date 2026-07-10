# Cheatsheet - Sistemi numerici

Fonte: `2 - SistemiNumerici.pdf` e `3 - NumeriConSegno.pdf`. Affidabilita: alta.

## Numeri con segno

### Modulo e Segno

- MSB = segno.
- 0 positivo, 1 negativo.
- Intervallo: $[-(2^{n-1}-1), +(2^{n-1}-1)]$.
- Doppio zero.

### CA1

- Positivi invariati.
- Negativi = complemento bit a bit del modulo.
- Doppio zero.

### CA2

- Positivi invariati.
- Negativi = CA1 + 1.
- Intervallo: $[-2^{n-1}, +(2^{n-1}-1)]$.
- Zero unico.
- Carry finale oltre MSB si scarta.
- Overflow: segni uguali in input, segno diverso in output.

### Eccesso 128

- Rappresentazione = $X + 128$.
- Intervallo: $[-128,127] \to [0,255]$.
- In Eccesso 128, MSB 0 indica negativi e MSB 1 indica non negativi.

