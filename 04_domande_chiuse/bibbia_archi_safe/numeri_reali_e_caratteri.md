# Bibbia Archi safe - Numeri reali e caratteri

Fonte di validazione: `4 - NumeriDecimaliECaratteri.pdf`. Affidabilita: primaria.

Queste risposte sono sicure rispetto alla fonte ufficiale e possono essere usate per correggere o validare raccolte informali.

## Punti sicuri

- Virgola fissa: posizione della virgola implicita e uguale per tutti i numeri.
- Virgola mobile: usa segno, mantissa, base ed esponente.
- IEEE 754 single precision: 1 bit segno, 8 bit esponente, 23 bit mantissa.
- In IEEE 754 single precision l'esponente e' in eccesso 127.
- Il bit nascosto e' il primo `1` della mantissa normalizzata binaria.
- IEEE 754 single precision non rappresenta esattamente tutti gli interi consecutivi oltre `2^24`.
- ASCII standard usa 7 bit e rappresenta 128 simboli.
- ASCII esteso usa 8 bit e arriva a 256 combinazioni.
- Unicode e' uno standard per caratteri, indipendente da lingua, sistema operativo e programma.
- UTF-8 e' una codifica Unicode a lunghezza variabile compatibile con ASCII per i primi 128 caratteri.

