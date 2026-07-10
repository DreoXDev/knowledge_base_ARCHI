# Procedure MIPS: `jal`, `jr`, `$ra` e stack

Fonte: `Esercitazione3-ASM.pdf`, esercizi 7 e 8. Affidabilita: alta.

Fonte aggiuntiva: `Lezione5-Procedure-2025.pdf`, slide 2-6 e 11.

## Flusso di controllo tra chiamante e procedura

Una procedura e' un blocco di codice richiamabile da un altro punto del programma.

Il flusso generale e':

```text
chiamante
  -> call
procedura chiamata
  -> return
chiamante, istruzione successiva alla call
```

Sia la chiamata sia il ritorno sono salti.

La domanda fondamentale e':

```text
a quale indirizzo bisogna tornare dopo l'esecuzione della procedura?
```

In MIPS questo viene gestito con `jal` e `$ra`.

## `jal`

```mips
jal procedura
```

fa due cose:

1. mette nel PC l'indirizzo della procedura;
2. salva in `$ra` l'indirizzo dell'istruzione successiva alla `jal`.

`jal` significa jump and link.

L'indirizzo salvato in `$ra` e':

```text
indirizzo della jal + 4
```

cioe' l'indirizzo dell'istruzione successiva alla `jal`.

`$ra` e' il registro 31.

## `jr $ra`

```mips
jr $ra
```

ritorna al chiamante saltando all'indirizzo contenuto in `$ra`.

`jr` significa jump register.

La forma generale e':

```mips
jr registro
```

e salta all'indirizzo contenuto nel registro indicato.

L'uso tipico per il ritorno da procedura e':

```mips
jr $ra
```

In questo modo il controllo torna all'istruzione successiva alla `jal` che aveva chiamato la procedura.

## I 6 passi di una procedura

1. Mettere i parametri in un luogo accessibile alla procedura.
2. Trasferire il controllo alla procedura.
3. Acquisire risorse per l'esecuzione.
4. Eseguire il compito richiesto.
5. Mettere il risultato in un luogo accessibile al chiamante.
6. Restituire il controllo al punto di partenza.

## Procedura foglia

Una procedura foglia non chiama altre procedure.

Se non chiama altre procedure, puo' non dover salvare `$ra` nello stack.

```mips
calcola:
    ...
    jr $ra
```

## Procedure annidate

Se una procedura chiama un'altra procedura con `jal`, il registro `$ra` viene sovrascritto.

Quindi prima di chiamare un'altra procedura bisogna salvare `$ra` nello stack:

```mips
addi $sp, $sp, -4
sw   $ra, 0($sp)

jal altra_procedura

lw   $ra, 0($sp)
addi $sp, $sp, 4
jr   $ra
```

## Stack pointer

Lo stack cresce verso indirizzi piu' bassi.

Per allocare una word:

```mips
addi $sp, $sp, -4
```

Per liberarla:

```mips
addi $sp, $sp, 4
```

## Parametri e ritorno

Convenzioni usate nell'esercitazione:

- `$a0`, `$a1`: parametri;
- `$v0`: risultato;
- `$ra`: indirizzo di ritorno;
- `$sp`: stack pointer.

## Regola da ricordare

Ogni `jal` sovrascrive `$ra`.

## Problemi aperti introdotti dalla lezione

La lezione introduce anche problemi che saranno risolti con stack e convenzioni:

- cosa succede se una procedura chiama un'altra procedura?
- una nuova `jal` sovrascrive `$ra`;
- cosa succede con procedure ricorsive?
- se una procedura usa registri, cosa succede ai valori del chiamante?
- dove stanno le variabili locali?
- serve uno stack frame.

## Procedure foglia e non foglia

Fonte aggiuntiva: `Lezione6-ProcStack-2025.pdf`, slide 4.

### Procedura foglia

Una procedura foglia non chiama altre procedure.

Se non usa registri `$s` e non chiama altre procedure, spesso non ha bisogno di salvare `$ra`.

### Procedura non foglia

Una procedura non foglia chiama altre procedure.

Poiche' ogni `jal` sovrascrive `$ra`, una procedura non foglia deve salvare `$ra` prima di chiamare un'altra procedura e ripristinarlo prima del ritorno.

Schema:

```mips
procedura_non_foglia:
    addi $sp, $sp, -4
    sw   $ra, 0($sp)

    jal altra_procedura

    lw   $ra, 0($sp)
    addi $sp, $sp, 4
    jr   $ra
```

## Perche serve salvare `$ra`?

Se `A` chiama `B` e `B` chiama `C`, la `jal C` sovrascrive `$ra`.

Senza salvataggio, `B` perderebbe l'indirizzo per tornare correttamente ad `A`.
