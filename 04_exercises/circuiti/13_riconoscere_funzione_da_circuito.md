# Esercizi - Riconoscere la funzione logica da un circuito

Fonte: `Esercitazione5_RetiCombinatorie.pdf`, esercizi 1-2. Affidabilita: alta.

## Pattern

Dato un circuito con porte logiche, scrivere la funzione booleana implementata.

## Metodo

1. Parti dagli ingressi.
2. Scrivi l'uscita di ogni porta intermedia.
3. Applica NOT/AND/OR nell'ordine del circuito.
4. Costruisci la formula finale.
5. Semplifica solo se richiesto.

## Esercizio 1

Funzione indicata nella soluzione:

```text
C AND NOT(NOT(A) OR B)
```

Notazione testuale:

```text
C and (not(not(A) or B))
```

Possibile semplificazione tramite De Morgan:

```text
C AND A AND not(B)
```

Salvare sia la forma ufficiale sia la forma semplificata.

## Esercizio 2

Funzione indicata nella soluzione:

```text
NOT( NOT(NOT(A) OR B) AND (C OR D) )
```

Notazione testuale:

```text
not(not(not(A) or B) and (C or D))
```

## Nota

Questi esercizi servono a leggere circuiti da sinistra a destra, identificando gli output intermedi delle porte.
