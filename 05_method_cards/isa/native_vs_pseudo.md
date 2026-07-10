# Method card - Istruzioni native vs pseudoistruzioni MIPS

Fonte: `Esercitazione2-ISA.pdf`, esercizio 14. Affidabilita: alta.

## Idea

Non tutte le istruzioni che si scrivono in assembly sono istruzioni macchina native. Alcune sono pseudoistruzioni, cioe scorciatoie accettate dall'assembler e tradotte in una o piu istruzioni native.

## Esempi di pseudoistruzioni

```mips
li
move
```

## Azzerare un registro senza `li`

Per azzerare `$2`:

```mips
add $2, $zero, $zero
```

oppure:

```mips
and $2, $2, $zero
```

## Copiare un registro senza `move`

Per copiare `$2` in `$1`:

```mips
add $1, $2, $zero
```

## Trappola da esame

Se la traccia chiede una istruzione nativa, non usare `li` o `move`.

## Pseudoistruzioni frequenti viste in esercitazione ASM

Fonte aggiuntiva: `Esercitazione3-ASM.pdf`.

Possibili pseudoistruzioni o istruzioni estese a seconda del simulatore/subset:

```mips
li
la
move
blt
bgt
bgtz
bltz
bgez
blez
beqz
bnez
mul
```

Non tutte vanno vietate sempre: dipende dalla traccia.

Se la traccia chiede istruzioni native, non usare `li` e `move`, e controllare anche branch comodi come `blt`/`bgt`.

Se invece il materiale ufficiale usa queste istruzioni, conservarle ma segnalarle come possibili pseudoistruzioni o istruzioni estese.

## Definizione ufficiale di pseudoistruzione

Fonte aggiuntiva: `Lezione4-ASM-2025.pdf`, slide 20.

Una pseudoistruzione e' una istruzione assembly che non ha una corrispondente istruzione macchina diretta.

L'assembler la traduce in una sequenza di istruzioni macchina/native.

## Esempi ufficiali

### `li`

```mips
li $s0, 4000000
```

puo' essere tradotta in:

```mips
lui $s0, 0x003d
ori $s0, $s0, 0x0900
```

### `move`

```mips
move $t0, $t1
```

puo' essere tradotta in:

```mips
add $t0, $zero, $t1
```
