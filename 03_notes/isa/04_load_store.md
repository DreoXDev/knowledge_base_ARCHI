# Istruzioni load/store in MIPS

Fonte: `Lezione2-ISA2-2025.pdf`, slide 6-10, 21-23. Affidabilita: alta.

## Perche serve base + offset

Una istruzione MIPS e' lunga 32 bit. Un indirizzo completo puo richiedere 32 bit. Quindi non e' possibile inserire direttamente opcode, registri e indirizzo completo in una sola istruzione.

Soluzione MIPS:

```text
indirizzo effettivo = contenuto registro base + offset immediato
```

Il formato usato e' I-type.

## Load word: `lw`

Assembly:

```mips
lw rt, offset(rs)
```

Significato:

```text
rt = Mem[rs + offset]
```

Piu precisamente: carica in `rt` i 32 bit della word che parte dall'indirizzo `rs + offset`.

Campi:

```text
opcode = 100011 = 0x23 = 35
rs = registro base
rt = registro destinazione
immediate = offset
```

Esempio ufficiale:

```mips
lw $10, 4($8)
```

Significato:

```text
indirizzo effettivo = contenuto($8) + 4
$10 = word letta da quell'indirizzo
```

## Store word: `sw`

Assembly:

```mips
sw rt, offset(rs)
```

Significato:

```text
Mem[rs + offset] = rt
```

Piu precisamente: memorizza i 32 bit contenuti in `rt` nella word che parte dall'indirizzo `rs + offset`.

Campi:

```text
opcode = 101011 = 0x2B = 43
rs = registro base
rt = registro sorgente
immediate = offset
```

Esempio ufficiale:

```mips
sw $10, 4($8)
```

Significato:

```text
indirizzo effettivo = contenuto($8) + 4
la word contenuta in $10 viene scritta in memoria a quell'indirizzo
```

## Differenza tra `lw` e `sw`

| Istruzione | Direzione dati | `rt` significa |
|---|---|---|
| `lw rt, offset(rs)` | memoria -> registro | registro destinazione |
| `sw rt, offset(rs)` | registro -> memoria | registro sorgente |

In entrambi i casi:

```text
rs = registro base
offset = spiazzamento immediato
indirizzo effettivo = rs + offset
```

