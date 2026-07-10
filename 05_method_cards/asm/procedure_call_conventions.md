# Method card - Convenzioni chiamata procedura MIPS

Fonte: `Lezione5-Procedure-2025.pdf`, slide 3-6.

## Parametri

Usare:

```text
$a0, $a1, $a2, $a3
```

## Risultati

Usare:

```text
$v0, $v1
```

## Chiamata

```mips
jal procedura
```

## Ritorno

```mips
jr $ra
```

## `$ra`

`jal` salva in `$ra` l'indirizzo dell'istruzione successiva alla `jal`.

## Passaggio per valore

```mips
lw $a0, 0($t0)
```

carica un dato.

## Passaggio per indirizzo

```mips
la $a0, stringa
```

carica un indirizzo.

