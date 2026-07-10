# Esercizio FSM - Motore elettrico con priorita spegnimento

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 14.

## Traccia

Controllare un motore elettrico con due pulsanti:

```text
A = accendi
S = spegni
```

Se A e S sono premuti insieme, S prevale.

## Stati / output

```text
state = 0 -> F = 0 -> motore spento
state = 1 -> F = 1 -> motore acceso
```

## Regole

Se il motore e' spento:

- si accende solo se `A=1` e `S=0`;
- resta spento se `S=1`;
- resta spento se `A=0` e `S=0`.

Se il motore e' acceso:

- si spegne se `S=1`, indipendentemente da `A`;
- resta acceso se `S=0`.

## Tabella

| state | A | S | next |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

## Funzione next ufficiale

```text
next(state,A,S) =
not(state)*A*not(S)
+ state*A*not(S)
+ state*not(A)*not(S)
```

## Semplificazione utile

La funzione si puo' semplificare in:

```text
next = not(S) * (A + state)
```

perche':

- se `S=1`, il prossimo stato e' sempre 0;
- se `S=0`, il motore resta acceso se era gia' acceso o se arriva A.
