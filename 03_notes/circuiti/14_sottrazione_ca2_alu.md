# Sottrazione in CA2 nella ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 12 e 22. Affidabilita: alta.

## Idea

In complemento a 2:

```text
a - b = a + (b' + 1)
```

Quindi una sottrazione puo' essere realizzata usando lo stesso sommatore dell'addizione.

## Come si ottiene

Per sottrarre `b` da `a`:

1. si nega `b`;
2. si imposta `CarryIn = 1`;
3. il full-adder calcola:

```text
a + b' + 1
```

cioe':

```text
a - b
```

## Segnale Binvert

Il segnale `Binvert` sceglie se usare:

```text
b
```

oppure:

```text
b'
```

## Regola da esame

- addizione: `Binvert = 0`, `CarryIn = 0`;
- sottrazione: `Binvert = 1`, `CarryIn = 1`.

## Collegamento con Bnegate

Poiche' per la sottrazione sia `Binvert` sia `CarryIn` valgono 1, la ALU puo' unificare questi segnali in:

```text
Bnegate
```

