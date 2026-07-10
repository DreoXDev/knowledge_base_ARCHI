# Method card - Cache overview

Fonte: `GerarchieDiMemorieCache_1.pdf`.

## Perche' gerarchia

```text
vicino CPU = veloce, piccolo, costoso
lontano CPU = lento, grande, economico
```

## Localita

- temporale: riuso dello stesso dato dopo poco;
- spaziale: uso di dati con indirizzi vicini.

## Definizioni

```text
hit = dato presente
miss = dato assente
miss_rate = 1 - hit_rate
```

## Cache

La cache e' il livello tra CPU e memoria principale ed e' generalmente trasparente al programmatore.
