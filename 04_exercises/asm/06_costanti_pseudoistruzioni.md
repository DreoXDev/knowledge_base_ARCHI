# Esercizio ASM - Costanti a 32 bit e pseudoistruzioni

Fonte: `Lezione4-ASM-2025.pdf`, slide 19-20. Affidabilita: alta.

## Traccia

Caricare in `$s0` il valore:

```text
4000000
```

senza usare `li`.

## Soluzione

```text
4000000 = 0x003D0900
```

Quindi:

```mips
lui $s0, 0x003d
ori $s0, $s0, 0x0900
```

## Stato dei registri

Dopo `lui`:

```text
$s0 = 0x003D0000
```

Dopo `ori`:

```text
$s0 = 0x003D0900
```

## Pseudoistruzione equivalente

```mips
li $s0, 4000000
```

L'assembler la puo' tradurre nella sequenza precedente.

## Altro esempio: `move`

```mips
move $t0, $t1
```

equivalente a:

```mips
add $t0, $zero, $t1
```

