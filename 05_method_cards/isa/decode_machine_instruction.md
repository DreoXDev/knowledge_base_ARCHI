# Method card - Decodifica di una istruzione macchina MIPS

Fonte: `Esercitazione2-ISA.pdf`, esercizi 2-4. Affidabilita: alta.

## Procedura

1. Se l'istruzione e' in esadecimale, converti ogni cifra hex in 4 bit.
2. Leggi i primi 6 bit: opcode.
3. Cerca opcode nella tabella MIPS.
4. Se opcode = 0, e' probabilmente R-type e serve guardare anche il funct code.
5. In base all'istruzione trovata, dividi i campi:
   - R-type: `op rs rt rd shamt funct`
   - I-type: `op rs rt immediate`
   - J-type: `op address`
6. Interpreta i campi secondo la sintassi dell'istruzione.
7. Scrivi l'assembly.

## Attenzione

- Nella tabella dell'Appendice A, `op[31:26]` e' indicato in decimale o esadecimale.
- Il campo `funct` puo essere indicato solo in decimale.
- Non basta sapere il formato: bisogna guardare la sintassi.
- In `addi`, l'assembly e' `addi rt, rs, imm`, ma nei bit l'ordine e' `op rs rt imm`.
- In `lw`, l'assembly e' `lw rt, offset(rs)`.
- In `sw`, l'assembly e' `sw rt, offset(rs)`.

## Esempi

```text
00100010111010110000000001100000 -> addi $11, $23, 96
0x8fa40000 -> lw $4, 0($29)
0x0232502A -> slt $10, $17, $18
```

