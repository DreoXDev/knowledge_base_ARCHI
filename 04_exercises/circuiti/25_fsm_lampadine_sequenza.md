# Esercizio FSM - Sequenza lampadine

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 16. Affidabilita: alta per sequenze e numero di stati; diagramma finale da verificare visivamente.

## Traccia

Rete sequenziale che controlla tre lampadine:

```text
LampS, LampC, LampD
```

Output rappresentato con tre bit:

```text
S C D
```

## Input

```text
I
```

## Comportamento

Se:

```text
I = 0
```

le lampadine si accendono una alla volta:

```text
100 -> 010 -> 001 -> 100 -> ...
```

Se:

```text
I = 1
```

le lampadine si accendono due alla volta:

```text
110 -> 011 -> 101 -> 110 -> ...
```

## Stati ammissibili

La soluzione ufficiale indica:

```text
6 stati ammissibili
```

corrispondenti alle configurazioni delle due sequenze:

```text
100
010
001
110
011
101
```

## Metodo da salvare

Per ogni stato ci sono 2 possibili transizioni, una per ciascun valore di input:

```text
I = 0
I = 1
```

## Output function

Dato che l'output e' la configurazione delle lampadine, in una FSM Moore si puo' porre:

```text
output(state) = SCD dello stato
```

## TODO verifica manuale

La slide finale con il diagramma completo non viene estratta dal testo OCR.

Salvati comunque:

- i 6 stati;
- le due sequenze;
- la regola di transizione per `I=0` e `I=1`;
- un TODO per controllare il diagramma FSM completo.
