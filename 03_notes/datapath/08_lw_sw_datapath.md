# Datapath per `lw` e `sw`

Fonte: `Cap5_Datapath.pdf`, sezioni 5.3-5.4.

## Formato

```mips
lw rt, offset(rs)
sw rt, offset(rs)
```

## Calcolo indirizzo

Entrambe usano la ALU per calcolare:

```text
address = Register[rs] + sign_extend(offset)
```

## Sign extend

L'offset e' lungo 16 bit e viene esteso a 32 bit mantenendo il segno.

## `lw`

Passi:

1. legge il registro base `rs`;
2. estende il campo offset;
3. ALU calcola indirizzo;
4. data memory legge dall'indirizzo;
5. valore letto viene scritto in `rt`.

Segnali:

| Segnale | Valore `lw` |
|---|---|
| `RegDst` | 0 |
| `ALUSrc` | 1 |
| `MemtoReg` | 1 |
| `RegWrite` | 1 |
| `MemRead` | 1 |
| `MemWrite` | 0 |
| `Branch` | 0 |
| `ALUOp` | 00 |

## `sw`

Passi:

1. legge registro base `rs`;
2. legge registro dati `rt`;
3. estende offset;
4. ALU calcola indirizzo;
5. data memory scrive il valore di `rt`.

Segnali:

| Segnale | Valore `sw` |
|---|---|
| `RegDst` | X |
| `ALUSrc` | 1 |
| `MemtoReg` | X |
| `RegWrite` | 0 |
| `MemRead` | 0 |
| `MemWrite` | 1 |
| `Branch` | 0 |
| `ALUOp` | 00 |

## Execute per load & store secondo la Lezione 4

Per `lw` e `sw` servono, oltre a register file e ALU:

- data memory;
- sign-extension unit;
- segnali `MemRead` e `MemWrite`.

## Data memory

Ha:

- input address;
- input write data;
- output read data;
- segnale `MemRead`;
- segnale `MemWrite`.

## Sign extend

L'offset di 16 bit viene esteso a 32 bit:

```text
16 bit -> 32 bit
```

## Uso

- `lw`: calcola indirizzo, legge memoria, scrive nel register file;
- `sw`: calcola indirizzo, scrive in memoria il dato letto dal register file.
