# Method card - Flusso istruzioni nel datapath

Fonte: `Cap5_Datapath.pdf`.

## Passi comuni

```text
PC -> instruction memory
Instruction fetch
PC + 4
Register read
```

## R-type

```text
registers -> ALU -> register file
```

## `lw`

```text
base register + offset -> data memory read -> register file
```

## `sw`

```text
base register + offset -> data memory write
```

## `beq`

```text
register subtract -> Zero -> Branch AND Zero -> PCSrc
```

## `j`

```text
{PC+4[31:28], instruction[25:0], 00} -> PC
```

## Schema Lezione 4

```text
Fetch -> Decode -> Execute
```

### Fetch

```text
IR = Memory[PC]
PC = PC + 4
```

### Decode

```text
usa OPCODE
eventualmente usa FUNCT CODE
```

### Execute

Dipende dalla classe di istruzione.
