# Accesso in scrittura nella cache

Fonte: `GerarchieDiMemorieCache_2.pdf`, A.A. 2025-2026.

## Problema

Scrivere un dato nella cache puo' creare incoerenza se non vengono aggiornati i livelli inferiori della gerarchia di memoria.

## Soluzioni principali

- write-through;
- write-back;
- write buffer;
- strategie per write miss:
  - write allocate;
  - no-write allocate.

## Write-through

Nel write-through, i dati sono scritti:

- nel blocco della cache;
- nel blocco del livello inferiore.

Vantaggi:

- semplice da implementare;
- mantiene la coerenza delle informazioni nella gerarchia.

Svantaggi:

- le scritture avvengono alla velocita della memoria inferiore;
- diminuiscono le prestazioni;
- aumenta il traffico sul bus.

## Write-back

Nel write-back, la scrittura aggiorna solo la cache.

Il livello inferiore viene aggiornato quando il blocco viene sostituito.

Serve un dirty bit per sapere se il blocco e' stato modificato.

Vantaggi:

- meno traffico verso memoria;
- scritture piu' veloci quando il dato e' in cache;
- molte scritture consecutive sullo stesso blocco causano una sola scrittura in RAM.

Svantaggi:

- maggiore complessita;
- cache e memoria possono essere temporaneamente incoerenti;
- se il blocco dirty viene rimpiazzato, bisogna scriverlo in memoria;
- piu' delicato nei sistemi multi-core.

## Write buffer

Il write buffer e' interposto tra cache e memoria di livello inferiore.

Il processore scrive i dati sia nella cache sia nel write buffer.

Il controller della memoria scrive il contenuto del write buffer in memoria.

Caratteristiche:

- gestione FIFO;
- numero tipico di elementi: 4;
- utile se la frequenza di scrittura e' molto minore di `1 / write cycle` della DRAM.

Se il buffer si satura, il processore deve aspettare il completamento delle scritture:

```text
write stall
```

## Write miss

Un write miss avviene quando si vuole scrivere in un indirizzo non presente in cache.

Strategie:

### Write allocate

Il blocco viene caricato in cache e poi si effettua la scrittura.

Tipicamente associato a:

```text
write-back + write allocate
```

### No-write allocate

Il blocco viene scritto direttamente nel livello inferiore senza essere trasferito in cache.

Tipicamente associato a:

```text
write-through + no-write allocate
```
