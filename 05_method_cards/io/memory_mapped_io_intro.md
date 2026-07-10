# Method card - Memory Mapped I/O base

Fonte: `IOmemContrPr.pdf`.

## Idea

I registri della periferica appaiono nello spazio di memoria.

## Spazio riservato

Nel modello del corso, la memoria utente arriva fino a:

```text
0x7FFFFFFC
```

Lo spazio oltre e' riservato al sistema e puo' contenere registri di periferica.

## Accesso

Accedere alla periferica diventa simile a leggere/scrivere memoria.

## Selezione

La periferica viene selezionata tramite indirizzo sul bus indirizzi.

