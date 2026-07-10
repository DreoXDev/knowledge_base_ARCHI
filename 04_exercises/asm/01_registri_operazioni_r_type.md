# Esercizio ASM - Operazioni R-type e registri simbolici

Fonte: `Esercitazione3-ASM.pdf`, esercizio 1. Affidabilita: alta.

## Traccia

Valori iniziali:

```text
$s0 = 10
$s1 = 5
$s2 = 20
$s3 = 100
```

Codice:

```mips
add $t0, $s0, $s1
add $t1, $s2, $s3
sub $t2, $t1, $t0
```

## Risultati

```text
$t0 = 10 + 5 = 15
$t1 = 20 + 100 = 120
$t2 = 120 - 15 = 105
```

## Codifica binaria

### `add $t0, $s0, $s1`

Campi:

```text
op=0, rs=$s0=16, rt=$s1=17, rd=$t0=8, shamt=0, funct=32
```

Binario:

```text
000000 10000 10001 01000 00000 100000
```

Esadecimale:

```text
0x02114020
```

### `add $t1, $s2, $s3`

Campi:

```text
op=0, rs=$s2=18, rt=$s3=19, rd=$t1=9, shamt=0, funct=32
```

Binario:

```text
000000 10010 10011 01001 00000 100000
```

Esadecimale:

```text
0x02534820
```

### `sub $t2, $t1, $t0`

Campi:

```text
op=0, rs=$t1=9, rt=$t0=8, rd=$t2=10, shamt=0, funct=34
```

Binario:

```text
000000 01001 01000 01010 00000 100010
```

Esadecimale:

```text
0x01285022
```

## Metodo

Nelle istruzioni R-type l'assembly si scrive come:

```mips
operazione rd, rs, rt
```

ma i campi macchina sono:

```text
op rs rt rd shamt funct
```

