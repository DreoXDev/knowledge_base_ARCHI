# Esercizio ASM - Exception handler per interrupt da Receiver

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Obiettivo

Gestire un interrupt generato dal Receiver.

## Controllo del Cause register

Nell'handler, `Cause` era stato copiato in `$k0`.

```mips
andi $a0, $k0, 0xFF00
srl  $a0, $a0, 8
andi $a0, $a0, 8
beq  $a0, $0, EndIntKbd
```

## Idea

1. si isolano i pending interrupt bits;
2. si controlla se l'interrupt proviene dal Receiver;
3. se non e' interrupt da Receiver, si salta alla fine;
4. se e' da Receiver, si gestisce il carattere.

## Disabilitare interrupt dal Receiver nella periferica

```mips
lw   $a0, 0xFFFF0000
andi $a0, $a0, 0xFFFD   # azzera bit 1 interrupt enable
sw   $a0, 0xFFFF0000
```

## Disabilitare interrupt dal Receiver nella CPU

```mips
mfc0 $a0, $12
andi $a0, $a0, 0xF7FF   # azzera bit mask Receiver
mtc0 $a0, $12
```

## Leggere carattere

```mips
lb $a0, 0xFFFF0004
sb $a0, Carattere
```

## Riabilitare interrupt a fine handler

```mips
mfc0 $t0, $12
ori  $t0, $t0, 1
ori  $t0, $t0, 0x800
mtc0 $t0, $12

lw  $t1, 0xFFFF0000
ori $t1, $t1, 2
sw  $t1, 0xFFFF0000
```

## Regola

L'handler disabilita temporaneamente l'interrupt che sta gestendo, legge il dato, poi riabilita CPU e periferica.

