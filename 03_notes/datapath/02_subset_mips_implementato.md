# Sottoinsieme MIPS implementato nel datapath

Fonte: `Cap5_Datapath.pdf`, sezione 5.1.

## Istruzioni considerate

Il capitolo costruisce un datapath per un sottoinsieme base di MIPS.

### Memory-reference

```mips
lw
sw
```

### Arithmetic-logical R-type

```mips
add
sub
and
or
slt
```

### Branch

```mips
beq
```

### Jump

```mips
j
```

## Istruzioni non incluse nel subset iniziale

Il subset non include:

- shift;
- multiply;
- divide;
- floating point;
- molte altre istruzioni intere.

## Perche basta questo subset

Questo subset e' sufficiente per mostrare i principi fondamentali:

- instruction fetch;
- register read;
- ALU operation;
- memory access;
- register write-back;
- branch decision;
- PC update;
- control signals.

## Sottoinsieme indicato nella Lezione 4

La lezione considera un processore MIPS che esegue:

### Istruzioni aritmetico-logiche

```mips
add
sub
and
or
slt
```

### Istruzioni di interazione con la memoria

```mips
lw
sw
```

### Istruzioni di salto / control-flow

```mips
beq
j
```

Queste classi sono sufficienti per introdurre i componenti principali del datapath e i segnali di controllo.
