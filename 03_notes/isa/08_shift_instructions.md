# Istruzioni di shift in MIPS

Fonte: `Lezione3-ISA3-2025.pdf`, slide 7. Affidabilita: alta.

## Shift left

La lezione mostra una istruzione R-type di shift left.

| Campo | Significato |
|---|---|
| opcode | 0 |
| rs | 0 nel caso dello shift immediato |
| rt | registro sorgente |
| rd | registro destinazione |
| shamt | quantita di shift |
| funct | variante dell'operazione |

Esempio della lezione:

```text
shift di 4 bit a sinistra il contenuto del registro 16 e metti il risultato nel registro 10
```

Campi:

```text
op = 000000
rs = 00000
rt = 10000
rd = 01010
shamt = 00100
funct = 000000
```

Se `rt` contiene 9:

```text
9 = 0000 ... 1001
```

dopo shift left di 4 bit:

```text
144 = 0000 ... 1001 0000
```

cioe:

```text
9 * 2^4 = 144
```

## Osservazione

Uno shift left di $k$ posizioni equivale, se non c'e' overflow e se il numero e' interpretato come unsigned/positivo, a moltiplicare per:

```text
2^k
```

