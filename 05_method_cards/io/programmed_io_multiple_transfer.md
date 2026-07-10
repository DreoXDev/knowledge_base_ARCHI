# Method card - Trasferimenti multipli in Programmed I/O

Fonte: `IOmemContrPr.pdf`.

## Due cicli

- ciclo interno: attende `ready`;
- ciclo esterno: ripete per tutti i dati.

## Pseudocodice

```text
while contatore > 0:
    while periferica non ready:
        busy wait

    trasferisci dato
    puntatore++
    contatore--
```

## Da ricordare

- il ciclo interno spreca CPU;
- il ciclo esterno aggiorna puntatore e contatore;
- per periferiche critiche possono servire interrupt o DMA.

