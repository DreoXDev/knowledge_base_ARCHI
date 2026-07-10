# Esempio: stampante e registro di stato

Fonte: `IOmemContrPr.pdf`.

## Stato della stampante

Una stampante puo' essere pronta a stampare oppure no.

E' pronta se i dati ricevuti in precedenza sono gia' stati stampati.

Quando termina una stampa, la stampante scrive:

```text
1
```

nel registro di stato.

## Azione della CPU

La CPU controlla il registro di stato.

Se trova:

```text
registro_stato = 1
```

allora la periferica e' pronta e la CPU puo' scrivere nel registro dati il prossimo carattere da stampare.

## Dopo la scrittura

Dopo che la CPU scrive un nuovo carattere nel registro dati, il registro di stato della stampante prende valore:

```text
0
```

La stampante mette in moto il meccanismo fisico per stampare il carattere.

## Attesa

La CPU deve attendere che la stampante termini la stampa dell'ultimo carattere comunicato.

Solo quando il registro di stato torna a:

```text
1
```

la CPU puo' comunicare un nuovo carattere.

## Collegamento con busy wait

Questo e' il modello tipico del controllo di programma:

```text
controlla stato
se ready trasferisci
altrimenti attendi
```

