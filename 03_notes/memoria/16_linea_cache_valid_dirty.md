# Linea di cache, valid bit e dirty bit

Fonte: `GerarchieDiMemorieCache_1.pdf` e `GerarchieDiMemorieCache_2.pdf`, A.A. 2025-2026.

## Campi principali

Una linea di cache contiene:

- bit di validita;
- tag;
- dati.

Con write-back puo' contenere anche:

- dirty bit.

## Valid bit

Indica se il contenuto della linea e' valido.

All'inizio, dopo power-on o cache vuota:

```text
valid = N / 0
```

quindi il primo accesso a una linea vuota e' un miss.

Un accesso e' hit se:

```text
valid = 1
AND
tag_memorizzato = tag_richiesto
```

## Dirty bit

Il dirty bit non va confuso con il valid bit.

```text
dirty = 0 -> dati coerenti con la RAM
dirty = 1 -> dati modificati in cache e da scrivere in RAM prima del rimpiazzo
```

Quando una riga viene caricata dalla memoria:

```text
valid = 1
dirty = 0
```

Se la CPU modifica i dati nella cache:

```text
valid = 1
dirty = 1
```

Se la riga viene invalidata, il dirty bit non ha senso finche' la riga non torna valida.
