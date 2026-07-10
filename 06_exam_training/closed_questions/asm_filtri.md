# Domande chiuse - ASM MIPS

Fonte: `Esercitazione3-ASM.pdf`. Affidabilita: alta.

## Registri simbolici

### Domanda
Quale numero di registro corrisponde a `$t0`?

- [ ] 0
- [ ] 4
- [x] 8
- [ ] 16

Fonte: `Esercitazione3-ASM.pdf`

---

## Registri `$t` e `$s`

### Domanda
I registri `$t` in MIPS sono:

- [x] temporanei non salvati dalla procedura chiamata
- [ ] salvati sempre dalla procedura chiamata
- [ ] usati solo per return address
- [ ] riservati al kernel

Fonte: `Lezione6-ProcStack-2025.pdf`

---

### Domanda
Se il chiamante vuole conservare il valore di un registro `$t` dopo una chiamata a procedura, chi deve salvarlo?

- [x] il chiamante
- [ ] la procedura chiamata sempre
- [ ] il linker
- [ ] il loader

Fonte: `Lezione6-ProcStack-2025.pdf`

---

### Domanda
I registri `$s` sono:

- [ ] temporanei non salvati
- [x] saved temporaries che la procedura chiamata deve preservare se li usa
- [ ] registri argomento
- [ ] registri syscall

Fonte: `Lezione6-ProcStack-2025.pdf`

---

## Procedure - Lezione6

### Domanda
Una procedura foglia e' una procedura che:

- [ ] non ritorna mai
- [x] non chiama altre procedure
- [ ] non usa registri
- [ ] usa sempre lo stack

Fonte: `Lezione6-ProcStack-2025.pdf`

---

### Domanda
Una procedura non foglia deve salvare `$ra` perche':

- [ ] `$ra` contiene sempre zero
- [x] una nuova `jal` sovrascrive `$ra`
- [ ] `jr $ra` cancella `$ra`
- [ ] `$ra` e' un registro `$t`

Fonte: `Lezione6-ProcStack-2025.pdf`

---

## Stack - Lezione6

### Domanda
Lo stack MIPS cresce verso:

- [ ] indirizzi piu' alti
- [x] indirizzi piu' bassi
- [ ] il text segment
- [ ] il registro `$zero`

Fonte: `Lezione6-ProcStack-2025.pdf`

---

### Domanda
Per allocare 24 byte sullo stack si usa:

- [x] `addi $sp, $sp, -24`
- [ ] `addi $sp, $sp, 24`
- [ ] `sw $sp, 24($sp)`
- [ ] `jr $sp`

Fonte: `Lezione6-ProcStack-2025.pdf`

---

### Domanda
Per liberare 24 byte dallo stack si usa:

- [ ] `addi $sp, $sp, -24`
- [x] `addi $sp, $sp, 24`
- [ ] `lw $sp, 24($sp)`
- [ ] `jal $sp`

Fonte: `Lezione6-ProcStack-2025.pdf`

---

### Domanda
Nel frame di stack mostrato a lezione, `$sp` punta:

- [x] alla prima parola del frame
- [ ] all'ultima parola del frame
- [ ] sempre a `$ra`
- [ ] sempre al text segment

Fonte: `Lezione6-ProcStack-2025.pdf`

---

### Domanda
Nel frame di stack mostrato a lezione, `$fp` punta:

- [ ] alla prima parola del frame
- [x] all'ultima parola del frame
- [ ] al registro `$zero`
- [ ] alla syscall corrente

Fonte: `Lezione6-ProcStack-2025.pdf`

---

## Esercizio min array

### Domanda
Nell'esercizio finale, `min_array` e' una procedura non foglia perche':

- [ ] usa `$v0`
- [ ] stampa su schermo
- [x] chiama `min2numeri`
- [ ] non usa stack

Fonte: `Lezione6-ProcStack-2025.pdf`

---

### Domanda
Nell'esercizio finale, `min2numeri` riceve i due interi in:

- [x] `$a0` e `$a1`
- [ ] `$v0` e `$v1`
- [ ] `$sp` e `$fp`
- [ ] `$ra` e `$zero`

Fonte: `Lezione6-ProcStack-2025.pdf`

---

## Procedure - Lezione5

### Domanda
Cosa fa l'istruzione `jal nome_procedura`?

- [ ] Salta alla procedura senza modificare registri
- [x] Salta alla procedura e salva in `$ra` l'indirizzo di ritorno
- [ ] Ritorna dalla procedura
- [ ] Salva `$sp` in memoria

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Quale indirizzo viene salvato in `$ra` da `jal`?

- [ ] L'indirizzo della procedura chiamata
- [x] L'indirizzo dell'istruzione successiva alla `jal`
- [ ] Sempre 0
- [ ] Il contenuto di `$sp`

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Quale istruzione si usa tipicamente per tornare da una procedura?

- [ ] `jal main`
- [ ] `j $ra`
- [x] `jr $ra`
- [ ] `syscall`

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Quali registri si usano convenzionalmente per passare i parametri a una procedura?

- [ ] `$v0-$v1`
- [x] `$a0-$a3`
- [ ] `$ra-$sp`
- [ ] `$zero-$at`

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Quali registri si usano convenzionalmente per restituire risultati?

- [x] `$v0-$v1`
- [ ] `$a0-$a3`
- [ ] `$s0-$s7`
- [ ] `$k0-$k1`

Fonte: `Lezione5-Procedure-2025.pdf`

---

## Syscall - Lezione5

### Domanda
Per eseguire una syscall MIPS bisogna mettere il codice della chiamata in:

- [ ] `$a0`
- [x] `$v0`
- [ ] `$ra`
- [ ] `$sp`

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Qual e' il codice della syscall `print_int`?

- [x] 1
- [ ] 4
- [ ] 5
- [ ] 10

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Qual e' il codice della syscall `print_string`?

- [ ] 1
- [x] 4
- [ ] 8
- [ ] 17

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Per `print_string`, il parametro in `$a0` e':

- [ ] il valore numerico da stampare
- [x] l'indirizzo della stringa
- [ ] il return address
- [ ] il codice della syscall

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Per `print_int`, il parametro in `$a0` e':

- [x] il valore intero da stampare
- [ ] l'indirizzo della stringa
- [ ] il codice ASCII del terminatore
- [ ] il contenuto di `$ra`

Fonte: `Lezione5-Procedure-2025.pdf`

---

## Stringhe - Lezione5

### Domanda
Una stringa dichiarata con `.asciiz` termina con:

- [ ] `\n`
- [x] `\0`
- [ ] `EOF`
- [ ] `0xFFFFFFFF`

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Per scorrere una stringa carattere per carattere si incrementa il puntatore di:

- [x] 1 byte
- [ ] 2 byte
- [ ] 4 byte
- [ ] 8 byte

Fonte: `Lezione5-Procedure-2025.pdf`

---

### Domanda
Quale istruzione e' adatta a leggere un singolo carattere/byte da una stringa?

- [ ] `lw`
- [x] `lb`
- [ ] `sw`
- [ ] `jal`

Fonte: `Lezione5-Procedure-2025.pdf`

---

## Linguaggi e toolchain

### Domanda
Quale linguaggio e' direttamente comprensibile dal calcolatore?

- [ ] Linguaggio C
- [ ] Linguaggio Assembly
- [x] Linguaggio macchina
- [ ] Linguaggio Java

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
Cosa fa l'assembler?

- [ ] Traduce linguaggio macchina in C
- [x] Traduce assembly in linguaggio macchina / file oggetto
- [ ] Carica il programma in memoria
- [ ] Esegue il programma

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
Cosa fa il linker?

- [ ] Traduce mnemonici in binario
- [x] Combina file oggetto e librerie risolvendo riferimenti
- [ ] Inizializza il Program Counter a ogni istruzione
- [ ] Esegue una syscall

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
Cosa fa il loader?

- [ ] Scrive il codice sorgente
- [ ] Crea la tabella dei simboli
- [x] Carica l'eseguibile in memoria e prepara l'esecuzione
- [ ] Traduce `li` in `lui` e `ori`

Fonte: `Lezione4-ASM-2025.pdf`

---

## Assembler

### Domanda
Perche' l'assembler e' detto traduttore a due passi?

- [ ] perche' ogni istruzione dura due cicli
- [ ] perche' traduce prima in C e poi in binario
- [x] perche' deve gestire riferimenti in avanti e costruire la tabella dei simboli
- [ ] perche' usa due processori

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
Una pseudoistruzione e':

- [ ] una istruzione macchina eseguita direttamente dal processore
- [x] una istruzione assembly senza corrispondente macchina diretta, tradotta dall'assembler
- [ ] una direttiva di memoria
- [ ] un registro speciale

Fonte: `Lezione4-ASM-2025.pdf`

---

## Registri - Lezione4 ASM1

### Domanda
Quale registro MIPS contiene sempre la costante 0?

- [x] `$zero`
- [ ] `$at`
- [ ] `$gp`
- [ ] `$ra`

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
Quale registro e' lo stack pointer?

- [ ] `$gp`
- [x] `$sp`
- [ ] `$fp`
- [ ] `$ra`

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
Quale registro contiene il return address?

- [ ] `$sp`
- [ ] `$fp`
- [ ] `$gp`
- [x] `$ra`

Fonte: `Lezione4-ASM-2025.pdf`

---

## Direttive

### Domanda
Le direttive dell'assemblatore:

- [ ] corrispondono sempre a istruzioni macchina
- [x] non corrispondono a istruzioni macchina
- [ ] vengono eseguite dalla ALU
- [ ] sono sempre jump

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
Quale direttiva indica il segmento dati?

- [x] `.data`
- [ ] `.text`
- [ ] `.globl`
- [ ] `.word`

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
Quale direttiva inizializza valori in word successive?

- [ ] `.data`
- [ ] `.byte`
- [x] `.word`
- [ ] `.text`

Fonte: `Lezione4-ASM-2025.pdf`

---

## Costanti e pseudoistruzioni

### Domanda
Quale istruzione carica un immediato nei 16 bit alti di un registro?

- [ ] `ori`
- [ ] `addi`
- [x] `lui`
- [ ] `move`

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
La pseudoistruzione `li $s0, 4000000` puo' essere tradotta usando:

- [ ] solo `add`
- [ ] solo `sub`
- [x] `lui` e `ori`
- [ ] `j` e `jr`

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
La pseudoistruzione `move $t0, $t1` puo' essere tradotta in:

- [ ] `j $t1`
- [x] `add $t0, $zero, $t1`
- [ ] `lw $t0, 0($t1)`
- [ ] `lui $t0, $t1`

Fonte: `Lezione4-ASM-2025.pdf`

---

### Domanda
Quale numero di registro corrisponde a `$s0`?

- [ ] 8
- [ ] 10
- [x] 16
- [ ] 31

Fonte: `Esercitazione3-ASM.pdf`

---

## Label / memoria

### Domanda
Cosa fa `la $t1, numeri`?

- [ ] carica in `$t1` il primo valore dell'array
- [x] carica in `$t1` l'indirizzo della label `numeri`
- [ ] salva `$t1` in memoria
- [ ] azzera `$t1`

Fonte: `Esercitazione3-ASM.pdf`

---

### Domanda
Cosa fa `lw $t0, numeri`?

- [x] carica in `$t0` la word all'indirizzo associato alla label `numeri`
- [ ] carica in `$t0` l'indirizzo della label `numeri`
- [ ] salva `$t0` nella label `numeri`
- [ ] salta alla label `numeri`

Fonte: `Esercitazione3-ASM.pdf`

---

## Array

### Domanda
Per passare alla word successiva in memoria bisogna incrementare il puntatore di:

- [ ] 1 byte
- [ ] 2 byte
- [x] 4 byte
- [ ] 8 byte

Fonte: `Esercitazione3-ASM.pdf`

---

## Cicli

### Domanda
Nel ciclo che deve scrivere i valori `8,7,6,5,4,3,2,1,0`, quale condizione permette di uscire solo dopo aver scritto anche 0?

- [ ] uscire quando il contatore e' maggiore di 0
- [ ] uscire quando il contatore e' uguale a 0
- [x] uscire quando il contatore e' minore di 0
- [ ] uscire sempre

Fonte: `Esercitazione3-ASM.pdf`

---

## Procedure

### Domanda
Cosa fa `jal procedura`?

- [ ] salta alla procedura senza modificare registri
- [x] salta alla procedura e salva in `$ra` l'indirizzo di ritorno
- [ ] ritorna al chiamante
- [ ] salva `$sp` nello stack

Fonte: `Esercitazione3-ASM.pdf`

---

### Domanda
Cosa fa `jr $ra`?

- [ ] chiama una procedura
- [x] salta all'indirizzo contenuto in `$ra`
- [ ] salva `$ra` nello stack
- [ ] carica un valore immediato

Fonte: `Esercitazione3-ASM.pdf`

---

### Domanda
Perche' una procedura non foglia deve salvare `$ra` nello stack?

- [ ] perche' `$ra` contiene sempre 0
- [ ] perche' `$ra` non puo' essere letto
- [x] perche' una nuova `jal` sovrascrive `$ra`
- [ ] perche' `jr $ra` modifica `$sp`

Fonte: `Esercitazione3-ASM.pdf`
