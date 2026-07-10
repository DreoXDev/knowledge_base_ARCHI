# ASCII - pratica

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizio 19. Affidabilita: esercitazione ufficiale verificata.

## Metodo

Per codificare una stringa:

1. prendere ogni carattere;
2. cercare il codice ASCII;
3. scrivere la sequenza di codici in decimale o esadecimale;
4. concatenare i codici mantenendo l'ordine dei caratteri.

## Esempi

```text
"Bit"
Hex: 42 69 74
Dec: 66 105 116

"2012"
Hex: 32 30 31 32
Dec: 50 48 49 50

"x=7*(y)"
Hex: 78 3D 37 2A 28 79 29
Dec: 120 61 55 42 40 121 41
```

## Nota importante

Mai confondere il numero `2` con il carattere `'2'`: il carattere `'2'` in ASCII e' `0x32 = 50_10`.

