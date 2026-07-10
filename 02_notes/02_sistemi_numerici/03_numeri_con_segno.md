# Numeri con segno

Fonte: `3 - NumeriConSegno.pdf`, slide 25. Affidabilita: alta.

Il binario puro consente di rappresentare solo numeri non negativi. Per rappresentare numeri negativi servono convenzioni di codifica.

Le rappresentazioni introdotte dal corso sono:

- [[04_modulo_e_segno|Modulo e Segno]] (MS)
- [[05_complemento_a_1|Complemento a 1]] (CA1)
- [[06_complemento_a_2|Complemento a 2]] (CA2)
- [[09_eccesso_128|Eccesso 2^(n-1) / Eccesso 128]]

## Confronto rapido

| Codifica | Idea | Zero unico? | Intervallo con n bit | Priorita esame |
|---|---|---:|---|---|
| Modulo e Segno | MSB = segno, resto = modulo | No | $[-(2^{n-1}-1), +(2^{n-1}-1)]$ | Medio |
| CA1 | negativi = complemento bit a bit del modulo | No | $[-(2^{n-1}-1), +(2^{n-1}-1)]$ | Medio |
| CA2 | negativi = CA1 + 1 | Si | $[-2^{n-1}, +(2^{n-1}-1)]$ | Alto |
| Eccesso $2^{n-1}$ | valore codificato = $X + 2^{n-1}$ | Si | $[-2^{n-1}, +(2^{n-1}-1)]$ | Medio |

## Idea da ricordare

CA2 e' la rappresentazione piu importante per esercizi su aritmetica, overflow, conversione da bit a decimale ed estensione del segno.

