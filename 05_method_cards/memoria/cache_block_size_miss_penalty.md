# Method card - Block size e miss penalty

Fonte: `GerarchieDiMemorieCache_1.pdf` e `GerarchieDiMemorieCache_2.pdf`.

## Blocco piu' grande

Pro:

```text
sfrutta localita spaziale
```

Contro:

```text
aumenta miss penalty
riduce numero blocchi disponibili se cache fissa
```

## Formula mentale

```text
miss_penalty = latenza prima parola + trasferimento resto blocco
```
