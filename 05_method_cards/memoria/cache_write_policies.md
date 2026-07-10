# Method card - Politiche di scrittura cache

Fonte: `GerarchieDiMemorieCache_2.pdf`.

## Write-through

```text
scrive cache + livello inferiore
```

Pro: semplice e coerente.

Contro: piu' traffico e scritture alla velocita del livello inferiore.

## Write-back

```text
scrive solo cache
memoria aggiornata al rimpiazzo se dirty = 1
```

Pro: meno traffico.

Contro: serve dirty bit e gestione piu' complessa.

## Write miss

```text
write allocate -> carica in cache e scrive
no-write allocate -> scrive sotto senza caricare
```

Combinazioni tipiche:

```text
write-back + write allocate
write-through + no-write allocate
```
