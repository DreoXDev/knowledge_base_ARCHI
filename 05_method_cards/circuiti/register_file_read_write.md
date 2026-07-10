# Method card - Register file read/write

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizi 6-7.

## Ingressi principali

```text
Read register number 1
Read register number 2
Write register
Write data
Write
```

## Uscite

```text
Read data 1
Read data 2
```

## Regole

- `Write = 0`: non si scrive.
- `Write = 1`: al fronte attivo viene scritto `Write data` nel registro `Write register`.
- Le letture restituiscono i valori dei registri selezionati.
