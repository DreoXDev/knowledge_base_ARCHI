# Method card - Busy wait SPIM keyboard

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Pattern

```mips
li   $t0, 0xFFFF0000
li   $t2, 0xFFFF0004

loop:
    lw   $t1, 0($t0)
    andi $t9, $t1, 0x1
    beqz $t9, loop
    lb   $t3, 0($t2)
```

## Spiegazione

- `0xffff0000`: Receiver Control;
- bit 0 = ready;
- `andi 0x1` isola ready;
- se ready = 0, continua ad aspettare;
- `0xffff0004`: Receiver Data;
- `lb` legge il carattere;
- la lettura azzera il ready bit.

