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

Visibile solo in parte nella foto: conversione da formato binario a mnemonico assembly.

[INCERTO: dalla foto `ARCHI-Q-2021_1.jpeg` si legge solo l'inizio della stringa binaria; la domanda prosegue in `ARCHI-Q-2021_2.jpeg`.]

## IMG-ARCHI-Q-2021-002

Asset: `raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_2.jpeg`.

Stato: trascritta con verifica visuale; domanda 2 risolta, domanda 3 visibile solo come traccia iniziale.

Categoria: ISA MIPS, decodifica I-type.

### Domanda 2

Convertire la seguente istruzione dal formato binario al formato mnemonico assembly:

```text
0011 0101 1010 1111 0000 0000 0001 1011
```

Opzioni visibili:

- `ori $4,$s7,5`
- [INCERTO: sembra `ori $t7,$t5,27`; verificato dal decoding, la fonte visuale e' sfocata]
- `andi $a1,$a2,12`
- `nessuna delle altre risposte e' corretta`
- `addi $s1,$s4,3`
- `non rispondo`

### Soluzione

Divisione campi I-type:

```text
001101 01101 01111 0000000000011011
```

- `opcode = 001101 = ori`
- `rs = 01101 = $t5`
- `rt = 01111 = $t7`
- `immediate = 0x001B = 27`

Risultato:

```asm
ori $t7, $t5, 27
```

Risposta corretta: l'opzione `ori $t7,$t5,27`, se la seconda opzione e' effettivamente trascritta come `$t5`. Se nell'immagine originale fosse `$s5`, allora la risposta sarebbe `nessuna delle altre risposte e' corretta`.

Riferimenti:

- [[05_method_cards/isa/encode_decode_i_type]]
- [[03_notes/isa/02_istruzioni_i_type]]

### Domanda 3

Visibile solo l'inizio:

```text
Convertire la seguente istruzione dal formato esadecimale al formato mnemonico assembly:
0xACC90018
```

La domanda prosegue in `ARCHI-Q-2021_3.jpeg`.

## IMG-ARCHI-Q-2021-003

Asset: `raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_3.jpeg`.

Stato: trascritta parzialmente; domanda 3 risolta, domanda 4 solo avviata.

Categoria: ISA MIPS, decodifica I-type, segmenti dati.

### Domanda 3

Convertire la seguente istruzione dal formato esadecimale al formato mnemonico assembly:

```text
0xACC90018
```

Opzioni visibili:

- `non rispondo`
- `nessuna delle altre risposte e' corretta`
- `sw $t0, 28($a1)`
- `sw $t0, 24($a2)`
- `sw $s0, 16($t7)`
- `sw $t8, 16($sp)`

### Soluzione

`0xACC90018` in binario:

```text
101011 00110 01001 0000000000011000
```

- `opcode = 101011 = sw`
- `rs = 00110 = $a2`
- `rt = 01001 = $t1`
- `immediate = 0x0018 = 24`

Risultato:

```asm
sw $t1, 24($a2)
```

Risposta corretta: `nessuna delle altre risposte e' corretta`, perche' l'opzione piu' vicina usa `$t0` invece di `$t1`.

Riferimenti:

- [[05_method_cards/isa/encode_decode_i_type]]
- [[03_notes/isa/04_load_store]]

### Domanda 4

Traccia visibile:

```text
Dato il seguente segmento di codice assembly, dire quale valore assume il registro $v0 alla fine della esecuzione.
Assunzione per risolvere l'esercizio: si supponga che il segmento DATA inizi all'indirizzo 0x10008000 e che il registro utilizzato per l'accesso contenga lo stesso indirizzo.

.data 0x10008000
.word 4
.word 1
.word 1
.word 1
.word 0
```

[INCERTO: la parte con il codice `.text`/istruzioni non e' visibile in questa foto; domanda da completare con la foto successiva.]
