# Flusso di gestione di un interrupt

Fonte: `IOinterruptSel.pdf`.

## Idea

Quando una periferica genera un interrupt, la CPU deve eseguire una serie di istruzioni prestabilite contenute in una locazione di memoria nota a priori.

Questa locazione si trova nella porzione riservata al kernel.

## Operazioni principali

Quando arriva un interrupt, vengono eseguite queste operazioni:

1. Save: salvataggio dello stato della computazione al momento dell'interruzione.
2. Identificazione della periferica interrompente.
3. Gestione della periferica, per esempio trasferimento dati.
4. Restore: ripristino dello stato della computazione com'era prima dell'interruzione.
5. Ritorno dall'interrupt.

Nelle slide l'istruzione di ritorno dall'interrupt e' indicata come:

```text
rfe
```

## Passaggio del controllo

Quando arriva un interrupt, il controllo passa automaticamente alla routine di gestione degli interrupt.

Non avviene tramite una normale istruzione di salto esplicita nel programma utente.

La routine di gestione e' situata in una locazione di memoria nota nello spazio riservato al kernel.

## Ritorno al codice utente

Terminata la routine di gestione, compreso il restore dello stato della CPU, il controllo ritorna al codice che era in esecuzione prima dell'interruzione.

Il programma riprende dall'istruzione immediatamente successiva all'ultima eseguita prima dell'interrupt.

