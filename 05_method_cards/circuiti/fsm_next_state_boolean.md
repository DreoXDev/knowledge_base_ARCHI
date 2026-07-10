# Method card - Ricavare funzione next-state

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizi 12 e 14.

## Metodo

1. Costruisci la tabella con:
   - stato corrente;
   - input;
   - next state.
2. Prendi tutte le righe in cui `next = 1`.
3. Scrivi la somma di prodotti.
4. Semplifica solo se utile o richiesto.

## Esempio ascensore

```text
Next_state(p,ch0,ch1) = p*not(ch0) + not(p)*ch1
```

## Esempio motore

```text
next = not(S) * (A + state)
```
