# Indirizzamento della memoria

Fonte: `Lezione2-ISA2-2025.pdf`, slide 5-8, 16, 19. Affidabilita: alta.

## Concetto base

La memoria e' un insieme di locazioni indirizzabili.

Nel modello MIPS visto a lezione:

- l'unita indirizzabile e' il byte;
- un byte = 8 bit;
- una half word = 16 bit;
- una word = 32 bit = 4 byte;
- gli indirizzi sono interi positivi;
- la dimensione della memoria indirizzabile dipende dalla dimensione del MAR.

Con MAR a 32 bit:

```text
2^32 byte indirizzabili
```

## Word allineate

Le word, e in particolare le istruzioni, partono a indirizzi multipli di 4.

Conseguenza:

```text
i 2 bit meno significativi dell'indirizzo di una istruzione sono sempre 0
```

## Load/store

Le istruzioni load/store permettono di leggere/scrivere:

- byte;
- half word;
- word.

Nel caso delle word, si specifica l'indirizzo del primo byte della word.

## Registro base e offset

Un indirizzo completo puo richiedere 32 bit, quindi non entra direttamente in una istruzione MIPS da 32 bit insieme a opcode e registri. MIPS usa:

```text
indirizzo effettivo = contenuto registro base + offset immediato
```

Gli offset sono espressi in byte, non in word.

## Endianness

La lezione accenna al problema dell'ordine dei byte in memoria:

- little endian;
- big endian.

Per gli esercizi d'esame su accesso a memoria, il punto operativo e' in [[03_notes/isa/04_load_store|load/store]]: base register, offset in byte e indirizzo effettivo.

## Tabella simboli e processore

Il processore ragiona in termini di indirizzi, non di nomi simbolici. Nomi come `costoRiso` o `costoBurro` vengono risolti dalla catena di programmazione tramite assemblatore, linker e loader.
