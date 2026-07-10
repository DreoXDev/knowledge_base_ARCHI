# Method card - Somma di prodotti

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 27-29.

1. Trova righe con uscita 1.
2. Scrivi un minterm per ogni riga.
3. Variabile diretta se 1, negata se 0.
4. Fai OR dei minterm.

## Esempio esercitazione - 3 ingressi

```text
D = not(A) not(B) C + not(A) B not(C) + A not(B) not(C)
```

## Esempio esercitazione - 4 ingressi

```text
E =
not(A) not(B) C not(D)
+ not(A) not(B) C D
+ not(A) B not(C) not(D)
+ not(A) B C D
+ A not(B) not(C) D
+ A not(B) C D
+ A B C D
```
