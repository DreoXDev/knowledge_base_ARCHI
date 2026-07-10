# Istruzioni aritmetiche e logiche ASM/MIPS

Fonte: `Lezione4-ASM-2025.pdf`, slide 18. Affidabilita: alta, con nota su `addi`.

## `add`

```mips
add rd, rs, rt
```

Significato:

```text
rd = rs + rt
```

Puo' generare overflow.

## `addi`

```mips
addi rt, rs, imm
```

Significato:

```text
rt = rs + sign_extend(imm)
```

Nota: nel PDF compare `addi rd, rs, imm`, ma nel formato MIPS standard l'operando destinazione dell'I-type e' `rt`.

## `and`

```mips
and rd, rs, rt
```

Significato:

```text
rd = rs & rt
```

## `or`

```mips
or rd, rs, rt
```

Significato:

```text
rd = rs | rt
```

## `ori`

```mips
ori rt, rs, imm
```

Significato:

```text
rt = rs | zero_extend(imm)
```

## `sll`

```mips
sll rd, rt, shamt
```

Significato:

```text
rd = rt << shamt
```

