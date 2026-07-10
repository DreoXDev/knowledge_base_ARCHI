# Porte a piu' ingressi e porte universali

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 10 e 15. Affidabilita: alta.

## Porte a piu' ingressi

Tranne NOT, le porte logiche possono avere piu' di due ingressi.

Esempio:

```text
AND(A, B, C) = A * B * C
```

Se si hanno solo porte a 2 ingressi, si possono collegare in cascata.

## Completezza funzionale

Qualunque funzione logica puo' essere costruita usando:

```text
AND, OR, NOT
```

## NAND e NOR universali

NAND e NOR sono porte universali.

### NAND come NOT

```text
A NAND 1 = NOT(A*1) = NOT(A)
```

Oppure:

```text
A NAND A = NOT(A)
```

### NAND e De Morgan

```text
A NAND B = NOT(A*B) = A' + B'
```

### NOR come NOT

```text
A NOR A = NOT(A + A) = NOT(A)
```

