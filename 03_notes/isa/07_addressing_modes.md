# Modalita di indirizzamento MIPS

Fonte: `Lezione3-ISA3-2025.pdf`, slide 8-12. Affidabilita: alta.

## Immediate addressing

Usato quando l'operando e' contenuto direttamente nell'istruzione.

```text
op rs rt valore immediato
```

Esempio:

```mips
addi $t0, $t1, 4
```

## Register addressing

Usato quando gli operandi sono nei registri.

```text
op rs rt rd ... funct
```

Esempio:

```mips
add $t2, $t0, $t1
```

I campi dell'istruzione selezionano i registri.

## Base addressing

Usato per accessi a memoria con load/store.

```text
indirizzo effettivo = contenuto(registro base) + offset
```

Esempi:

```mips
lw $t0, 8($s0)
sw $t0, 12($s0)
```

## PC-relative addressing

Usato dai branch condizionati.

```text
target = CA + 4 + BranchAddr * 4
```

Esempio:

```mips
bne $s0, $s1, Exit
```

## Pseudodirect addressing

Usato dai jump J-type.

```text
target = { bit alti del PC, address, 00 }
```

Esempio:

```mips
j Exit
```

## Tabella riassuntiva

| Modalita | Tipica istruzione | Dove sta l'operando / indirizzo |
|---|---|---|
| Immediate | `addi` | dentro l'istruzione |
| Register | `add`, `sub`, `slt` | nei registri |
| Base | `lw`, `sw` | registro base + offset |
| PC-relative | `bne`, `beq` | PC + offset |
| Pseudodirect | `j` | campo address + bit alti PC |

