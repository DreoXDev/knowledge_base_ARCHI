# Esercizio FSM - Cassaforte combinazione 2-6-5

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 15.

## Traccia

Disegnare la FSM di una cassaforte che si apre solo digitando:

```text
2 -> 6 -> 5
```

## Input

10 possibili input:

```text
0,1,2,3,4,5,6,7,8,9
```

La soluzione considera in modo particolare:

```text
2, 5, 6
```

## Stati

```text
q0 = stato iniziale
q1 = digitato 2
q2 = digitato 6 dopo 2
q3 = stato finale, combinazione corretta 2-6-5
```

## Transizioni principali

```text
q0 --2--> q1
q1 --6--> q2
q2 --5--> q3
```

Se viene digitato un tasto diverso da quello atteso, lo stato successivo torna a:

```text
q0
```

## Nota

La tabella della slide indica il next_state per ciascuno dei possibili input.
