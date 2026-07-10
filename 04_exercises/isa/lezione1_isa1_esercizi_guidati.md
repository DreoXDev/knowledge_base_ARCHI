# Lezione 1 ISA1 - Esercizi guidati

Fonte: `Lezione1-ISA1-2025.pdf`, slide 17-24. Affidabilita: alta.

## Esercizio 1 - codifica `sub`

### Testo

Calcolare la differenza tra i contenuti del registro 8 e del registro 9 e mettere il risultato nel registro 10. Specificare rappresentazione binaria ed esadecimale dell'istruzione.

### Soluzione

```asm
sub $10, $8, $9
```

Campi:

```text
op     rs    rt    rd    shamt funct
000000 01000 01001 01010 00000 100010
```

Binario:

```text
00000001000010010101000000100010
```

Esadecimale:

```text
0x01095022
```

### Spiegazione

- `sub rd, rs, rt`.
- `rd = 10`, `rs = 8`, `rt = 9`.
- `op = 0` per R-type.
- `funct = 34_10 = 100010_2`.
- `shamt = 0`.

## Esercizio 2 - da campi a istruzione

### Testo

```text
Opcode = 0x0
rs = 0xD
rt = 0xE
rd = 0xF
shamt = 0x0
funct = 0x20
```

Indicare l'istruzione corrispondente e rappresentarla in binario ed esadecimale.

### Soluzione

Conversioni:

```text
rs = 13 = 01101
rt = 14 = 01110
rd = 15 = 01111
funct = 0x20 = 32 = 100000
```

Codifica:

```text
000000 01101 01110 01111 00000 100000
```

Assembly:

```asm
add $15, $13, $14
```

Esadecimale:

```text
0x01AE7820
```

## Esercizio 3 - da esadecimale ad assembly

### Testo

```text
0x0232502A
```

### Soluzione

Binario:

```text
0000 0010 0011 0010 0101 0000 0010 1010
```

Campi:

```text
000000 10001 10010 01010 00000 101010
```

Interpretazione:

```text
op = 000000 -> R-type
rs = 10001 = 17
rt = 10010 = 18
rd = 01010 = 10
shamt = 00000
funct = 101010 -> slt
```

Assembly:

```asm
slt $10, $17, $18
```

## Esercizio 4 - sequenze `add`

### Testo

Il valore `a` si trova nel registro `$8`. Il risultato e' richiesto nel registro `$9`.

Calcolare:

- `somma1 = a + a + a`
- `somma2 = a + a + a + a`

### Soluzione

```asm
# somma1 = a + a + a
add $9, $8, $8
add $9, $9, $8

# somma2 = a + a + a + a
add $9, $8, $8
add $9, $9, $9
```

### Nota

Il carattere spurio prima del secondo `add` nella slide 24 e' stato rimosso. Questo esercizio introduce l'idea che in architetture RISC servono piu istruzioni semplici per esprimere operazioni piu complesse.

## Esercizio extra

La slide 26 anticipa un esercizio di programmazione MIPS con array e procedure. Nella KB viene solo indicizzato come ponte verso lezioni successive su assembly, procedure e memoria.

> Nota di controllo
> Nel testo ufficiale compare "copiano"; nelle note operative si usa la forma corretta "copiando".

