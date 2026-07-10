# Esercizi - SR latch

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 7-15.

## Obiettivo

Saper determinare `Q` e `Q'` dati `S`, `R` e `Old Q`.

## Tabella

| S | R | Old Q | Q | Q' | Significato |
|---|---|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | 1 | mantieni 0 |
| 0 | 0 | 1 | 1 | 0 | mantieni 1 |
| 0 | 1 | 0/1 | 0 | 1 | reset |
| 1 | 0 | 0/1 | 1 | 0 | set |
| 1 | 1 | 0/1 | 0 | 0 | proibita/instabile |

## Metodo rapido

- `00`: mantiene il valore precedente.
- `01`: reset, quindi `Q=0`.
- `10`: set, quindi `Q=1`.
- `11`: proibita/instabile.

## Tabella completa da animazione

Fonte aggiuntiva: `SR-Latch.ppsx`.

| S | R | Old_Q | Q | Q' | Caso |
|---:|---:|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | 1 | mantiene 0 |
| 0 | 0 | 1 | 1 | 0 | mantiene 1 |
| 0 | 1 | 0 | 0 | 1 | reset |
| 0 | 1 | 1 | 0 | 1 | reset |
| 1 | 0 | 0 | 1 | 0 | set |
| 1 | 0 | 1 | 1 | 0 | set |
| 1 | 1 | 0 | 0 | 0 | proibito |
| 1 | 1 | 1 | 0 | 0 | proibito |

## Metodo rapido completo

- `S=0, R=0`: mantieni `Old_Q`.
- `S=0, R=1`: reset, quindi `Q=0`.
- `S=1, R=0`: set, quindi `Q=1`.
- `S=1, R=1`: configurazione proibita, `Q=0` e `Q'=0`.

## Domanda tipica

Perche' `S=1, R=1` e' proibito?

Risposta:

```text
perche' produce Q=0 e Q'=0, violando la complementarieta tra Q e Q'
```
