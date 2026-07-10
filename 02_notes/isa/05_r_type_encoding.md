# R-type encoding MIPS

Fonte: `Lezione1-ISA1-2025.pdf`, slide 12, 17-22. Affidabilita: alta.

## Esempio base: add

Assembly:

```asm
add $10, $8, $9
```

Significato:

```text
$10 = $8 + $9
```

Campi:

```text
op     rs    rt    rd    shamt funct
000000 01000 01001 01010 00000 100000
```

Binario completo:

```text
00000001000010010101000000100000
```

Raggruppamento in quartetti:

```text
0000 0001 0000 1001 0101 0000 0010 0000
```

Esadecimale:

```text
0x01095020
```

La rappresentazione esadecimale non e' cio che il computer usa semanticamente: e' solo un modo piu leggibile per gli umani di rappresentare i 32 bit.

## Attenzione all'ordine

```text
Assembly: add rd, rs, rt
Binario:  op rs rt rd shamt funct
```

L'ordine dei registri in assembly non coincide con l'ordine dei campi nella codifica binaria.

## Funct principali in questa lezione

| Istruzione | funct dec | funct bin |
|---|---:|---|
| add | 32 | 100000 |
| sub | 34 | 100010 |
| slt | 42 | 101010 |

