# Esercizio - Concetto di Memory Mapped I/O

Fonte: `IOmemContrPr.pdf`.

## Domanda tipo

Spiega cosa significa che una periferica e' memory mapped.

## Risposta

Significa che i registri della periferica appaiono nello spazio di memoria in locazioni dedicate.

La CPU puo' accedere alla periferica tramite operazioni simili a normali letture/scritture in memoria.

## Punto chiave

La memoria oltre:

```text
0x7FFFFFFC
```

e' riservata al sistema e viene usata anche per la comunicazione con le periferiche.

