# Lezione 3 ISA3 - Jump, branch e if/else

Fonte: `Lezione3-ISA3-2025.pdf`, slide 13. Affidabilita: alta.

## Esercizio ufficiale - Traduzione if/else

### Testo

```c
if (i == j)
    f = g + h;
else
    f = g - h;
```

Assunzioni:

```text
f -> $s0
g -> $s1
h -> $s2
i -> $s3
j -> $s4
indirizzo prima istruzione = 80000
```

### Soluzione assembly

```mips
bne  $s3, $s4, ELSE
add  $s0, $s1, $s2
j    EXIT
ELSE:
sub  $s0, $s1, $s2
EXIT:
...
```

### Spiegazione

- `bne $s3, $s4, ELSE` salta all'else se `i != j`.
- Se `i == j`, il branch non viene preso e si esegue `f = g + h`.
- Dopo il ramo then serve `j EXIT` per saltare oltre l'else.
- Nel ramo else si esegue `f = g - h`.

## Indirizzi

```text
80000: bne  $s3, $s4, ELSE
80004: add  $s0, $s1, $s2
80008: j    EXIT
80012: ELSE: sub $s0, $s1, $s2
80016: EXIT
```

## Campi delle istruzioni

```text
bne: op=5, rs=19, rt=20, offset=2
add: op=0, rs=17, rt=18, rd=16, shamt=0, funct=32
j:   op=2, address=20004
sub: op=0, rs=17, rt=18, rd=16, shamt=0, funct=34
```

## Perche offset branch = 2

Per `bne`:

```text
CA = 80000
PC dopo fetch = CA + 4 = 80004
target ELSE = 80012
BranchAddr = (80012 - 80004) / 4 = 8 / 4 = 2
```

Quindi l'offset del branch e' `2`.

## Perche address jump = 20004

Per `j EXIT`:

```text
target EXIT = 80016
jump word address = target / 4 = 80016 / 4 = 20004
```

Quindi il campo address e' `20004` in base 10.

Nel formato J-type si salva il word address, non l'indirizzo byte completo.

