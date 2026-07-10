# Universalita della porta NAND

Fonte: `Esercitazione5_RetiCombinatorie.pdf`, esercizio 8. Affidabilita: alta.

## NAND

```text
NAND(x,y) = NOT(x AND y)
```

## NOT con NAND

Collegando lo stesso input ai due ingressi della NAND:

```text
NOT(x) = NAND(x,x)
```

perche':

```text
NAND(x,x) = NOT(x AND x) = NOT(x)
```

## AND con NAND

Per ottenere AND, si nega due volte:

```text
AND(x,y) = NOT(NAND(x,y))
```

usando la NOT costruita con NAND:

```text
AND(x,y) = NAND(NAND(x,y), NAND(x,y))
```

## OR con NAND

Per De Morgan:

```text
OR(x,y) = NOT(NOT(x) AND NOT(y))
```

Usando solo NAND:

```text
OR(x,y) = NAND(NAND(x,x), NAND(y,y))
```

## Regola da esame

Con sole NAND si possono costruire:

- NOT;
- AND;
- OR.

Dato che AND, OR e NOT sono funzionalmente completi, NAND e' una porta universale.
