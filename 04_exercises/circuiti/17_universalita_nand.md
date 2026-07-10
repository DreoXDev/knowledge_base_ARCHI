# Esercizio - Universalita NAND

Fonte: `Esercitazione5_RetiCombinatorie.pdf`, esercizio 8. Affidabilita: alta.

## Traccia

Rappresentare le porte:

- NOT;
- AND;
- OR;

usando solo porte NAND.

## NOT

```text
NOT(x) = NAND(x,x)
```

## AND

```text
AND(x,y) = NAND(NAND(x,y), NAND(x,y))
```

## OR

Per De Morgan:

```text
OR(x,y) = NOT(NOT(x) AND NOT(y))
```

Con sole NAND:

```text
OR(x,y) = NAND(NAND(x,x), NAND(y,y))
```

## Spiegazione

NAND e' universale perche' permette di costruire NOT, AND e OR.
