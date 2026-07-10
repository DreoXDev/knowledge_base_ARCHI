# Esercizi - Da tabella di verita a somma di prodotti

Fonte: `Esercitazione5_RetiCombinatorie.pdf`, esercizi 5-6. Affidabilita: alta.

## Metodo generale

Data una tabella di verita:

1. individua tutte le righe con uscita 1;
2. per ogni riga scrivi un minterm:
   - input 0 -> variabile negata;
   - input 1 -> variabile diretta;
3. fai OR di tutti i minterm.

## Esercizio 5 - funzione D a 3 ingressi

Righe con `D=1`:

```text
A B C = 0 0 1
A B C = 0 1 0
A B C = 1 0 0
```

Funzione ufficiale:

```text
D = not(A) not(B) C + not(A) B not(C) + A not(B) not(C)
```

## Esercizio 6 - funzione E a 4 ingressi

Righe con `E=1`:

```text
A B C D = 0 0 1 0
A B C D = 0 0 1 1
A B C D = 0 1 0 0
A B C D = 0 1 1 1
A B C D = 1 0 0 1
A B C D = 1 0 1 1
A B C D = 1 1 1 1
```

Funzione ufficiale:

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

## Nota

Non semplificare la funzione se l'obiettivo dell'esercizio e' costruire la somma canonica di prodotti.
