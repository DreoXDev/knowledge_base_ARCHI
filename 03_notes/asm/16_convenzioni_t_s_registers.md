# Convenzioni sui registri `$t` e `$s`

Fonte: `Lezione6-ProcStack-2025.pdf`, slide 3. Affidabilita: alta.

## Problema

Quando una procedura viene chiamata, puo' usare registri per fare i propri calcoli.

La domanda e':

```text
Il chiamante puo' aspettarsi che i registri abbiano lo stesso valore dopo la chiamata?
```

La risposta dipende dal tipo di registro.

## Registri `$t`: temporanei non salvati

I registri `$t` sono temporary.

Convenzione:

- la procedura chiamata puo' usarli liberamente;
- il chiamante non puo' aspettarsi di ritrovarli invariati dopo una chiamata;
- se il chiamante vuole conservarli, deve salvarli prima della `jal`.

Quindi:

```text
$t = caller-saved
```

cioe' salvati dal chiamante se servono ancora.

## Registri `$s`: saved temporaries

I registri `$s` sono saved temporaries.

Convenzione:

- il chiamante ha diritto di aspettarsi che siano invariati dopo la chiamata;
- se la procedura chiamata usa registri `$s`, deve salvarli all'inizio;
- deve ripristinarli prima di tornare.

Quindi:

```text
$s = callee-saved
```

cioe' salvati dalla procedura chiamata.

## Dove si salvano?

Sullo stack.

Esempio:

```mips
addi $sp, $sp, -4
sw   $s0, 0($sp)

# uso di $s0

lw   $s0, 0($sp)
addi $sp, $sp, 4
jr   $ra
```

## Regola da esame

- `$t`: se servono al chiamante dopo la chiamata, li salva il chiamante.
- `$s`: se li usa la procedura chiamata, li salva e ripristina la procedura chiamata.

