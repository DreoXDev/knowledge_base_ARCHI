# Method card - SR latch

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 7-15.

## Tabella rapida

| S | R | Effetto |
|---|---|---|
| 0 | 0 | mantiene |
| 0 | 1 | reset, Q=0 |
| 1 | 0 | set, Q=1 |
| 1 | 1 | proibito/instabile |

## Da ricordare

- composto da 2 NOR concatenate;
- memorizza 1 bit;
- `S = Set`;
- `R = Reset`;
- `Q'` dovrebbe essere complemento di `Q`;
- `S=R=1` viola la complementarieta'.

## Tabella completa con `Old_Q`

| S | R | Old_Q | Q | Q' |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 1 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0/1 | 0 | 1 |
| 1 | 0 | 0/1 | 1 | 0 |
| 1 | 1 | 0/1 | 0 | 0 |

## Regola rapida

```text
00 -> hold
01 -> reset
10 -> set
11 -> forbidden
```

## Perche forbidden?

Perche':

```text
Q = 0
Q' = 0
```

quindi `Q'` non e' il complemento di `Q`.
