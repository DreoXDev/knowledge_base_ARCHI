# Manipolazione di costanti: `lui`, `ori`, `li`

Fonte: `Lezione4-ASM-2025.pdf`, slide 19-20. Affidabilita: alta.

## Problema

Un immediato MIPS e' spesso lungo 16 bit.

Per caricare una costante di 32 bit in un registro, non basta una singola istruzione I-type ordinaria.

## `lui`

```mips
lui rt, imm
```

Significato:

```text
rt[31:16] = imm
rt[15:0] = 0
```

Cioe' carica l'immediato da 16 bit nella half word alta del registro.

## Combinazione `lui` + `ori`

Per caricare una costante di 32 bit:

1. usare `lui` per i 16 bit alti;
2. usare `ori` per inserire i 16 bit bassi.

## Esempio ufficiale: caricare 4000000 in `$s0`

```text
4000000 = 0x003D0900
```

Bit:

```text
0000 0000 0011 1101 0000 1001 0000 0000
```

Istruzioni:

```mips
lui $s0, 61
ori $s0, $s0, 2304
```

Equivalente in esadecimale:

```mips
lui $s0, 0x003d
ori $s0, $s0, 0x0900
```

Dopo `lui`:

```text
$s0 = 0x003D0000
```

Dopo `ori`:

```text
$s0 = 0x003D0900
```

## Pseudoistruzione `li`

```mips
li $s0, 4000000
```

non e' una istruzione macchina nativa.

L'assembler la traduce in una sequenza equivalente, ad esempio:

```mips
lui $s0, 0x003d
ori $s0, $s0, 0x0900
```

## Pseudoistruzione `move`

```mips
move $t0, $t1
```

puo' essere tradotta in:

```mips
add $t0, $zero, $t1
```

La forma piu' comune equivalente e' anche:

```mips
add $t0, $t1, $zero
```

ma nel PDF viene mostrata la prima.

