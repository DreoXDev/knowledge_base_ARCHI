# Method card - Codifica e decodifica R-type

Fonte: `Esercitazione2-ISA.pdf`, esercizi 4, 5, 7. Affidabilita: alta.

## Formato

```text
op rs rt rd shamt funct
6  5  5  5  5     6
```

## Sintassi tipica

```mips
add rd, rs, rt
sub rd, rs, rt
and rd, rs, rt
slt rd, rs, rt
```

## Esempio - sub

```mips
sub $2, $3, $4
```

Campi:

```text
op=0, rs=3, rt=4, rd=2, shamt=0, funct=34
```

Esadecimale:

```text
0x00641022
```

## Esempio - slt

```text
0x0232502A
```

diventa:

```mips
slt $10, $17, $18
```

## Esempio - and

Campi:

```text
op=0, rs=24, rt=25, rd=27, shamt=0, funct=36
```

Assembly:

```mips
and $27, $24, $25
```

Esadecimale:

```text
0x0319D824
```

