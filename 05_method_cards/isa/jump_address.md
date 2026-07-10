# Method card - Calcolo address J-type

Fonte: `Lezione3-ISA3-2025.pdf`, slide 5, 13. Affidabilita: alta.

## Idea

Nel formato J-type il campo address e' un word address su 26 bit.

Poiche le istruzioni sono allineate a word:

```text
indirizzo byte = word address * 4
```

Quindi:

```text
word address = indirizzo byte / 4
```

## Procedura

1. Trova l'indirizzo byte della label target.
2. Dividi per 4.
3. Inserisci il risultato nel campo address del formato J-type.
4. Ricorda che i bit alti vengono presi dal PC.

## Esempio

```mips
j EXIT
```

con:

```text
EXIT = 80016
```

Allora:

```text
address = 80016 / 4 = 20004
```

## Trappole

- Non inserire direttamente l'indirizzo byte completo.
- Non dimenticare i due zeri finali nell'indirizzo effettivo.
- J-type usa pseudodirect addressing.

## Esempio - campo target per 0x00400008

Per saltare a:

```text
0x00400008
```

campo target:

```text
0000 0100 0000 0000 0000 0000 10
```

## Esempio - indirizzo massimo raggiungibile

Se:

```text
PC = 00110010010010110010000100011000
```

i primi 4 bit sono:

```text
0011
```

Con target massimo tutto a 1:

```text
0011 11111111111111111111111111 00
```

quindi:

```text
0x3FFFFFFC
```
