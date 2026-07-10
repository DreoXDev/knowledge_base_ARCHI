# Esercizio - S-R latch casi animati

Fonte: `SR-Latch.ppsx`. Affidabilita: alta per casi finali; passaggi intermedi animati non esportati fedelmente.

## Slide 1 - Tabella generale

La prima slide introduce tutti i possibili casi di un S-R latch.

La tabella considera:

```text
S, R, Old_Q -> Q, Q'
```

## Slide 2 - `S=0, R=1, Old_Q=1`

Caso reset.

Risultato finale:

```text
Q = 0
Q' = 1
```

Il circuito e' stabile perche', reinserendo `Q=0` e `Q'=1` nella retroazione, si ottengono gli stessi output.

## Slide 3 - `S=0, R=1, Old_Q=0`

Caso reset.

Risultato finale:

```text
Q = 0
Q' = 1
```

Anche partendo da `Old_Q=0`, il circuito resta/converge al reset.

## Slide 4 - `S=1, R=0, Old_Q=1`

Caso set.

Risultato finale:

```text
Q = 1
Q' = 0
```

## Slide 5 - `S=1, R=0, Old_Q=0`

Caso set.

Risultato finale:

```text
Q = 1
Q' = 0
```

## Slide 6 - `S=1, R=1, Old_Q=1`

Configurazione non valida.

Risultato:

```text
Q = 0
Q' = 0
```

Questo viola la complementarieta tra `Q` e `Q'`.

## Slide 7 - `S=1, R=1, Old_Q=0`

Configurazione non valida.

Risultato:

```text
Q = 0
Q' = 0
```

Anche in questo caso il problema e' la violazione della complementarieta.

## Nota

Le animazioni mostrano i passaggi intermedi di propagazione.

Nella KB e' sufficiente salvare:

- il caso iniziale;
- il risultato finale;
- il motivo della stabilita o non validita.
