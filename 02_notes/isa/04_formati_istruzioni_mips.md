# Formati delle istruzioni MIPS

Fonte: `Lezione1-ISA1-2025.pdf`, slide 11-12. Affidabilita: alta.

MIPS usa istruzioni da 32 bit. Per mantenere omogenea la struttura delle istruzioni, il corso introduce tre formati principali:

- R-type;
- I-type;
- J-type.

Questa lezione usa soprattutto R-type, cioe istruzioni che operano su registri.

## Formato R-type

```text
op rs rt rd shamt funct
```

| Campo | Bit | Significato |
|---|---:|---|
| op | 6 | opcode |
| rs | 5 | primo registro sorgente |
| rt | 5 | secondo registro sorgente |
| rd | 5 | registro destinazione |
| shamt | 5 | shift amount |
| funct | 6 | variante dell'operazione |

Per istruzioni come `add`, `sub`, `slt`:

- `op = 000000`;
- `shamt = 00000`, se non e' una istruzione di shift;
- l'operazione specifica e' determinata da `funct`.

