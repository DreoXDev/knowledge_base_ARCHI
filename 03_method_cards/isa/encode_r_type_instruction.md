# Codificare una istruzione MIPS R-type

Fonte: `Lezione1-ISA1-2025.pdf`, slide 12, 17-20. Affidabilita: alta.

## Formato

| Campo | Bit | Significato |
|---|---:|---|
| op | 6 | opcode |
| rs | 5 | primo registro sorgente |
| rt | 5 | secondo registro sorgente |
| rd | 5 | registro destinazione |
| shamt | 5 | shift amount |
| funct | 6 | variante dell'operazione |

Ordine campi binari:

```text
op rs rt rd shamt funct
```

Per istruzioni come `add`, `sub`, `slt`:

- `op = 000000`;
- `shamt = 00000`, se non e' una istruzione di shift;
- l'operazione specifica e' determinata da `funct`.

## Procedura

1. Leggi l'assembly nella forma `istruzione rd, rs, rt`.
2. Converti i registri in binario su 5 bit.
3. Inserisci i campi nell'ordine binario `op rs rt rd shamt funct`.
4. Raggruppa i 32 bit in quartetti.
5. Converti ogni quartetto in esadecimale.

## Attenzione

```text
Assembly: add rd, rs, rt
Binario:  op rs rt rd shamt funct
```

## Esempio

```text
add $10, $8, $9
op     rs    rt    rd    shamt funct
000000 01000 01001 01010 00000 100000
0x01095020
```

