# Esercizio ASM - Abilitare interrupt da tastiera in SPIM

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Obiettivo

Configurare CPU e Receiver perche' un carattere digitato generi un interrupt.

## Abilitare interrupt nella CPU

```mips
mfc0 $t0, $12        # leggi Status register
ori  $t0, $t0, 1     # abilita globalmente gli interrupt, bit 0
ori  $t0, $t0, 0x800 # abilita interrupt da tastiera/Receiver
mtc0 $t0, $12        # scrivi Status register
```

## Abilitare interrupt nella periferica Receiver

```mips
lw  $t1, 0xFFFF0000 # leggi Receiver Control
ori $t1, $t1, 2     # abilita bit 1 interrupt enable
sw  $t1, 0xFFFF0000 # scrivi Receiver Control
```

## Programma principale

L'esempio stampa in loop infinito il carattere `0`.

Quando viene digitato un tasto, l'interrupt interrompe il flusso e viene gestito dall'exception handler.

## Regola da esame

Per avere interrupt effettivo servono due livelli di abilitazione:

1. interrupt abilitato nella periferica;
2. interrupt abilitato nella CPU/Status register.

