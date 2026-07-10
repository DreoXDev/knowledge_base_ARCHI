# Esercizio - Register file read/write

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizi 6-7.

## Pattern

Dato un register file MIPS32 e i segnali:

```text
Read register number 1
Read register number 2
Write register
WriteData
Write
```

determinare `Read Data 1` e `Read Data 2`.

## Metodo

1. Converti i numeri binari dei registri in decimale.
2. Leggi i valori dei registri selezionati.
3. Se `Write = 0`, ignora scrittura.
4. Se `Write = 1`, aggiorna il registro di destinazione al fronte attivo.
5. Dopo stabilizzazione, leggi i valori aggiornati.

## Esempio ufficiale

```text
Read Register number 1 = 01000 = $8
Read Register number 2 = 01001 = $9
Write Register number = 01001 = $9
WriteData = 0x00000032
Write = 0
```

Registri:

```text
$8 = 0x0000001A
$9 = 0x00000010
```

Risultato:

```text
Read Data 1 = 0x0000001A
Read Data 2 = 0x00000010
```

Variante:

```text
se Write = 1
```

allora:

```text
$9 = 0x00000032
Read Data 2 = 0x00000032
```
