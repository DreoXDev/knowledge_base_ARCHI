# Method card - Modalita di indirizzamento MIPS

Fonte: `Lezione3-ISA3-2025.pdf`, slide 8-12. Affidabilita: alta.

## Immediate

Operando dentro l'istruzione.

```mips
addi $t0, $t1, 4
```

## Register

Operandi nei registri.

```mips
add $t2, $t0, $t1
```

## Base

Memoria tramite registro base + offset.

```mips
lw $t0, 8($s0)
```

## PC-relative

Branch rispetto al PC.

```mips
bne $s0, $s1, Exit
```

Formula:

```text
target = CA + 4 + offset * 4
```

## Pseudodirect

Jump con campo address e bit alti del PC.

```mips
j Exit
```

