# S-R Latch

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 7-15. Affidabilita: alta.

## Definizione

Un S-R latch e' un circuito sequenziale asincrono composto da due porte NOR concatenate.

```text
S = Set
R = Reset
```

E' un elemento di memoria in grado di memorizzare un singolo bit.

## Uscite

Le uscite sono:

```text
Q
Q'
```

Normalmente `Q'` e' il complemento di `Q`.

## Tabella SR latch con NOR

| S | R | Old Q | Q | Q' | Significato |
|---|---|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | 1 | mantiene 0 |
| 0 | 0 | 1 | 1 | 0 | mantiene 1 |
| 0 | 1 | 0/1 | 0 | 1 | reset |
| 1 | 0 | 0/1 | 1 | 0 | set |
| 1 | 1 | 0/1 | 0 | 0 | configurazione proibita/instabile |

## Combinazione di riposo

```text
S = 0, R = 0
```

e' detta combinazione di riposo.

In questa configurazione il latch mantiene il valore precedentemente memorizzato.

## Set

```text
S = 1, R = 0
```

forza:

```text
Q = 1
Q' = 0
```

## Reset

```text
S = 0, R = 1
```

forza:

```text
Q = 0
Q' = 1
```

## Configurazione proibita

```text
S = 1, R = 1
```

produce:

```text
Q = 0
Q' = 0
```

Questo viola la complementarieta' tra `Q` e `Q'` e puo' portare a instabilita.

## Stato iniziale

All'accensione il valore di `Q` e' indeterminato, a meno che non esista un meccanismo di inizializzazione.

Esempi:

- reset hardware globale;
- SR latch con priorita' di reset.

## Nota sulle figure

Alcune figure successive del PDF possono mostrare il latch disegnato con posizioni invertite. Nella KB si mantiene la convenzione della tabella.

## S-R latch con porte NOR: lettura operativa

Un S-R latch puo' essere costruito con due porte NOR concatenate.

Gli ingressi sono:

```text
S = Set
R = Reset
```

Le uscite sono:

```text
Q
Q'
```

Normalmente si vuole che:

```text
Q' = NOT(Q)
```

`Old_Q` indica il valore precedente di `Q`.

## Tabella consolidata

| S | R | Old_Q | Q | Q' | Significato |
|---:|---:|---:|---:|---:|---|
| 0 | 0 | 0 | 0 | 1 | mantiene 0 |
| 0 | 0 | 1 | 1 | 0 | mantiene 1 |
| 0 | 1 | 0 | 0 | 1 | reset |
| 0 | 1 | 1 | 0 | 1 | reset |
| 1 | 0 | 0 | 1 | 0 | set |
| 1 | 0 | 1 | 1 | 0 | set |
| 1 | 1 | 0 | 0 | 0 | configurazione non valida |
| 1 | 1 | 1 | 0 | 0 | configurazione non valida |

## Caso `S=0, R=0`

Questa e' la combinazione di riposo.

Il circuito mantiene il valore precedente:

```text
Old_Q = 0 -> Q = 0, Q' = 1
Old_Q = 1 -> Q = 1, Q' = 0
```

## Caso `S=0, R=1`

Questo e' il caso di reset.

Indipendentemente dal valore precedente:

```text
Q = 0
Q' = 1
```

## Caso `S=1, R=0`

Questo e' il caso di set.

Indipendentemente dal valore precedente:

```text
Q = 1
Q' = 0
```

## Caso `S=1, R=1`

Questa e' una configurazione non valida.

Con due NOR si ottiene:

```text
Q = 0
Q' = 0
```

Il problema e' che `Q` e `Q'` non sono piu' complementari.

Quindi `S=1, R=1` non e' un normale stato di reset: e' una configurazione proibita/errata.
