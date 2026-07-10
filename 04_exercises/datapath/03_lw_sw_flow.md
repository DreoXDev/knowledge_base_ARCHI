# Esercizio - Flusso `lw` e `sw`

Fonte: `Cap5_Datapath.pdf`, sezioni 5.3-5.4.

## `lw rt, offset(rs)`

Passi:

1. Fetch istruzione.
2. Legge registro base `rs`.
3. Sign-extend dell'offset a 16 bit.
4. ALU calcola `Register[rs] + sign_extend(offset)`.
5. Data memory legge il dato.
6. Il dato letto viene scritto in `rt`.

Segnali:

```text
RegDst = 0
ALUSrc = 1
MemtoReg = 1
RegWrite = 1
MemRead = 1
MemWrite = 0
Branch = 0
ALUOp = 00
```

## `sw rt, offset(rs)`

Passi:

1. Fetch istruzione.
2. Legge `rs` come registro base.
3. Legge `rt` come dato da scrivere.
4. Sign-extend dell'offset.
5. ALU calcola l'indirizzo.
6. Data memory scrive `Register[rt]`.

Segnali:

```text
RegDst = X
ALUSrc = 1
MemtoReg = X
RegWrite = 0
MemRead = 0
MemWrite = 1
Branch = 0
ALUOp = 00
```

## Execute load & store - Lezione 4

Componenti aggiuntivi:

- data memory;
- sign extend.

### `lw`

```text
address = Register[rs] + sign_extend(offset)
Read data = Memory[address]
Register[rt] = Read data
```

### `sw`

```text
address = Register[rs] + sign_extend(offset)
Memory[address] = Register[rt]
```
