# Lezione 4 - Mappa visuale del datapath

Fonte: `Lezione4-Datapath-2025.pdf`, slide 13-16. Affidabilita: alta.

## Vista astratta

La vista astratta del datapath mostra:

```text
PC -> Instruction memory -> Registers -> ALU -> Data memory
```

con ritorno del risultato verso il register file.

## Componenti principali

- PC;
- instruction memory;
- register file;
- ALU;
- data memory;
- adders;
- sign extend;
- shift left 2;
- mux;
- control unit.

## Flussi principali

### R-Type

```text
Registers -> ALU -> Registers
```

### `lw`

```text
Registers + offset -> ALU -> Data memory -> Registers
```

### `sw`

```text
Registers + offset -> ALU -> Data memory
```

### `beq`

```text
Registers -> ALU Zero
PC+4 + offset<<2 -> branch target
```

### `j`

```text
Instruction target -> PC
```

## Segnali mostrati nella slide completa

La prima slide mostra un datapath multi-ciclo completo con segnali:

- `PCWriteCond`;
- `PCWrite`;
- `IorD`;
- `MemRead`;
- `MemWrite`;
- `MemtoReg`;
- `IRWrite`;
- `PCSource`;
- `ALUOp`;
- `ALUSrcB`;
- `ALUSrcA`;
- `RegWrite`;
- `RegDst`.

Questi segnali vanno trattati nella sezione multicycle/control.
