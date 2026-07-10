# Method card - Costruire una FSM da una descrizione

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizi 11-16.

## Procedura

1. Identifica gli stati.
2. Identifica input.
3. Identifica output.
4. Stabilisci stato iniziale.
5. Per ogni stato, scrivi le transizioni per tutti gli input rilevanti.
6. Disegna il grafo.
7. Costruisci la tabella stato/input/next.
8. Ricava next-state function, se richiesto.
9. Ricava output function, se richiesto.

## Output Moore

Se il corso usa FSM Moore:

```text
output = funzione dello stato
```

## Trappola

Se due input sono premuti contemporaneamente, controlla se la traccia da' una priorita.
