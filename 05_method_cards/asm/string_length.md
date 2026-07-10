# Method card - Calcolare lunghezza stringa

Fonte: `Lezione5-Procedure-2025.pdf`, slide 16-18.

## Schema

```mips
    la puntatore, stringa
    contatore = 0

ciclo:
    lb char, 0(puntatore)
    beq char, zero_char, fine
    contatore++
    puntatore++
    j ciclo

fine:
    risultato = contatore
```

## Regole

- stringa `.asciiz` termina con `\0`;
- si scorre byte per byte;
- usare `lb`, non `lw`;
- incrementare indirizzo di 1, non di 4;
- la lunghezza non include il terminatore `\0`.

## Con procedura

- passare indirizzo stringa in `$a0`;
- restituire lunghezza in `$v0`.

