# Method card - Display a 7 segmenti

Fonte: `Esercitazione5_RetiCombinatorie.pdf`, esercizio 7.

## Metodo

1. Identifica segmenti da accendere per ogni input.
2. Crea tabella con colonne `a,b,c,d,e,f,g,h`.
3. Ricava una funzione per ogni segmento.
4. Disegna il circuito collegando input, `not(input)` e costanti 0/1.

## Esempio esercitazione

Input:

- `0` -> segmenti orizzontali accesi;
- `1` -> segmenti verticali accesi.

Funzioni:

```text
a = d = g = not(input)
b = c = e = f = input
h = 0
```
