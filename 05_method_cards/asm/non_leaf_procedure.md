# Method card - Procedura non foglia

Fonte: `Lezione6-ProcStack-2025.pdf`, slide 4 e 14-15.

## Definizione

Una procedura non foglia chiama almeno un'altra procedura.

## Problema

La chiamata:

```mips
jal altra_procedura
```

sovrascrive `$ra`.

Quindi la procedura non foglia perde l'indirizzo di ritorno al proprio chiamante, se non lo salva.

## Soluzione

Salvare `$ra` sullo stack prima della nuova `jal` e ripristinarlo prima del ritorno.

```mips
addi $sp, $sp, -4
sw   $ra, 0($sp)

jal altra_procedura

lw   $ra, 0($sp)
addi $sp, $sp, 4
jr   $ra
```

## Esempio

`min_array` e' non foglia perche' chiama `min2numeri`.

`min2numeri` e' foglia perche' non chiama altre procedure.

