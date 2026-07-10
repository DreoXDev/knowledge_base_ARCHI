# Logiche a due livelli e PLA

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 27-32. Affidabilita: alta per metodo generale; figure PLA finali da verificare visivamente.

## Logiche a due livelli

Con AND, OR, NOT si puo' implementare qualunque funzione logica.

Forme comuni:

- somma di prodotti;
- prodotto di somme.

## Somma di prodotti

OR di termini AND.

```text
D = termine1 + termine2 + ...
```

## Prodotto di somme

AND di termini OR.

```text
D = (termine1) * (termine2) * ...
```

## Da tabella di verita a somma di prodotti

1. Prendere le righe in cui l'uscita vale 1.
2. Per ogni riga costruire un minterm:
   - variabile diretta se vale 1;
   - variabile negata se vale 0.
3. Fare OR di tutti i minterm.

## Somma di prodotti: metodo operativo da esercitazione

Una tabella di verita puo' essere vista come somma di prodotti, detta anche OR di AND.

Procedura:

1. prendi tutte e sole le righe con uscita uguale a 1;
2. per ogni riga costruisci un prodotto:
   - variabile negata se nella riga vale 0;
   - variabile non negata se nella riga vale 1;
3. metti in OR tutti i prodotti ottenuti.

Esempio a 3 ingressi:

```text
A B C = 0 0 1
A B C = 0 1 0
A B C = 1 0 0
```

Funzione:

```text
D = not(A) not(B) C + not(A) B not(C) + A not(B) not(C)
```

Non semplificare automaticamente se l'obiettivo dell'esercizio e' costruire la somma canonica di prodotti.

## PLA

PLA = Programmable Logic Array.

Implementa funzioni logiche come somma di prodotti tramite:

- piano AND;
- piano OR;
- eventuali ingressi negati.

## TODO verifica manuale

Le figure finali della PLA non sono estraibili con certezza dal testo OCR. Per una scheda dettagliata delle singole connessioni, verificare manualmente le slide 30-32.
