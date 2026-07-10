# Multiplexer

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 18-26. Affidabilita: alta, con ricostruzione delle slide testuali 21-22 dalle formule.

## Definizione

Un multiplexer, detto selettore, ha:

```text
2^n entrate principali
n entrate di controllo/selezione
1 uscita
```

Il selettore decide quale input diventa output.

## Multiplexer 2-to-1

Ingressi: `A`, `B`.

Selettore: `S`.

Uscita:

```text
C = A*S' + B*S
```

| S | C |
|---|---|
| 0 | A |
| 1 | B |

## Variante con selettore P

Dalle slide 21-22 si ricostruisce:

```text
Y = A*P + B*P'
```

| P | Y |
|---|---|
| 0 | B |
| 1 | A |

## Multiplexer 4-to-1

Con ingressi `A,B,C,D` e selettori `P1,P2`:

```text
Y = A*P1'*P2' + B*P1'*P2 + C*P1*P2' + D*P1*P2
```

| P1 | P2 | Y |
|---|---|---|
| 0 | 0 | A |
| 0 | 1 | B |
| 1 | 0 | C |
| 1 | 1 | D |

## Struttura interna

Un mux generale puo' essere visto come:

1. decoder;
2. array di AND;
3. OR finale.

Se riceve `n` segnali principali, richiede `log2(n)` selettori.

