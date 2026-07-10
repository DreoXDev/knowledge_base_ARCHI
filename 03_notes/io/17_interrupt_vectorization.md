# Vettorizzazione degli interrupt

Fonte: `IOinterruptSel.pdf`.

## Definizione

La vettorizzazione e' un meccanismo introdotto per accelerare l'identificazione della periferica che ha generato un interrupt.

E' particolarmente utile in sistemi con molte periferiche.

## Idea

La periferica invia un codice che la identifica su linee di bus dedicate.

Questo codice viene poi caricato in un registro della CPU.

## Vettore delle interruzioni

A design time e' noto un indirizzo di memoria particolare:

```text
base del vettore delle interruzioni
```

Quando arriva l'interrupt, la CPU usa il codice ricevuto dalla periferica come spiazzamento nel vettore.

Quindi passa a eseguire il codice che si trova a partire da:

```text
base_del_vettore + codice_periferica
```

## Contenuto del vettore

Il vettore delle interruzioni contiene gli indirizzi di inizio dei diversi gestori delle interruzioni.

## Caso MIPS32

Secondo le slide, MIPS32 usa un unico gestore, cioe' un'unica routine generale.

Non va quindi descritto come un sistema pienamente vettorizzato con un handler distinto per ogni periferica.

In compenso nella CPU c'e' modo di analizzare lo stato di alcune linee di interruzione per evitare una identificazione completamente esaustiva.

Questo e' ottenuto con l'analisi dei bit del `Cause` register.

## Nota importante

Ogni bit del `Cause` register corrisponde a una linea di interruzione.

Ogni linea puo' a sua volta essere connessa con una o piu' periferiche.

