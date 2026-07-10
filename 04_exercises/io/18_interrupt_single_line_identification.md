# Esercizio - Identificazione periferica con una sola linea di interrupt

Fonte: `IOinterruptSel.pdf`.

## Traccia tipo

In un sistema con una sola linea di interrupt condivisa tra piu' periferiche, come si identifica la periferica che ha generato l'interrupt?

## Risposta

La CPU deve controllare il bit di stato nel registro di stato di ogni periferica.

Questo perche' la linea unica indica solo che almeno una periferica ha richiesto attenzione, ma non indica direttamente quale.

## Svantaggio

L'identificazione e' onerosa, soprattutto se il numero di periferiche cresce.

## Termine da ricordare

Lo schema con piu' periferiche collegate alla stessa linea e' indicato come:

```text
wired OR
```

