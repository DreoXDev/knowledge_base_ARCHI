# SLT nella ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 15-20. Affidabilita: alta, con refuso corretto da `Set on Less Then` a `Set on Less Than`.

## Istruzione

```mips
slt registro1, registro2, registro3
```

Significato:

```text
registro1 = 1 se registro2 < registro3
registro1 = 0 altrimenti
```

## Idea hardware

Per capire se:

```text
a < b
```

si calcola:

```text
a - b
```

In complemento a 2:

```text
a < b <=> a - b < 0
```

Quindi si guarda il bit piu' significativo della sottrazione.

Se il bit 31 della sottrazione vale 1, il risultato e' negativo, quindi:

```text
a < b
```

## Risultato di SLT

Il risultato della `slt` deve essere una parola:

```text
000...0001
```

se `a < b`, altrimenti:

```text
000...0000
```

Quindi:

- bit 0 riceve il risultato del confronto;
- bit 1-31 devono essere azzerati.

## Segnale Less

Per implementare SLT si aggiunge un ingresso `Less` alla ALU a 1 bit.

Solo la ALU del bit 0 deve usare `Less`.

Le altre ALU devono produrre 0 per l'operazione SLT.

## Nota su overflow

Per confronto signed, overflow puo' influenzare il bit di segno della sottrazione. La slide introduce una correzione tramite ALU31 e segnale overflow; per dettagli grafici completi verificare manualmente la figura.

