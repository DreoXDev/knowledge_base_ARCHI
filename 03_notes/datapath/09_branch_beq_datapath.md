# Datapath per `beq`

Fonte: `Cap5_Datapath.pdf`, sezioni 5.3-5.4.

## Istruzione

```mips
beq rs, rt, offset
```

La branch viene presa se:

```text
Register[rs] == Register[rt]
```

## Confronto

La ALU confronta i due registri facendo una sottrazione:

```text
Register[rs] - Register[rt]
```

Se il risultato e' zero:

```text
Zero = 1
```

allora i registri sono uguali.

## Branch target address

La destinazione del branch e' calcolata come:

```text
PC + 4 + (sign_extend(offset) << 2)
```

## Perche PC+4

L'ISA MIPS definisce l'offset del branch rispetto all'indirizzo dell'istruzione successiva.

Quindi si usa:

```text
PC + 4
```

come base.

## Perche shift left 2

L'offset rappresenta parole, non byte.

Dato che ogni istruzione occupa 4 byte:

```text
offset << 2
```

moltiplica l'offset per 4.

Nel datapath puo' essere cablato aggiungendo due bit `00` in fondo: non serve uno shifter generale.

## PCSrc

Il PC viene aggiornato con branch target solo se:

```text
Branch AND Zero = 1
```

altrimenti viene usato `PC + 4`.

## Segnali principali

| Segnale | Valore `beq` |
|---|---|
| `RegDst` | X |
| `ALUSrc` | 0 |
| `MemtoReg` | X |
| `RegWrite` | 0 |
| `MemRead` | 0 |
| `MemWrite` | 0 |
| `Branch` | 1 |
| `ALUOp` | 01 |

## Execute per `beq` secondo la Lezione 4

Per `beq` servono:

- register file;
- ALU;
- sign extend;
- shift left 2;
- addizionatore per branch target;
- logica di controllo del PC.

## Due operazioni principali

### 1. Confronto

La ALU confronta i due registri e produce il segnale:

```text
Zero
```

Se `Zero=1`, i due registri sono uguali.

### 2. Calcolo branch target

Il branch target e' calcolato sommando:

```text
PC + 4
```

con:

```text
sign_extend(offset) << 2
```

Formula:

```text
branch target = PC + 4 + (sign_extend(offset) << 2)
```

## Shift left 2

La slide indica che `Shift left 2` trasforma l'offset esteso per ottenere lo spostamento in byte.
