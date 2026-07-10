# Segnali di controllo a 1 bit nel datapath multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`, slide 20.

| Segnale | Se deasserted / 0 | Se asserted / 1 |
|---|---|---|
| `RegDst` | Write register viene da `rt` | Write register viene da `rd` |
| `RegWrite` | nessuna scrittura nel register file | scrive nel registro selezionato |
| `ALUSrcA` | primo operando ALU = PC | primo operando ALU = registro `A` |
| `MemRead` | nessuna lettura memoria | contenuto memoria messo su Memory data output |
| `MemWrite` | nessuna scrittura memoria | memoria scritta con Write data |
| `MemtoReg` | Write data register file = `ALUOut` | Write data register file = `MDR` |
| `IorD` | address memoria = PC | address memoria = `ALUOut` |
| `IRWrite` | non scrive IR | output memoria scritto in IR |
| `PCWrite` | non scrive PC | PC scritto con sorgente scelta da `PCSource` |
| `PCWriteCond` | non abilita scrittura condizionata | PC scritto se anche `Zero=1` |

## Note importanti

### `IorD`

Serve perche' nel multi-ciclo si usa una sola memoria sia per istruzioni sia per dati:

```text
IorD = 0 -> indirizzo = PC
IorD = 1 -> indirizzo = ALUOut
```

### `MemtoReg`

Nel multi-ciclo:

```text
MemtoReg = 0 -> scrive ALUOut
MemtoReg = 1 -> scrive MDR
```

### `PCWriteCond`

Per `beq`:

```text
PCWriteCond = 1
Zero = 1
```

insieme abilitano la scrittura del PC con il branch target.
