# Esercizio - Ciclo ripetuto e miss di primo caricamento

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Cache direct-mapped:

```text
4 blocchi
2 word per blocco
inizialmente vuota
```

Si esegue 10 volte un ciclo che accede alle word:

```text
0, 1, 2, 3, 4
```

Quanti miss ci saranno?

## Soluzione intuitiva

Primo ciclo:

- accesso 0 -> miss, carica blocco con word 0 e 1;
- accesso 1 -> hit;
- accesso 2 -> miss, carica blocco con word 2 e 3;
- accesso 3 -> hit;
- accesso 4 -> miss, carica blocco con word 4 e 5.

Poi, ripetendo il ciclo, tutti gli accessi saranno hit.

## Risultato

```text
3 miss
```

## Forma hit/miss

```text
M H M H M H H H H ...
```

## Metodo alternativo

Convertire indirizzi di word in indirizzi di double word:

```text
0,1,2,3,4 -> 0,0,1,1,2
```

Il primo caricamento di ogni blocco causa miss, poi solo hit.
