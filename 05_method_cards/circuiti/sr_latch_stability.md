# Method card - Stabilita S-R latch

Fonte: `SR-Latch.ppsx`.

## Procedura

Dato un caso `S`, `R`, `Old_Q`:

1. identifica se e' hold/reset/set/proibito;
2. determina `Q` finale;
3. determina `Q'`;
4. verifica se `Q' = NOT(Q)`;
5. se si, lo stato e' valido;
6. se no, e' configurazione proibita.

## Casi

```text
S=0,R=0 -> mantiene Old_Q
S=0,R=1 -> Q=0, Q'=1
S=1,R=0 -> Q=1, Q'=0
S=1,R=1 -> Q=0, Q'=0, non valido
```

## Frase da esame

La configurazione `S=1,R=1` in un latch NOR e' non valida perche' porta entrambe le uscite a 0, violando la complementarieta tra `Q` e `Q'`.
