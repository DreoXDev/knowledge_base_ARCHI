# Esercizi - Sequenza di output da circuito

Fonte: `Esercitazione5_RetiCombinatorie.pdf`, esercizi 3-4. Affidabilita: alta; negazioni verificate dal testo estratto e dal contesto della soluzione.

## Pattern

Dato:

- un circuito combinatorio;
- una tabella con tutte le configurazioni di input;

calcolare la sequenza dei valori in uscita.

## Metodo

Per ogni riga della tabella:

1. assegna i valori agli input;
2. calcola i valori negati;
3. valuta ogni porta AND;
4. valuta la porta OR finale;
5. scrivi l'output nella sequenza.

## Esercizio 3

Il circuito ha 2 ingressi `A`, `B` e 1 uscita.

Sequenza ufficiale:

```text
[0,1,1,1]
```

Interpretazione:

```text
A B = 00 -> 0
A B = 01 -> 1
A B = 10 -> 1
A B = 11 -> 1
```

## Esercizio 4

Il circuito ha 3 ingressi `A`, `B`, `C` e 1 uscita `M`.

Dalle porte intermedie escono 1 per:

```text
not(A) B C
A not(B) C
A B not(C)
A B C
```

La sequenza ufficiale e':

```text
M = [0,0,0,1,0,1,1,1]
```

Quindi:

```text
M = not(A) B C + A not(B) C + A B not(C) + A B C
```

Questa funzione vale 1 quando almeno due ingressi tra `A`, `B`, `C` valgono 1.
