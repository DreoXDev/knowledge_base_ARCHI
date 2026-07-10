# Method card - Interrupt SPIM

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Due livelli di abilitazione

Per generare interrupt da tastiera servono:

1. interrupt abilitato nella periferica: Receiver Control bit 1 = 1;
2. interrupt abilitato nella CPU: Status bit 0 = 1 e interrupt mask Receiver abilitata.

## Istruzioni Coprocessore 0

```mips
mfc0 reg, $12   # leggi Status
mtc0 reg, $12   # scrivi Status
```

## Abilitazione CPU

```mips
mfc0 $t0, $12
ori  $t0, $t0, 1
ori  $t0, $t0, 0x800
mtc0 $t0, $12
```

## Abilitare Receiver

```mips
lw  $t1, 0xFFFF0000
ori $t1, $t1, 2
sw  $t1, 0xFFFF0000
```

## Controllo Cause

```mips
andi $a0, $k0, 0xFF00
srl  $a0, $a0, 8
andi $a0, $a0, 8
```

