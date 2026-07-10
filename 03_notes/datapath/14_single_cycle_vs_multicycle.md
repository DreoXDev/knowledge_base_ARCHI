# Single-cycle vs multicycle implementation

Fonte: `Cap5_Datapath.pdf`, sezioni 5.4-5.5.

## Single-cycle implementation

Ogni istruzione viene eseguita in un solo ciclo di clock.

Caratteristiche:

- semplice da capire;
- ogni istruzione dura un ciclo;
- il ciclo deve essere abbastanza lungo per l'istruzione piu' lenta;
- risorse che servono piu' volte nello stesso ciclo devono essere duplicate;
- usa instruction memory e data memory separate.

## Perche servono memorie separate nel single-cycle

Nel single-cycle, una istruzione puo' dover:

1. leggere l'istruzione da instruction memory;
2. leggere o scrivere data memory.

Se ci fosse una sola memoria single-ported, non potrebbe fare due accessi nello stesso ciclo.

Quindi servono memorie separate per istruzioni e dati.

## Multicycle implementation

L'esecuzione e' divisa in piu' cicli.

Caratteristiche:

- ogni ciclo fa una parte del lavoro;
- istruzioni diverse possono richiedere numeri diversi di cicli;
- il ciclo puo' essere piu' corto;
- si possono riutilizzare componenti in cicli diversi;
- richiede registri intermedi e controllo a stati.

## Differenza fondamentale

| Aspetto | Single-cycle | Multicycle |
|---|---|---|
| Cicli per istruzione | 1 | piu' di 1 |
| Clock cycle | lungo | piu' corto |
| Risorse duplicate | spesso si | meno |
| Controllo | combinatorio semplice | FSM |
| CPI | 1 | variabile |

## Metodologia di clocking secondo la Lezione 4

### Singolo ciclo

Caratteristiche:

- ciclo singolo di lunghezza fissa;
- la lunghezza e' uguale al tempo necessario per eseguire l'istruzione piu' lunga;
- ogni istruzione viene eseguita in un ciclo di clock;
- svantaggio principale: spreco di tempo.

### Multi-ciclo

Caratteristiche:

- ciclo di lunghezza fissa piu' corto;
- ogni istruzione viene eseguita in piu' cicli di clock;
- istruzioni diverse possono richiedere numeri diversi di cicli.

## Frase da esame

Il single-cycle e' semplice ma spreca tempo perche' tutte le istruzioni usano un ciclo lungo quanto l'istruzione piu' lenta.

Il multi-cycle permette cicli piu' corti e numero di cicli variabile in base all'istruzione.

## Confronto Lezione 5

### Singolo ciclo

Nel datapath a singolo ciclo:

- il ciclo di clock e' lungo;
- la lunghezza del ciclo e' uguale al tempo necessario per eseguire l'istruzione piu' lunga;
- le istruzioni potenzialmente piu' veloci sono rallentate;
- alcune unita funzionali devono essere replicate, ad esempio memoria e ALU.

### Multi-ciclo

Nel datapath multi-ciclo:

- il ciclo ha lunghezza fissa piu' corta;
- ogni istruzione viene eseguita in piu' cicli di clock;
- istruzioni di tipo diverso possono usare un numero diverso di cicli;
- le unita funzionali vengono usate piu' volte durante l'esecuzione della stessa istruzione in cicli diversi;
- serve meno replicazione;
- si usano registri aggiuntivi per memorizzare risultati parziali.

## Frase da esame Lezione 5

Il multi-ciclo riduce lo spreco del single-cycle perche' permette di usare cicli piu' corti e di riutilizzare le stesse unita funzionali in cicli diversi.
