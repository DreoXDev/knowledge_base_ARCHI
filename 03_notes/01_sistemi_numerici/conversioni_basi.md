# Conversioni tra basi

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 1-4, 12-14. Affidabilita: esercitazione ufficiale verificata.

## Regole operative

- Hex -> binario: ogni cifra esadecimale corrisponde a 4 bit.
- Binario -> hex: raggruppare da destra in gruppi da 4 bit; aggiungere zeri a sinistra se necessario.
- Binario -> ottale: raggruppare da destra in gruppi da 3 bit.
- Decimale -> base $r$: divisioni successive per $r$, leggendo i resti dall'ultimo al primo.
- Base $r$ -> decimale: somma pesata delle cifre.

$$
N = \sum d_i r^i
$$

## Esempi verificati

```text
0x52 = 0101 0010_2
98_10 = 62_16 = 0x62
110011101111011_2 = 63573_8 = 677B_16
0x71A9 = 0111 0001 1010 1001_2 = 70651_8
736_8 = 111 011 110_2 = 1DE_16
```

## Somme in esadecimale

Somma cifra per cifra da destra. Se il risultato e' almeno 16, scrivere `risultato mod 16` e propagare il riporto.

```text
0xA789 + 0x987 = 0xB110
```

## Nota di controllo

Nell'esercizio 14 il testo chiede `122_8 = ?_5`, mentre la soluzione finale mostra probabilmente `123_8`. La conversione corretta verificata e':

```text
122_8 = 82_10 = 312_5
```

