# Politiche di sostituzione: Random, LRU, FIFO, LFU, MRU

Fonte: `GerarchieDiMemorieCache_2.pdf`, A.A. 2025-2026.

## Random

Sceglie casualmente il blocco da sostituire.

E' semplice, ma non sfrutta direttamente la localita.

## LRU - Least Recently Used

LRU rimuove il blocco usato meno recentemente.

Sfrutta la localita temporale.

### Implementazione

Si puo' usare:

- lista ordinata;
- contatori di tempo;
- bit di utilizzo.

Una possibile implementazione usa:

- contatore globale che aumenta a ogni accesso;
- contatore locale per ogni blocco, aggiornato al valore del contatore globale.

Quando bisogna sostituire, si elimina il blocco con timestamp piu' vecchio.

### Set associative

In cache set associative, LRU si applica dentro il set.

Per set piccoli, per esempio 2-way, puo' bastare un solo bit per indicare quale blocco e' meno recente.

## FIFO - First In First Out

Sostituisce il blocco piu' vecchio, cioe' quello caricato per primo.

Approssima LRU, ma puo' non rispettare l'uso reale dei dati.

Implementazione tipica:

```text
coda circolare
```

## LFU - Least Frequently Used

Rimuove il blocco meno frequentemente usato.

Richiede un contatore di accessi per ciascun blocco.

E' piu' complesso da implementare in hardware.

Problema:

```text
un blocco usato molte volte in passato puo' restare in cache anche se non viene piu' usato
```

## MRU - Most Recently Used

Sostituisce il blocco piu' recentemente usato.

E' raro nelle cache CPU tradizionali, ma puo' avere senso in pattern in cui i dati appena usati non verranno riutilizzati presto.
