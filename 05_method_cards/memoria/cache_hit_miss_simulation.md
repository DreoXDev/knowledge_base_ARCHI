# Method card - Simulare hit/miss

Fonte: `Esercitazione10-Cache.pdf`.

## Procedura

Per ogni accesso:

1. calcola `index`;
2. calcola `tag`;
3. controlla valid bit della riga;
4. se invalid -> miss;
5. se valid e tag uguale -> hit;
6. se valid e tag diverso -> miss e sostituzione;
7. su miss aggiorna riga con nuovo tag/blocco.

## Direct-mapped

Un indice seleziona una sola riga possibile.

## Fully-associative

Il blocco puo' trovarsi in qualunque riga.

Se miss e cache piena, applicare la politica di rimpiazzamento.
