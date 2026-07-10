# Method card - Procedure, `jal`, `jr`, `$ra`, stack

Fonte: `Esercitazione3-ASM.pdf`, esercizi 7 e 8.

## Chiamata

```mips
jal procedura
```

- salta a `procedura`;
- salva in `$ra` l'indirizzo dell'istruzione successiva.

## Ritorno

```mips
jr $ra
```

- salta all'indirizzo contenuto in `$ra`.

## Procedura foglia

Non chiama altre procedure.

Di solito non deve salvare `$ra`, se non lo modifica con altre `jal`.

## Procedura non foglia

Chiama altre procedure.

Deve salvare `$ra` prima della `jal`:

```mips
addi $sp, $sp, -4
sw   $ra, 0($sp)

jal altra

lw   $ra, 0($sp)
addi $sp, $sp, 4
jr   $ra
```

## Regola breve

Ogni `jal` sovrascrive `$ra`.

## Procedura base senza stack

Schema:

```mips
main:
    # prepara parametri
    ...
    jal procedura
    # usa risultato in $v0
    ...

procedura:
    # usa $a0-$a3
    # mette risultato in $v0-$v1
    jr $ra
```

Se la procedura non chiama altre procedure, puo' non salvare `$ra`.

## Caller-saved e callee-saved

### Registri `$t`

I registri `$t` non sono salvati dalla procedura chiamata.

Se il chiamante vuole conservarli, deve salvarli prima della `jal`.

### Registri `$s`

I registri `$s` devono essere preservati dalla procedura chiamata.

Se la procedura usa `$s0-$s7`, deve salvarli all'inizio e ripristinarli alla fine.

## Procedura non foglia

Se una procedura chiama un'altra procedura, deve salvare `$ra`, perche' la nuova `jal` lo sovrascrive.

## Stack frame

Schema:

```mips
addi $sp, $sp, -frame_size
sw   $ra, offset($sp)
sw   $fp, offset($sp)
...
# corpo procedura
lw   $ra, offset($sp)
lw   $fp, offset($sp)
addi $sp, $sp, frame_size
jr   $ra
```
