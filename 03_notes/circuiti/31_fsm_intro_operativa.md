# FSM - Metodo operativo

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizi 11-16. Affidabilita: alta; diagramma finale lampadine da verificare visivamente.

## Definizione

Una FSM, Finite State Machine, descrive un circuito sequenziale tramite:

- insieme di stati;
- input;
- next-state function;
- output function.

## Next-state function

Determina lo stato successivo in funzione di:

```text
stato corrente + input
```

## Output function

Produce l'output.

Nel corso si usano soprattutto FSM di Moore:

```text
output = funzione dello stato
```

## Metodo per costruire una FSM

1. Identifica gli stati.
2. Identifica gli input.
3. Identifica gli output.
4. Per ogni stato, considera tutte le configurazioni possibili degli input.
5. Disegna le transizioni.
6. Costruisci la tabella stato/input/next.
7. Se richiesto, ricava la funzione booleana del next-state.
8. Se richiesto, ricava la output function.

## Trappola

Se ci sono due input binari, per ogni stato ci sono:

```text
2^2 = 4 transizioni possibili
```

anche se alcune portano allo stesso stato.
