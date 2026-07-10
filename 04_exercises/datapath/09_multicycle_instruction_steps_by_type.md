# Esercizio - Numero di passi per istruzione nel multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`, slide 9-19.

## Obiettivo

Dato un tipo di istruzione, indicare quanti passi/cicli usa nel datapath multi-ciclo.

## Tabella

| Istruzione | Passi | Motivazione |
|---|---:|---|
| R-Type | 4 | fetch, decode, ALU execute, write-back |
| `lw` | 5 | fetch, decode, address, memory read, write-back |
| `sw` | 4 | fetch, decode, address, memory write |
| `beq` | 3 | fetch, decode, branch completion |
| `j` | 3 | fetch, decode, jump completion |

## Domanda tipica

Qual e' l'istruzione piu' lunga?

```text
lw, con 5 passi
```

Quali sono tra le piu' corte?

```text
beq e j, con 3 passi
```
