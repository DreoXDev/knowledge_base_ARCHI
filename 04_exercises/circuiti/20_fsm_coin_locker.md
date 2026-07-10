# Esercizio FSM - Coin locker

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 11.

## Traccia

Descrivere il comportamento di un armadietto a moneta dato il diagramma FSM.

## Stati

```text
Locked
Unlocked
```

## Input

```text
Coin
Push
```

## Stato iniziale

```text
Locked
```

## Transizioni

| Stato corrente | Input | Stato successivo |
|---|---|---|
| Locked | Coin | Unlocked |
| Locked | Push | Locked |
| Unlocked | Coin | Unlocked |
| Unlocked | Push | Locked |

## Descrizione

- Se l'armadietto e' chiuso, inserire una moneta lo apre.
- Se e' chiuso e si spinge lo sportello, resta chiuso.
- Se e' aperto e si inserisce una moneta, resta aperto.
- Se e' aperto e si spinge lo sportello, si chiude.
