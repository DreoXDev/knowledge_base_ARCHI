# Esercizio - Prestazioni del controllo di programma

Fonte: `IOmemContrPr.pdf`.

## Domanda tipo

Perche' il controllo di programma ha latenza minima ma spreca CPU?

## Risposta

La latenza e' minima perche' la CPU controlla continuamente il registro di stato della periferica.

Quando la periferica diventa pronta, la CPU lo vede subito.

Il costo e' che durante l'attesa la CPU non fa lavoro utile:

```text
busy wait = CPU occupata ad aspettare
```

## Collegamento

Per periferiche lente o critiche, questo approccio puo' essere inefficiente.

Tecniche alternative:

- interrupt;
- DMA.

