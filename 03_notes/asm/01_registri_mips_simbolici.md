# Registri MIPS simbolici usati negli esercizi ASM

Fonte: `Esercitazione3-ASM.pdf`. Affidabilita: alta.

Fonte aggiuntiva: `Lezione4-ASM-2025.pdf`, slide 14.

## Convenzioni assembly: nomi e usi dei registri

| Nome simbolico | Numero | Uso |
|---|---:|---|
| `$zero` | 0 | costante 0 |
| `$at` | 1 | assembler temporary |
| `$v0-$v1` | 2-3 | functions and expressions evaluation |
| `$a0-$a3` | 4-7 | arguments |
| `$t0-$t7` | 8-15 | temporaries |
| `$s0-$s7` | 16-23 | saved temporaries |
| `$t8-$t9` | 24-25 | temporaries |
| `$k0-$k1` | 26-27 | reserved for OS kernel |
| `$gp` | 28 | global pointer |
| `$sp` | 29 | stack pointer |
| `$fp` | 30 | frame pointer |
| `$ra` | 31 | return address |

Questi registri sono usati da assembler, compilatore e sistema operativo secondo convenzioni precise. Se si programma in assembly, vanno trattati con cautela.

Fonte aggiuntiva: `Lezione6-ProcStack-2025.pdf`, slide 2.

Dal punto di vista hardware i registri sono generali o specializzati, ma il significato pratico dipende dalle convenzioni software rispettate da assembler, compilatore, sistema operativo e programmatori.

## Registri temporanei

| Nome | Numero | Binario |
|---|---:|---|
| `$t0` | `$8` | `01000` |
| `$t1` | `$9` | `01001` |
| `$t2` | `$10` | `01010` |
| `$t3` | `$11` | `01011` |
| `$t5` | `$13` | `01101` |
| `$t6` | `$14` | `01110` |
| `$t7` | `$15` | `01111` |

## Registri saved

| Nome | Numero | Binario |
|---|---:|---|
| `$s0` | `$16` | `10000` |
| `$s1` | `$17` | `10001` |
| `$s2` | `$18` | `10010` |
| `$s3` | `$19` | `10011` |
| `$s4` | `$20` | `10100` |

## Registri per procedure

| Nome | Uso |
|---|---|
| `$a0` | primo argomento |
| `$a1` | secondo argomento |
| `$v0` | valore di ritorno / codice syscall |
| `$ra` | return address |
| `$sp` | stack pointer |

## Registro zero

```mips
$zero
```

Contiene sempre 0.

Esempi:

```mips
add $s0, $zero, $zero   # inizializza $s0 a 0
add $1, $2, $zero       # copia $2 in $1
```
