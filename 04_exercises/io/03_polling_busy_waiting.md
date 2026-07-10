# Esercizio - Polling / busy waiting

Fonte: `dispensaIO.pdf`.

## Cos'e' il polling?

E' il ciclo in cui la CPU interroga ripetutamente il registro di stato della periferica finche' questa non risulta pronta.

## Pseudocodice

```text
while status != ready:
    read status

transfer data
```

## Vantaggio

La CPU nota velocemente quando la periferica diventa pronta.

## Svantaggio

La CPU resta occupata e non puo' fare altro.

## Collegamento

Il polling e' lo svantaggio principale del Programmed I/O.

