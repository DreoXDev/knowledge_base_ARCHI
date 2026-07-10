# Datapath per istruzioni R-type

Fonte: `Cap5_Datapath.pdf`, sezioni 5.3-5.4.

## Istruzioni

```mips
add
sub
and
or
slt
```

## Formato logico

Esempio:

```mips
add $t1, $t2, $t3
```

- legge `$t2`;
- legge `$t3`;
- esegue operazione ALU;
- scrive `$t1`.

## Componenti usati

- instruction memory;
- PC e PC+4;
- register file;
- ALU;
- mux `RegDst`;
- mux `MemtoReg`.

## Flusso dati

1. Fetch istruzione.
2. Legge `rs` e `rt`.
3. ALU opera su `Read data 1` e `Read data 2`.
4. Il risultato ALU viene scritto nel registro `rd`.

## Segnali principali

| Segnale | Valore per R-type | Significato |
|---|---|---|
| `RegDst` | 1 | destinazione = `rd` |
| `ALUSrc` | 0 | secondo input ALU = registro |
| `MemtoReg` | 0 | write-back da ALU |
| `RegWrite` | 1 | scrive nel register file |
| `MemRead` | 0 | non legge data memory |
| `MemWrite` | 0 | non scrive data memory |
| `Branch` | 0 | non branch |
| `ALUOp` | 10 | ALU determinata da `funct` |

## Execute per R-Type secondo la Lezione 4

Per una istruzione R-Type servono:

- register file;
- ALU;
- segnale `RegWrite`;
- segnale `ALU operation`.

Il flusso e':

1. leggere due registri sorgente;
2. inviare i due valori alla ALU;
3. selezionare l'operazione ALU corretta;
4. scrivere il risultato nel registro destinazione.

## Componenti principali

```text
Registers -> ALU -> Registers
```
