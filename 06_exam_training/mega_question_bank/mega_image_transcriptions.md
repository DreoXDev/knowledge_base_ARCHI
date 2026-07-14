# Mega image transcriptions

Fonte: foto in `raw_assets/Mega/1 - Esami/`. Affidabilita: da verificare foto per foto.

## IMG-ARCHI-Q-2021-001

Asset: `raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_1.jpeg`.

Stato: trascritta parzialmente; domanda 1 risolta, domanda 2 solo visibile in parte.

Categoria: ISA MIPS, codifica R-type.

### Domanda 1

Convertire la seguente istruzione dal formato mnemonico assembly al formato binario:

```asm
sub $s0, $s4, $s1
```

### Soluzione

`sub` e' una istruzione R-type.

Campi:

- `op = 000000`
- `rs = $s4 = 20 = 10100`
- `rt = $s1 = 17 = 10001`
- `rd = $s0 = 16 = 10000`
- `shamt = 00000`
- `funct = sub = 100010`

Risultato:

```text
000000 10100 10001 10000 00000 100010
0000 0010 1001 0001 1000 0000 0010 0010
```

Risposta corretta: `0000 0010 1001 0001 1000 0000 0010 0010`.

Riferimenti:

- [[03_method_cards/isa/encode_r_type_instruction]]
- [[05_method_cards/isa/encode_decode_r_type]]

### Domanda 2

Visibile solo in parte nella foto: conversione da formato binario a mnemonico assembly. Da trascrivere da immagine originale o altra foto duplicata.
