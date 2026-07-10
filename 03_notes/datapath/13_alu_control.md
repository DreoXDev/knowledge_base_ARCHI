# ALU control nel datapath

Fonte: `Cap5_Datapath.pdf`, sezione 5.4.

## Perche serve

La ALU puo' fare operazioni diverse:

- add;
- subtract;
- AND;
- OR;
- set on less than.

La main control non genera direttamente tutti i bit di controllo ALU.

Usa invece:

```text
ALUOp
```

insieme al campo:

```text
funct
```

per le istruzioni R-type.

## ALUOp

| ALUOp | Uso |
|---|---|
| `00` | add per `lw`/`sw` |
| `01` | subtract per `beq` |
| `10` | usare campo `funct` per R-type |

## Funct R-type

Per R-type, il campo `funct` decide l'operazione specifica:

- `add`;
- `sub`;
- `and`;
- `or`;
- `slt`.

## Idea da esame

La control unit principale guarda l'opcode.

L'ALU control guarda `ALUOp` e, per R-type, il campo `funct`.
