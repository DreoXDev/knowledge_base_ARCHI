# S-R latch: dinamica di stabilizzazione

Fonte: `SR-Latch.ppsx`. Affidabilita: alta per casi finali; le animazioni sono state normalizzate in forma statica.

## Perche serve una spiegazione dinamica

Un S-R latch non e' solo una tabella combinatoria.

E' un circuito con retroazione:

```text
l'uscita di una NOR torna come ingresso dell'altra NOR
```

Quindi il valore finale puo' richiedere alcuni passaggi di propagazione prima di stabilizzarsi.

## Stato stabile

Uno stato e' stabile quando, reinserendo le uscite nelle porte NOR, il circuito continua a produrre gli stessi valori.

Esempio:

```text
S = 0, R = 1 -> Q = 0, Q' = 1
```

Se `Q = 0` e `Q' = 1` vengono reinseriti nella retroazione, le porte NOR producono ancora gli stessi valori.

## Caso reset: `S=0, R=1`

Indipendentemente da `Old_Q`, il circuito converge verso:

```text
Q = 0
Q' = 1
```

Questo e' uno stato stabile valido.

## Caso set: `S=1, R=0`

Indipendentemente da `Old_Q`, il circuito converge verso:

```text
Q = 1
Q' = 0
```

Questo e' uno stato stabile valido.

## Caso proibito: `S=1, R=1`

Il circuito converge verso:

```text
Q = 0
Q' = 0
```

ma questo risultato viola l'assunzione:

```text
Q' = NOT(Q)
```

Per questo la configurazione e' indicata come non valida.

## Nota da esame

Quando si parla di S-R latch bisogna distinguere:

- stato stabile valido;
- stato stabile ma non valido perche' viola la complementarieta;
- possibili instabilita quando si esce dalla configurazione proibita.

## TODO verifica animazione

Il file `.ppsx` contiene animazioni di propagazione. Il testo delle slide conferma i casi finali, ma i passaggi intermedi animati non sono stati esportati fedelmente in questa ingestion.
