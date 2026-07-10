# Porte logiche

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 6-14. Affidabilita: alta.

## Definizione

Una porta logica riceve segnali binari in input e produce un output tramite un'operazione booleana.

Caratteristiche:

- `n` input;
- generalmente 1 output;
- a ogni combinazione di input corrisponde una sola uscita;
- output quasi istantaneo.

## Fondamentali

- AND;
- OR;
- NOT.

## Derivate

- NAND;
- NOR;
- XOR.

## AND

Prodotto logico:

```text
A * B
```

| A | B | A*B |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

## OR

Somma logica:

```text
A + B
```

| A | B | A+B |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

## NOT

Negazione logica:

```text
NOT A = A'
```

| A | A' |
|---|---|
| 0 | 1 |
| 1 | 0 |

## NAND

```text
A NAND B = NOT(A*B)
```

| A | B | A NAND B |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

## NOR

```text
A NOR B = NOT(A+B)
```

| A | B | A NOR B |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

## XOR

Disgiunzione esclusiva:

```text
A XOR B = 1 se A e B sono diversi
```

| A | B | A XOR B |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

## Notazione usata negli esercizi

Nelle esercitazioni possono comparire notazioni equivalenti.

| Notazione | Significato |
|---|---|
| `not(A)` | negazione di A |
| `A'` | negazione di A |
| `A B` | `A AND B` |
| `A + B` | `A OR B` |

Esempio:

```text
not(A) not(B) C
```

significa:

```text
NOT(A) AND NOT(B) AND C
```

Quando la formula arriva da una figura con barre di negazione, usare la notazione testuale `not(...)` per evitare ambiguita.
