# Cheatsheet - Assembly MIPS e catena programmativa

Fonte: Lezioni ASM, Esercitazione 3 ASM, Esercitazione 4 Catena programmativa, domande Mega ricorrenti. Affidabilita: alta; usare come risposta rapida per filtri chiusi e aperte del primo parziale.

## Registri MIPS da sapere a memoria

| Nome           | Numero | Uso                                        |
| -------------- | -----: | ------------------------------------------ |
| `$zero` / `$0` |      0 | costante zero                              |
| `$at` / `$1`   |      1 | riservato assemblatore, pseudoistruzioni   |
| `$v0-$v1`      |    2-3 | valori di ritorno, codice syscall in `$v0` |
| `$a0-$a3`      |    4-7 | primi 4 argomenti                          |
| `$t0-$t7`      |   8-15 | temporanei caller-saved                    |
| `$s0-$s7`      |  16-23 | saved callee-saved                         |
| `$t8-$t9`      |  24-25 | temporanei                                 |
| `$k0-$k1`      |  26-27 | kernel                                     |
| `$gp`          |     28 | global pointer                             |
| `$sp`          |     29 | stack pointer                              |
| `$fp`          |     30 | frame pointer                              |
| `$ra`          |     31 | return address                             |

Tip: se una domanda chiede `jr $31`, significa `jr $ra`.

## Formato R-type per codifica/decodifica

```text
op rs rt rd shamt funct
6  5  5  5  5     6
```

Ordine assembly:

```asm
add rd, rs, rt
sub rd, rs, rt
slt rd, rs, rt
```

Ordine binario:

```text
rs rt rd
```

Funct frequenti:

| Istruzione | funct |
|---|---|
| `add` | `100000` |
| `sub` | `100010` |
| `and` | `100100` |
| `or` | `100101` |
| `slt` | `101010` |
| `jr` | `001000` |

Esempio Mega:

```asm
sub $s0, $s4, $s1
```

Campi:

```text
op=000000 rs=$s4=10100 rt=$s1=10001 rd=$s0=10000 shamt=00000 funct=100010
```

Risultato:

```text
000000 10100 10001 10000 00000 100010
0000 0010 1001 0001 1000 0000 0010 0010
```

## I-type e load/store

Formato:

```text
op rs rt immediate
6  5  5  16
```

Regola:

- `lw rt, offset(rs)`: `rt` riceve il dato, `rs` e' base.
- `sw rt, offset(rs)`: `rt` contiene il dato da scrivere, `rs` e' base.
- offset in byte, non in word.

Opcode frequenti:

| Istruzione | opcode |
|---|---|
| `addi` | `001000` |
| `andi` | `001100` |
| `lw` | `100011` |
| `sw` | `101011` |
| `beq` | `000100` |
| `bne` | `000101` |

## Branch e jump

Branch:

```text
target = PC + 4 + (offset << 2)
offset = (target - (PC + 4)) / 4
```

Jump:

```text
target = {PC+4[31:28], address, 00}
```

Domanda tipica: perche 26 bit di `j` raggiungono 2^28 locazioni di byte?

Risposta: il campo da 26 bit viene shiftato a sinistra di 2 perche le istruzioni sono allineate a word; i 4 bit alti vengono dal PC. Quindi identifica 2^28 byte dentro la stessa regione da 256 MiB.

## Pseudoistruzioni

Definizione da dire quasi a memoria:

> Le pseudoistruzioni non sono implementate direttamente dall'hardware. L'assemblatore le traduce in una o piu istruzioni native MIPS, eventualmente usando `$at`.

Esempi:

```asm
move $t0, $t1   -> add $t0, $t1, $zero
li $t0, imm16   -> ori/addi $t0, $zero, imm
li $t0, imm32   -> lui + ori
```

Risposta chiusa ricorrente:

- A ciascuna pseudoistruzione corrisponde una o piu istruzioni macchina.
- Non e' sempre piu veloce.
- Impiega le risorse delle istruzioni native in cui viene tradotta.

## Segmenti, label e direttive

Direttive:

- `.data`: segmento dati.
- `.text`: segmento codice.
- `.word`: parola da 32 bit.
- `.byte`: byte.
- `.ascii`: stringa senza terminatore.
- `.asciiz`: stringa con terminatore `\0`.
- `.space n`: riserva `n` byte.
- `.globl label`: rende simbolo visibile ad altri moduli.
- `.extern label n`: riferimento esterno di dimensione `n`.

Tip per indirizzi nel data segment:

1. Parti dall'indirizzo base.
2. Conta byte occupati da ogni direttiva.
3. `.asciiz` aggiunge 1 byte.
4. `.ascii` non aggiunge terminatore.
5. `.word` occupa 4 byte.

Esempio:

```asm
.data 0x10010000
ciao:  .asciiz "Ciao Ciao."
mamma: .ascii "Mamma"
t:     .space 6
eol:   .asciiz "1"
```

`"Ciao Ciao."` = 10 caratteri + `\0` = 11 byte. `"Mamma"` = 5 byte. Quindi `t = 0x10010010`, `eol = 0x10010016`.

## Procedure e stack

Chiamata:

```asm
jal proc     # salva PC+4 in $ra e salta
jr $ra       # ritorna
```

Regola d'oro:

- procedura foglia: se non chiama altre procedure, spesso non deve salvare `$ra`;
- procedura non foglia: deve salvare `$ra`, perche ogni `jal` lo sovrascrive.

Caller/callee:

- caller-saved: `$t`, il chiamante salva cio' che vuole conservare;
- callee-saved: `$s`, la procedura chiamata salva e ripristina se li usa.

Stack:

```asm
addi $sp, $sp, -N
sw   $ra, offset($sp)
sw   $s0, offset($sp)
...
lw   $s0, offset($sp)
lw   $ra, offset($sp)
addi $sp, $sp, N
jr   $ra
```

## Syscall minime

| Servizio     | `$v0` | Argomento               | Risultato |
| ------------ | ----: | ----------------------- | --------- |
| print_int    |     1 | `$a0` valore            | -         |
| print_string |     4 | `$a0` indirizzo stringa | -         |
| read_int     |     5 | -                       | `$v0`     |
| exit         |    10 | -                       | -         |

## Catena programmativa

Ordine:

```text
linguaggio alto livello -> compilatore -> assembly -> assemblatore -> object file -> linker -> eseguibile -> loader -> programma in memoria
```

Componenti:

- compilatore: da programma alto livello ad assembly;
- assemblatore: da assembly a object file, crea symbol table e relocation info;
- linker: unisce object file/librerie, risolve riferimenti esterni, produce eseguibile;
- loader: carica eseguibile in memoria e prepara l'esecuzione;
- debugger: supporta osservazione, breakpoint, stato registri/memoria.

Object file contiene:

- header;
- text segment;
- data segment;
- relocation information;
- symbol table;
- debugging information.

Executable file:

- stesso tipo di struttura generale;
- riferimenti risolti;
- relocation non piu necessaria nello stesso modo.

## Risposte aperte modello

### Assemblatore

L'assemblatore prende in input il file assembly prodotto dal compilatore o scritto dal programmatore. Traduce istruzioni simboliche in codice macchina, costruisce la symbol table, gestisce label e riferimenti in avanti, produce un object file con text, data, relocation information, symbol table e debugging information.

### Linker

Il linker prende object file e librerie, risolve riferimenti esterni, riloca indirizzi assoluti e produce un eseguibile senza unresolved references. Gli input sono predisposti dall'assemblatore e dalle librerie; l'output viene poi caricato dal loader.

### Loader

Il loader prende l'eseguibile, lo carica in memoria, inizializza quanto necessario per l'esecuzione e trasferisce il controllo al programma.

## Errori tipici da evitare

- Confondere `rs`, `rt`, `rd` nell'R-type.
- Dire che una pseudoistruzione e' hardware.
- Dimenticare che `jal` sovrascrive `$ra`.
- Dire che `.ascii` aggiunge `\0`: lo fa `.asciiz`.
- Calcolare offset `lw/sw` in word invece che in byte.
- Nel branch usare `PC` invece di `PC+4`.

## Collegamenti

- [[05_method_cards/asm/toolchain]]
- [[05_method_cards/asm/symbol_table_two_pass]]
- [[05_method_cards/asm/stack_frame]]
- [[05_method_cards/asm/procedure_stack]]
- [[05_method_cards/asm/lw_la_labels]]
- [[05_method_cards/isa/native_vs_pseudo]]
- [[04_exercises/asm/11_catena_programmativa]]
