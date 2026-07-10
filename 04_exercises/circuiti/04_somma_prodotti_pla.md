# Esercizi - Somma di prodotti e PLA

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 27-32.

## Metodo da tabella

Per ogni riga con uscita 1:

- variabile diretta se input = 1;
- variabile negata se input = 0;
- AND delle variabili;
- OR finale dei minterm.

## Esempio di forma

Se `D=1` per tre configurazioni, la funzione puo' avere forma:

```text
D = minterm_1 + minterm_2 + minterm_3
```

## Collegamento

La PLA implementa questi minterm tramite piano AND e piano OR.

## TODO verifica manuale

Le connessioni esatte delle figure PLA finali vanno verificate sulle slide se richieste come esercizio grafico.

