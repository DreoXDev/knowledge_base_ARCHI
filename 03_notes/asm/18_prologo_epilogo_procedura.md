# Prologo ed epilogo di procedura MIPS

Fonte: `Lezione6-ProcStack-2025.pdf`, slide 9-11. Affidabilita: alta.

## Cosa deve fare il chiamante prima della chiamata

Prima di chiamare una procedura, il chiamante deve:

1. impostare gli argomenti nei registri `$a0-$a3`;
2. mettere eventuali altri argomenti in memoria o nello stack;
3. salvare eventualmente `$a0-$a3` e `$t0-$t9` se vuole conservarli;
4. chiamare la procedura con:

```mips
jal nome_procedura
```

## Cosa deve fare la procedura chiamata all'inizio

Appena chiamata, la procedura deve:

1. allocare il suo stack frame:

```mips
addi $sp, $sp, -dimensione_frame
```

2. salvare i registri che deve preservare:
   - `$s0-$s7` se li usa;
   - `$fp`;
   - `$ra` se chiama altre procedure;
3. settare il frame pointer, se usato.

## Cosa deve fare la procedura chiamata alla fine

Prima di tornare, la procedura deve:

1. mettere il valore di ritorno in `$v0` / `$v1`;
2. ripristinare i registri salvati;
3. liberare lo stack frame:

```mips
addi $sp, $sp, dimensione_frame
```

4. tornare con:

```mips
jr $ra
```

## Regola sintetica

```text
prologo = alloca frame + salva registri
epilogo = ripristina registri + libera frame + jr $ra
```

