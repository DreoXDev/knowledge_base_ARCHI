# Domande chiuse - ISA

## I-type e immediati

Fonte: `Lezione2-ISA2-2025.pdf`. Affidabilita: alta.

### Domanda

In MIPS, quanti bit sono riservati all'immediato in una istruzione I-type?

- [ ] 5
- [ ] 6
- [x] 16
- [ ] 32

### Domanda

Qual e' il range rappresentabile da un immediato signed su 16 bit in complemento a 2?

- [ ] 0 ... 65535
- [x] -32768 ... 32767
- [ ] -32767 ... 32768
- [ ] -65536 ... 65535

### Domanda

In `lw $10, 4($8)`, quale registro contiene l'indirizzo base?

- [ ] `$10`
- [x] `$8`
- [ ] `$4`
- [ ] `$0`

### Domanda

In `sw $10, 4($8)`, quale registro contiene il dato da scrivere in memoria?

- [x] `$10`
- [ ] `$8`
- [ ] `$4`
- [ ] `$0`

### Domanda

Gli offset delle istruzioni `lw`/`sw` sono espressi in:

- [x] byte
- [ ] word
- [ ] bit
- [ ] registri

### Domanda

Quale campo non e' presente nel formato I-type?

- [ ] opcode
- [ ] rs
- [ ] rt
- [x] funct

### Domanda

Quale istruzione trasferisce una word dalla memoria a un registro?

- [x] `lw`
- [ ] `sw`
- [ ] `add`
- [ ] `slt`

### Domanda

Quale istruzione trasferisce una word da un registro alla memoria?

- [ ] `lw`
- [x] `sw`
- [ ] `addi`
- [ ] `sub`

### Domanda

Se una variabile word e' a offset 56, tre word piu avanti corrisponde a quale offset?

- [ ] 59
- [ ] 60
- [x] 68
- [ ] 72

## J-type / jump

Fonte: `Lezione3-ISA3-2025.pdf`. Affidabilita: alta.

### Domanda

Quanti bit ha il campo address nel formato J-type MIPS?

- [ ] 16
- [ ] 21
- [x] 26
- [ ] 32

### Domanda

Qual e' l'opcode dell'istruzione `j`?

- [ ] `000000`
- [ ] `000001`
- [x] `000010`
- [ ] `000101`

### Domanda

Perche nel formato J-type si aggiungono due zeri a destra all'indirizzo?

- [ ] perche gli indirizzi sono sempre pari
- [x] perche le istruzioni sono allineate a word, quindi gli ultimi 2 bit sono `00`
- [ ] perche il formato J-type ha solo 24 bit
- [ ] perche il PC e' sempre zero

## Branch / PC-relative

Fonte: `Lezione3-ISA3-2025.pdf`. Affidabilita: alta.

### Domanda

Quale formula descrive il target di un branch MIPS?

- [ ] `target = CA + offset`
- [ ] `target = CA + offset * 4`
- [x] `target = CA + 4 + offset * 4`
- [ ] `target = PC * 4 + offset`

### Domanda

In `bne $s0, $s1, Exit`, cosa rappresenta `Exit`?

- [ ] un registro
- [ ] un opcode
- [x] una etichetta tradotta dall'assembler in uno spiazzamento
- [ ] un valore immediato sempre positivo

### Domanda

Quale modalita di indirizzamento usa tipicamente un branch condizionato MIPS?

- [ ] Register addressing
- [ ] Base addressing
- [x] PC-relative addressing
- [ ] Immediate addressing puro

## Addressing modes

Fonte: `Lezione3-ISA3-2025.pdf`. Affidabilita: alta.

### Domanda

Quale modalita di indirizzamento usa `lw $t0, 8($s0)`?

- [ ] Immediate addressing
- [ ] Register addressing
- [x] Base addressing
- [ ] Pseudodirect addressing

### Domanda

Quale modalita di indirizzamento usa `j Exit`?

- [ ] Base addressing
- [ ] PC-relative addressing
- [x] Pseudodirect addressing
- [ ] Register addressing

## Esercitazione 2 ISA - Assembly e decodifica

Fonte: `Esercitazione2-ISA.pdf`. Affidabilita: alta.

### Domanda

Un'istruzione MIPS assemblata occupa:

- [ ] 8 bit
- [ ] 16 bit
- [x] 32 bit
- [ ] dipende dall'istruzione

### Domanda

La stringa assembly `j xx`, se rappresentata in ASCII con 4 caratteri, occupa:

- [ ] 4 bit
- [ ] 8 bit
- [ ] 16 bit
- [x] 32 bit

### Domanda

Se l'opcode di un'istruzione MIPS e' `001000`, l'istruzione e':

- [ ] `add`
- [x] `addi`
- [ ] `lw`
- [ ] `j`

### Domanda

Se l'opcode e' 0 in una istruzione MIPS R-type, per identificare l'operazione specifica bisogna guardare:

- [ ] `rs`
- [ ] `rt`
- [ ] `rd`
- [x] `funct`

### Domanda

L'istruzione `lw $4, 0($29)` usa:

- [ ] register addressing
- [x] base addressing
- [ ] pseudodirect addressing
- [ ] PC-relative addressing

### Domanda

In un accesso a una word 14 parole dopo un indirizzo base, l'offset in byte e':

- [ ] 14
- [ ] 28
- [x] 56
- [ ] 64

### Domanda

Nel formato J-type il campo target e' lungo:

- [ ] 16 bit
- [x] 26 bit
- [ ] 28 bit
- [ ] 32 bit

### Domanda

Nel calcolo dell'indirizzo di una `j target`, perche vengono aggiunti due zeri finali?

- [ ] perche MIPS usa solo indirizzi pari
- [x] perche le istruzioni sono allineate a multipli di 4 byte
- [ ] perche il target e' signed
- [ ] perche il PC viene azzerato

### Domanda

L'opcode di `beq` e':

- [ ] `000000`
- [ ] `000010`
- [x] `000100`
- [ ] `000101`

### Domanda

Quale tra queste e' una pseudoistruzione MIPS?

- [ ] `add`
- [ ] `and`
- [x] `move`
- [ ] `sub`

### Domanda

Quale istruzione nativa puo copiare `$2` in `$1`?

- [ ] `move $1, $2`
- [x] `add $1, $2, $zero`
- [ ] `li $1, $2`
- [ ] `j $2`
