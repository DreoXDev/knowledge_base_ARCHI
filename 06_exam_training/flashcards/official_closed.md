# Flashcards - official_closed

Formato: domanda sul fronte, risposta sul retro. Provenienza sempre esplicita.

## FC-0001 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

La ALU e':

- la parte del processore che svolge operazioni aritmetico-logiche
- la memoria principale
- il registro del program counter
- il circuito che genera il clock

### Retro

Risposta: la parte del processore che svolge operazioni aritmetico-logiche

## FC-0002 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

La ALU e' composta principalmente da:

- circuiti combinatori
- soli circuiti sequenziali
- memoria RAM
- istruzioni assembly

### Retro

Risposta: circuiti combinatori

## FC-0003 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

Un full-adder a 1 bit ha in ingresso:

- solo `a` e `b`
- `a`, `b`, `CarryIn`
- solo `CarryOut`
- solo `Operation`

### Retro

Risposta: `a`, `b`, `CarryIn`

## FC-0004 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

Il `CarryOut` di un full-adder vale 1 quando:

- esattamente un ingresso vale 1
- almeno due tra `a`, `b`, `CarryIn` valgono 1
- tutti gli ingressi valgono 0
- il selettore vale 0

### Retro

Risposta: almeno due tra `a`, `b`, `CarryIn` valgono 1

## FC-0005 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

La formula semplificata del `CarryOut` e':

- `a*b + a*CarryIn + b*CarryIn`
- `a + b + CarryIn`
- `a XOR b`
- `NOT(a+b)`

### Retro

Risposta: `a*b + a*CarryIn + b*CarryIn`

## FC-0006 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

In complemento a 2, `a - b` puo' essere calcolato come:

- `a + (b' + 1)`
- `a + b`
- `a OR b`
- `a AND b`

### Retro

Risposta: `a + (b' + 1)`

## FC-0007 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

Per eseguire una sottrazione nella ALU bisogna tipicamente:

- invertire `b` e porre `CarryIn = 1`
- invertire `a` e porre `CarryIn = 0`
- usare solo AND
- azzerare il CarryOut

### Retro

Risposta: invertire `b` e porre `CarryIn = 1`

## FC-0008 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

In una ALU a 32 bit ripple carry:

- il CarryOut di un bit diventa il CarryIn del bit successivo
- tutti i carry sono ignorati
- ogni bit usa una memoria separata
- il carry viene generato solo dal bit 31

### Retro

Risposta: il CarryOut di un bit diventa il CarryIn del bit successivo

## FC-0009 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

Per De Morgan, `NOT(a OR b)` e' equivalente a:

- `NOT a AND NOT b`
- `NOT a OR NOT b`
- `a AND b`
- `a XOR b`

### Retro

Risposta: `NOT a AND NOT b`

## FC-0010 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

L'istruzione `slt rd, rs, rt` pone `rd = 1` se:

- `rs < rt`
- `rs = rt`
- `rs > rt`
- `rs OR rt = 1`

### Retro

Risposta: `rs < rt`

## FC-0011 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

Per implementare `slt`, la ALU puo' calcolare:

- `a - b`
- `a + b`
- `a AND b`
- `a XOR b`

### Retro

Risposta: `a - b`

## FC-0012 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

Per implementare `beq`, la ALU controlla se:

- il risultato di una sottrazione e' zero
- il risultato di una somma e' sempre positivo
- il CarryOut e' sempre 1
- il bit 0 e' uguale a 1

### Retro

Risposta: il risultato di una sottrazione e' zero

## FC-0013 - alu - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/alu_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/alu_filtri]].

### Fronte

Il segnale `Zero` della ALU vale 1 quando:

- tutti i bit del risultato sono 0
- almeno un bit del risultato e' 1
- il risultato e' negativo
- il CarryIn e' 1

### Retro

Risposta: tutti i bit del risultato sono 0

## FC-0014 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale numero di registro corrisponde a `$t0`?

- 0
- 4
- 8
- 16

### Retro

Risposta: 8

## FC-0015 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

I registri `$t` in MIPS sono:

- temporanei non salvati dalla procedura chiamata
- salvati sempre dalla procedura chiamata
- usati solo per return address
- riservati al kernel

### Retro

Risposta: temporanei non salvati dalla procedura chiamata

## FC-0016 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Se il chiamante vuole conservare il valore di un registro `$t` dopo una chiamata a procedura, chi deve salvarlo?

- il chiamante
- la procedura chiamata sempre
- il linker
- il loader

### Retro

Risposta: il chiamante

## FC-0017 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

I registri `$s` sono:

- temporanei non salvati
- saved temporaries che la procedura chiamata deve preservare se li usa
- registri argomento
- registri syscall

### Retro

Risposta: saved temporaries che la procedura chiamata deve preservare se li usa

## FC-0018 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Una procedura foglia e' una procedura che:

- non ritorna mai
- non chiama altre procedure
- non usa registri
- usa sempre lo stack

### Retro

Risposta: non chiama altre procedure

## FC-0019 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Una procedura non foglia deve salvare `$ra` perche':

- `$ra` contiene sempre zero
- una nuova `jal` sovrascrive `$ra`
- `jr $ra` cancella `$ra`
- `$ra` e' un registro `$t`

### Retro

Risposta: una nuova `jal` sovrascrive `$ra`

## FC-0020 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Lo stack MIPS cresce verso:

- indirizzi piu' alti
- indirizzi piu' bassi
- il text segment
- il registro `$zero`

### Retro

Risposta: indirizzi piu' bassi

## FC-0021 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Per allocare 24 byte sullo stack si usa:

- `addi $sp, $sp, -24`
- `addi $sp, $sp, 24`
- `sw $sp, 24($sp)`
- `jr $sp`

### Retro

Risposta: `addi $sp, $sp, -24`

## FC-0022 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Per liberare 24 byte dallo stack si usa:

- `addi $sp, $sp, -24`
- `addi $sp, $sp, 24`
- `lw $sp, 24($sp)`
- `jal $sp`

### Retro

Risposta: `addi $sp, $sp, 24`

## FC-0023 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Nel frame di stack mostrato a lezione, `$sp` punta:

- alla prima parola del frame
- all'ultima parola del frame
- sempre a `$ra`
- sempre al text segment

### Retro

Risposta: alla prima parola del frame

## FC-0024 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Nel frame di stack mostrato a lezione, `$fp` punta:

- alla prima parola del frame
- all'ultima parola del frame
- al registro `$zero`
- alla syscall corrente

### Retro

Risposta: all'ultima parola del frame

## FC-0025 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Nell'esercizio finale, `min_array` e' una procedura non foglia perche':

- usa `$v0`
- stampa su schermo
- chiama `min2numeri`
- non usa stack

### Retro

Risposta: chiama `min2numeri`

## FC-0026 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Nell'esercizio finale, `min2numeri` riceve i due interi in:

- `$a0` e `$a1`
- `$v0` e `$v1`
- `$sp` e `$fp`
- `$ra` e `$zero`

### Retro

Risposta: `$a0` e `$a1`

## FC-0027 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Cosa fa l'istruzione `jal nome_procedura`?

- Salta alla procedura senza modificare registri
- Salta alla procedura e salva in `$ra` l'indirizzo di ritorno
- Ritorna dalla procedura
- Salva `$sp` in memoria

### Retro

Risposta: Salta alla procedura e salva in `$ra` l'indirizzo di ritorno

## FC-0028 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale indirizzo viene salvato in `$ra` da `jal`?

- L'indirizzo della procedura chiamata
- L'indirizzo dell'istruzione successiva alla `jal`
- Sempre 0
- Il contenuto di `$sp`

### Retro

Risposta: L'indirizzo dell'istruzione successiva alla `jal`

## FC-0029 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale istruzione si usa tipicamente per tornare da una procedura?

- `jal main`
- `j $ra`
- `jr $ra`
- `syscall`

### Retro

Risposta: `jr $ra`

## FC-0030 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quali registri si usano convenzionalmente per passare i parametri a una procedura?

- `$v0-$v1`
- `$a0-$a3`
- `$ra-$sp`
- `$zero-$at`

### Retro

Risposta: `$a0-$a3`

## FC-0031 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quali registri si usano convenzionalmente per restituire risultati?

- `$v0-$v1`
- `$a0-$a3`
- `$s0-$s7`
- `$k0-$k1`

### Retro

Risposta: `$v0-$v1`

## FC-0032 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Per eseguire una syscall MIPS bisogna mettere il codice della chiamata in:

- `$a0`
- `$v0`
- `$ra`
- `$sp`

### Retro

Risposta: `$v0`

## FC-0033 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Qual e' il codice della syscall `print_int`?

- 1
- 4
- 5
- 10

### Retro

Risposta: 1

## FC-0034 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Qual e' il codice della syscall `print_string`?

- 1
- 4
- 8
- 17

### Retro

Risposta: 4

## FC-0035 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Per `print_string`, il parametro in `$a0` e':

- il valore numerico da stampare
- l'indirizzo della stringa
- il return address
- il codice della syscall

### Retro

Risposta: l'indirizzo della stringa

## FC-0036 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Per `print_int`, il parametro in `$a0` e':

- il valore intero da stampare
- l'indirizzo della stringa
- il codice ASCII del terminatore
- il contenuto di `$ra`

### Retro

Risposta: il valore intero da stampare

## FC-0037 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Una stringa dichiarata con `.asciiz` termina con:

- `\n`
- `\0`
- `EOF`
- `0xFFFFFFFF`

### Retro

Risposta: `\0`

## FC-0038 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Per scorrere una stringa carattere per carattere si incrementa il puntatore di:

- 1 byte
- 2 byte
- 4 byte
- 8 byte

### Retro

Risposta: 1 byte

## FC-0039 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale istruzione e' adatta a leggere un singolo carattere/byte da una stringa?

- `lw`
- `lb`
- `sw`
- `jal`

### Retro

Risposta: `lb`

## FC-0040 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale linguaggio e' direttamente comprensibile dal calcolatore?

- Linguaggio C
- Linguaggio Assembly
- Linguaggio macchina
- Linguaggio Java

### Retro

Risposta: Linguaggio macchina

## FC-0041 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Cosa fa l'assembler?

- Traduce linguaggio macchina in C
- Traduce assembly in linguaggio macchina / file oggetto
- Carica il programma in memoria
- Esegue il programma

### Retro

Risposta: Traduce assembly in linguaggio macchina / file oggetto

## FC-0042 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Cosa fa il linker?

- Traduce mnemonici in binario
- Combina file oggetto e librerie risolvendo riferimenti
- Inizializza il Program Counter a ogni istruzione
- Esegue una syscall

### Retro

Risposta: Combina file oggetto e librerie risolvendo riferimenti

## FC-0043 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Cosa fa il loader?

- Scrive il codice sorgente
- Crea la tabella dei simboli
- Carica l'eseguibile in memoria e prepara l'esecuzione
- Traduce `li` in `lui` e `ori`

### Retro

Risposta: Carica l'eseguibile in memoria e prepara l'esecuzione

## FC-0044 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Perche' l'assembler e' detto traduttore a due passi?

- perche' ogni istruzione dura due cicli
- perche' traduce prima in C e poi in binario
- perche' deve gestire riferimenti in avanti e costruire la tabella dei simboli
- perche' usa due processori

### Retro

Risposta: perche' deve gestire riferimenti in avanti e costruire la tabella dei simboli

## FC-0045 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Una pseudoistruzione e':

- una istruzione macchina eseguita direttamente dal processore
- una istruzione assembly senza corrispondente macchina diretta, tradotta dall'assembler
- una direttiva di memoria
- un registro speciale

### Retro

Risposta: una istruzione assembly senza corrispondente macchina diretta, tradotta dall'assembler

## FC-0046 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale registro MIPS contiene sempre la costante 0?

- `$zero`
- `$at`
- `$gp`
- `$ra`

### Retro

Risposta: `$zero`

## FC-0047 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale registro e' lo stack pointer?

- `$gp`
- `$sp`
- `$fp`
- `$ra`

### Retro

Risposta: `$sp`

## FC-0048 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale registro contiene il return address?

- `$sp`
- `$fp`
- `$gp`
- `$ra`

### Retro

Risposta: `$ra`

## FC-0049 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Le direttive dell'assemblatore:

- corrispondono sempre a istruzioni macchina
- non corrispondono a istruzioni macchina
- vengono eseguite dalla ALU
- sono sempre jump

### Retro

Risposta: non corrispondono a istruzioni macchina

## FC-0050 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale direttiva indica il segmento dati?

- `.data`
- `.text`
- `.globl`
- `.word`

### Retro

Risposta: `.data`

## FC-0051 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale direttiva inizializza valori in word successive?

- `.data`
- `.byte`
- `.word`
- `.text`

### Retro

Risposta: `.word`

## FC-0052 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale istruzione carica un immediato nei 16 bit alti di un registro?

- `ori`
- `addi`
- `lui`
- `move`

### Retro

Risposta: `lui`

## FC-0053 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

La pseudoistruzione `li $s0, 4000000` puo' essere tradotta usando:

- solo `add`
- solo `sub`
- `lui` e `ori`
- `j` e `jr`

### Retro

Risposta: `lui` e `ori`

## FC-0054 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

La pseudoistruzione `move $t0, $t1` puo' essere tradotta in:

- `j $t1`
- `add $t0, $zero, $t1`
- `lw $t0, 0($t1)`
- `lui $t0, $t1`

### Retro

Risposta: `add $t0, $zero, $t1`

## FC-0055 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Quale numero di registro corrisponde a `$s0`?

- 8
- 10
- 16
- 31

### Retro

Risposta: 16

## FC-0056 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Cosa fa `la $t1, numeri`?

- carica in `$t1` il primo valore dell'array
- carica in `$t1` l'indirizzo della label `numeri`
- salva `$t1` in memoria
- azzera `$t1`

### Retro

Risposta: carica in `$t1` l'indirizzo della label `numeri`

## FC-0057 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Cosa fa `lw $t0, numeri`?

- carica in `$t0` la word all'indirizzo associato alla label `numeri`
- carica in `$t0` l'indirizzo della label `numeri`
- salva `$t0` nella label `numeri`
- salta alla label `numeri`

### Retro

Risposta: carica in `$t0` la word all'indirizzo associato alla label `numeri`

## FC-0058 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Per passare alla word successiva in memoria bisogna incrementare il puntatore di:

- 1 byte
- 2 byte
- 4 byte
- 8 byte

### Retro

Risposta: 4 byte

## FC-0059 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Nel ciclo che deve scrivere i valori `8,7,6,5,4,3,2,1,0`, quale condizione permette di uscire solo dopo aver scritto anche 0?

- uscire quando il contatore e' maggiore di 0
- uscire quando il contatore e' uguale a 0
- uscire quando il contatore e' minore di 0
- uscire sempre

### Retro

Risposta: uscire quando il contatore e' minore di 0

## FC-0060 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Cosa fa `jal procedura`?

- salta alla procedura senza modificare registri
- salta alla procedura e salva in `$ra` l'indirizzo di ritorno
- ritorna al chiamante
- salva `$sp` nello stack

### Retro

Risposta: salta alla procedura e salva in `$ra` l'indirizzo di ritorno

## FC-0061 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Cosa fa `jr $ra`?

- chiama una procedura
- salta all'indirizzo contenuto in `$ra`
- salva `$ra` nello stack
- carica un valore immediato

### Retro

Risposta: salta all'indirizzo contenuto in `$ra`

## FC-0062 - asm - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/asm_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/asm_filtri]].

### Fronte

Perche' una procedura non foglia deve salvare `$ra` nello stack?

- perche' `$ra` contiene sempre 0
- perche' `$ra` non puo' essere letto
- perche' una nuova `jal` sovrascrive `$ra`
- perche' `jr $ra` modifica `$sp`

### Retro

Risposta: perche' una nuova `jal` sovrascrive `$ra`

## FC-0063 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In una cache direct-mapped con blocchi da 1 word e indirizzi alla word, l'indice si calcola come:

- `indirizzo % numero_blocchi_cache`
- `indirizzo / numero_blocchi_cache` senza resto
- `tag + offset`
- sempre 0

### Retro

Risposta: `indirizzo % numero_blocchi_cache`

## FC-0064 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In una cache direct-mapped con 32 blocchi da 1 word, quanti bit servono per l'indice?

- 3
- 4
- 5
- 32

### Retro

Risposta: 5

## FC-0065 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In una cache direct-mapped da 32 blocchi, gli indirizzi mappati nel blocco 13 soddisfano:

- `indirizzo % 32 = 13`
- `indirizzo % 13 = 32`
- `indirizzo / 32 = 13`
- `tag = 32`

### Retro

Risposta: `indirizzo % 32 = 13`

## FC-0066 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

L'indirizzo 301 e' mappato nel blocco 13 di una cache direct-mapped da 32 blocchi?

- si', perche' `301 % 32 = 13`
- no, perche' `301 % 32 = 45`
- si', perche' `301 % 64 = 13`
- no, perche' non e' binario

### Retro

Risposta: si', perche' `301 % 32 = 13`

## FC-0067 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

L'indirizzo 301 e' mappato nel blocco 13 di una cache direct-mapped da 64 blocchi?

- si'
- no, perche' `301 % 64 = 45`
- si', perche' `301 % 32 = 13`
- sempre si'

### Retro

Risposta: no, perche' `301 % 64 = 45`

## FC-0068 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In un indirizzo cache, il TAG e':

- la parte alta non usata per indice e offset
- sempre l'ultimo bit
- il bit di validita
- il contenuto del dato

### Retro

Risposta: la parte alta non usata per indice e offset

## FC-0069 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Con blocchi da 4 word e indirizzi al byte, quanti bit di offset servono?

- 2
- 3
- 4
- 8

### Retro

Risposta: 4

## FC-0070 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Con blocchi da 4 word e indirizzi alla word, quanti bit servono per selezionare la parola nel blocco?

- 1
- 2
- 4
- 8

### Retro

Risposta: 2

## FC-0071 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Cache direct-mapped da 16 blocchi, blocchi da 2 word, indirizzo alla word `301 = 100101101`: il TAG e':

- `1001`
- `0110`
- `1`
- `301`

### Retro

Risposta: `1001`

## FC-0072 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Cache direct-mapped, 32 word totali, blocchi da 4 word, indirizzi da 16 bit: i bit del TAG sono:

- 3
- 8
- 11
- 16

### Retro

Risposta: 11

## FC-0073 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Nell'esercizio con cache da 8 blocchi e sequenza `22,26,22,26,16,3,16,18,16`, la sequenza hit/miss e':

- `M, M, H, H, M, M, H, M, H`
- `M, H, M, H, M, H, M, H, M`
- sempre miss
- sempre hit

### Retro

Risposta: `M, M, H, H, M, M, H, M, H`

## FC-0074 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Nell'esercizio con blocchi da 4 word e sequenza `1,4,8,5,33,66,32,56,9,11,4,43,88,6,32`, il risultato e':

- `9 miss` e `6 hit`
- `6 miss` e `9 hit`
- solo hit
- solo miss

### Retro

Risposta: `9 miss` e `6 hit`

## FC-0075 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Nell'esercizio con ciclo ripetuto 10 volte sugli indirizzi `0,1,2,3,4`, con cache direct-mapped da 4 blocchi di 2 word, i miss totali sono:

- 1
- 2
- 3
- 10

### Retro

Risposta: 3

## FC-0076 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In MIPS, una cache direct-mapped da 64 KiB con blocchi da 4 word ha quanti bit di TAG?

- 12
- 16
- 18
- 32

### Retro

Risposta: 16

## FC-0077 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In MIPS, una cache direct-mapped da 16 KiB di dati con blocchi da 4 word ha quanti bit di TAG?

- 10
- 16
- 18
- 32

### Retro

Risposta: 18

## FC-0078 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Per calcolare la dimensione totale della cache bisogna includere:

- dati, tag e valid bit
- solo i dati
- solo il tag
- solo l'indice

### Retro

Risposta: dati, tag e valid bit

## FC-0079 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Nell'esercizio 9, la dimensione totale della cache e':

- 16 KiB esatti
- 147 Kibit circa 18 KiByte
- 64 KiB
- 32 bit

### Retro

Risposta: 147 Kibit circa 18 KiByte

## FC-0080 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In una cache fully-associative un blocco puo' essere caricato:

- in qualunque riga della cache
- solo nella riga con stesso indice
- solo nella riga zero
- solo se il tag e' nullo

### Retro

Risposta: in qualunque riga della cache

## FC-0081 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

LRU significa:

- Least Recently Used
- Last Register Used
- Load Recently Updated
- Least Random Unit

### Retro

Risposta: Least Recently Used

## FC-0082 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Nell'esercizio 12, la cache direct-mapped C1 produce:

- 9 miss e 0 hit
- 6 miss e 3 hit
- 3 miss e 6 hit
- solo hit

### Retro

Risposta: 9 miss e 0 hit

## FC-0083 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Nell'esercizio 12, la cache fully-associative con LRU produce:

- 9 miss e 0 hit
- 6 miss e 3 hit
- 3 miss e 6 hit
- solo miss

### Retro

Risposta: 6 miss e 3 hit

## FC-0084 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Se `P(hit)=0,75`, allora `P(miss)` e':

- 0,75
- 0,25
- 1,75
- 15

### Retro

Risposta: 0,25

## FC-0085 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Nell'esercizio 10, il numero medio di cicli per accesso alla memoria e':

- 5
- 7,5
- 15
- 20

### Retro

Risposta: 7,5

## FC-0086 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Nell'esercizio 11, la velocita media e':

- 100 milioni istr/sec
- 200 milioni istr/sec
- 600 milioni istr/sec
- 3 istr/sec

### Retro

Risposta: 200 milioni istr/sec

## FC-0087 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Una gerarchia di memoria serve per:

- combinare livelli con velocita, dimensione e costo diversi
- eliminare completamente la memoria centrale
- sostituire i registri con il disco
- rendere tutte le memorie identiche

### Retro

Risposta: combinare livelli con velocita, dimensione e costo diversi

## FC-0088 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Avvicinandosi alla CPU, in una gerarchia di memoria:

- aumenta la velocita e diminuisce la capacita
- diminuisce la velocita e aumenta la capacita
- aumenta sempre la capacita
- il costo per bit diventa nullo

### Retro

Risposta: aumenta la velocita e diminuisce la capacita

## FC-0089 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

La localita temporale indica che:

- un elemento usato ora tende a essere riusato dopo poco
- si accedono solo indirizzi lontani
- la cache non serve
- ogni accesso e' casuale

### Retro

Risposta: un elemento usato ora tende a essere riusato dopo poco

## FC-0090 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

La localita spaziale indica che:

- dopo un accesso si tende ad accedere a indirizzi vicini
- lo stesso dato non viene mai riusato
- i dati sono sempre sul disco
- il tag viene ignorato

### Retro

Risposta: dopo un accesso si tende ad accedere a indirizzi vicini

## FC-0091 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Il miss rate e':

- `1 - hit rate`
- sempre uguale a hit rate
- sempre 0
- il numero di bit del tag

### Retro

Risposta: `1 - hit rate`

## FC-0092 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In una cache direct mapped:

- ogni blocco di memoria corrisponde a una specifica locazione in cache
- ogni blocco puo' stare ovunque
- non esiste index
- non si usa il tag

### Retro

Risposta: ogni blocco di memoria corrisponde a una specifica locazione in cache

## FC-0093 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In una cache fully associative:

- ogni blocco puo' essere collocato in qualsiasi locazione della cache
- ogni blocco ha una sola locazione obbligata
- non serve cercare il blocco
- si usa sempre solo un comparatore

### Retro

Risposta: ogni blocco puo' essere collocato in qualsiasi locazione della cache

## FC-0094 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In una cache set associative:

- ogni blocco ha un numero fisso di possibili locazioni in un set
- ogni blocco puo' stare solo in una linea
- non esistono set
- non si usa mai LRU

### Retro

Risposta: ogni blocco ha un numero fisso di possibili locazioni in un set

## FC-0095 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Il tag serve a:

- verificare se il blocco in cache corrisponde al blocco richiesto
- selezionare il byte nella word
- indicare solo il valid bit
- contare i miss

### Retro

Risposta: verificare se il blocco in cache corrisponde al blocco richiesto

## FC-0096 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

L'index serve a:

- selezionare il blocco o la linea della cache
- selezionare il byte nella word
- indicare se il dato e' dirty
- calcolare il CPI

### Retro

Risposta: selezionare il blocco o la linea della cache

## FC-0097 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

L'offset serve a:

- selezionare byte o word specifica nel blocco
- scegliere la politica di sostituzione
- indicare il miss rate
- sostituire il tag

### Retro

Risposta: selezionare byte o word specifica nel blocco

## FC-0098 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

In direct mapped, se c'e' un conflict miss:

- si rimpiazza la linea corrispondente
- si sceglie tra tutte le linee
- si applica sempre LFU globale
- non si puo' caricare il blocco

### Retro

Risposta: si rimpiazza la linea corrispondente

## FC-0099 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

LRU sostituisce:

- il blocco usato meno recentemente
- il blocco piu' recentemente usato
- un blocco casuale
- il blocco piu' frequentemente usato

### Retro

Risposta: il blocco usato meno recentemente

## FC-0100 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

FIFO sostituisce:

- il blocco piu' vecchio, caricato per primo
- il blocco meno frequentemente usato
- il blocco piu' recente
- sempre il blocco con tag piu' alto

### Retro

Risposta: il blocco piu' vecchio, caricato per primo

## FC-0101 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

LFU sostituisce:

- il blocco meno frequentemente usato
- il blocco piu' recente
- il blocco caricato per primo
- un blocco casuale

### Retro

Risposta: il blocco meno frequentemente usato

## FC-0102 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

MRU sostituisce:

- il blocco piu' recentemente usato
- il blocco meno recentemente usato
- il blocco meno frequente
- il blocco con valid bit a 1

### Retro

Risposta: il blocco piu' recentemente usato

## FC-0103 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Write-through significa che:

- si scrive sia in cache sia nel livello inferiore
- si scrive solo in cache
- non si scrive mai
- si elimina il tag

### Retro

Risposta: si scrive sia in cache sia nel livello inferiore

## FC-0104 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Write-back richiede tipicamente:

- un dirty bit
- solo il Program Counter
- nessun bit aggiuntivo
- il registro Cause

### Retro

Risposta: un dirty bit

## FC-0105 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

Write allocate significa che in caso di write miss:

- il blocco viene caricato in cache e poi scritto
- si scrive solo in memoria inferiore senza caricare in cache
- si ignora la scrittura
- si usa sempre MRU

### Retro

Risposta: il blocco viene caricato in cache e poi scritto

## FC-0106 - cache - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/cache_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/cache_filtri]].

### Fronte

No-write allocate significa che in caso di write miss:

- si scrive direttamente nel livello inferiore senza trasferire il blocco in cache
- si carica sempre il blocco in cache
- si applica sempre LRU
- si aggiorna solo il valid bit

### Retro

Risposta: si scrive direttamente nel livello inferiore senza trasferire il blocco in cache

## FC-0107 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Una rete combinatoria e' una rete in cui le uscite dipendono:

- solo dagli ingressi attuali
- dagli ingressi attuali e dallo stato precedente
- solo dalla memoria
- dal clock

### Retro

Risposta: solo dagli ingressi attuali

## FC-0108 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Una rete sequenziale dipende anche da:

- solo ingressi attuali
- valori pregressi memorizzati
- solo porte AND
- solo segnali alti

### Retro

Risposta: valori pregressi memorizzati

## FC-0109 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Quali sono le porte fondamentali?

- AND, OR, NOT
- NAND, NOR, XOR
- Decoder, mux, PLA
- ALU, registri, memoria

### Retro

Risposta: AND, OR, NOT

## FC-0110 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

La porta XOR produce 1 quando:

- gli ingressi sono uguali
- gli ingressi sono diversi
- entrambi sono 0
- entrambi sono 1

### Retro

Risposta: gli ingressi sono diversi

## FC-0111 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Le porte universali indicate nella lezione sono:

- AND e OR
- NAND e NOR
- XOR e NOT
- decoder e mux

### Retro

Risposta: NAND e NOR

## FC-0112 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Un decoder con `n` ingressi ha:

- `n` uscite
- `2^n` uscite
- `log2(n)` uscite
- 1 uscita

### Retro

Risposta: `2^n` uscite

## FC-0113 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Un decoder 3-to-8 con input `101` attiva:

- Out_1
- Out_3
- Out_5
- Out_7

### Retro

Risposta: Out_5

## FC-0114 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Un multiplexer con `2^n` ingressi principali ha:

- `n` selettori
- `2^n` selettori
- nessun selettore
- una uscita per ingresso

### Retro

Risposta: `n` selettori

## FC-0115 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Un multiplexer e' anche detto:

- decoder
- selettore
- registro
- inverter

### Retro

Risposta: selettore

## FC-0116 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

In un mux 2-to-1 con `C = A*S' + B*S`, se `S=0` allora:

- C = A
- C = B
- C = 0
- C = 1

### Retro

Risposta: C = A

## FC-0117 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Una somma di prodotti e':

- OR di termini AND
- AND di termini OR
- XOR di decoder
- NOT di un mux

### Retro

Risposta: OR di termini AND

## FC-0118 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Nella somma di prodotti, quali righe della tabella di verita si considerano?

- righe con uscita 0
- righe con uscita 1
- solo la prima riga
- solo le righe con tutti gli input a 1

### Retro

Risposta: righe con uscita 1

## FC-0119 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Un register file che legge due valori e ne scrive uno ha quante uscite dati?

- 1
- 2
- 3
- 5

### Retro

Risposta: 2

## FC-0120 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Nel register file dell'esercitazione, se `Write = 0`:

- non viene scritto alcun registro
- viene sempre scritto `$0`
- viene scritto il registro indicato da `Write Register`
- vengono cancellati i registri letti

### Retro

Risposta: non viene scritto alcun registro

## FC-0121 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Nel register file, il segnale `Write` serve a:

- abilitare/disabilitare la scrittura
- scegliere l'ALU operation
- indicare il registro da leggere 1
- indicare la frequenza del clock

### Retro

Risposta: abilitare/disabilitare la scrittura

## FC-0122 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Un segnale di clock e':

- onda sinusoidale con periodo costante
- onda quadra con periodo non costante
- onda sinusoidale con periodo non costante
- onda quadra con periodo predeterminato e costante

### Retro

Risposta: onda quadra con periodo predeterminato e costante

## FC-0123 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Cosa viene misurato in Hertz?

- periodo del clock
- tempo tra due picchi
- valore massimo del segnale
- frequenza del clock

### Retro

Risposta: frequenza del clock

## FC-0124 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Un clock con periodo `0,02 microsecondi` ha frequenza:

- 5 MHz
- 50 MHz
- 100 MHz
- 500 MHz

### Retro

Risposta: 50 MHz

## FC-0125 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Un clock con periodo `10 ns` ha frequenza:

- 10 MHz
- 50 MHz
- 100 MHz
- 1000 MHz

### Retro

Risposta: 100 MHz

## FC-0126 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Nel coin locker, se lo stato e' `Locked` e l'input e' `Coin`, lo stato successivo e':

- Locked
- Unlocked
- Reset
- Coin

### Retro

Risposta: Unlocked

## FC-0127 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Nel coin locker, se lo stato e' `Unlocked` e l'input e' `Push`, lo stato successivo e':

- Locked
- Unlocked
- Push
- Coin

### Retro

Risposta: Locked

## FC-0128 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Nel controllo motore dell'esercizio 14, se `A=1` e `S=1`:

- prevale A e il motore si accende
- prevale S e il motore si spegne/resta spento
- lo stato e' indefinito
- il clock si ferma

### Retro

Risposta: prevale S e il motore si spegne/resta spento

## FC-0129 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Nella cassaforte dell'esercizio 15, la combinazione corretta e':

- `2 -> 5 -> 6`
- `2 -> 6 -> 5`
- `6 -> 2 -> 5`
- `5 -> 6 -> 2`

### Retro

Risposta: `2 -> 6 -> 5`

## FC-0130 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

In un minterm, se una variabile vale 0 nella tabella, nella funzione si scrive:

- negata
- diretta
- sempre esclusa
- sempre uguale a 1

### Retro

Risposta: negata

## FC-0131 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

La porta NOT puo' essere realizzata con sole NAND come:

- `NAND(x,x)`
- `NAND(x,0)`
- `NAND(0,0)`
- `NAND(x,y)`

### Retro

Risposta: `NAND(x,x)`

## FC-0132 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

La porta AND puo' essere realizzata con sole NAND come:

- `NAND(NAND(x,y), NAND(x,y))`
- `NAND(x,x)`
- `NAND(NAND(x,x), NAND(y,y))`
- `NAND(x,0)`

### Retro

Risposta: `NAND(NAND(x,y), NAND(x,y))`

## FC-0133 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

La porta OR puo' essere realizzata con sole NAND come:

- `NAND(NAND(x,x), NAND(y,y))`
- `NAND(x,y)`
- `NAND(NAND(x,y), NAND(x,y))`
- `NAND(0,0)`

### Retro

Risposta: `NAND(NAND(x,x), NAND(y,y))`

## FC-0134 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Nell'esercizio del display a 7 segmenti, se `input = 0` si accendono:

- i segmenti orizzontali
- i segmenti verticali
- tutti i segmenti
- solo il punto `h`

### Retro

Risposta: i segmenti orizzontali

## FC-0135 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

Nell'esercizio del display a 7 segmenti, il punto `h` e':

- sempre spento
- sempre acceso
- uguale a input
- uguale a not(input)

### Retro

Risposta: sempre spento

## FC-0136 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

La sequenza di uscita dell'esercizio 3 e':

- `[0,0,0,1]`
- `[0,1,1,1]`
- `[1,0,0,0]`
- `[1,1,1,0]`

### Retro

Risposta: `[0,1,1,1]`

## FC-0137 - circuiti - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/circuiti_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/circuiti_filtri]].

### Fronte

La sequenza di uscita dell'esercizio 4 e':

- `[0,0,0,1,0,1,1,1]`
- `[0,1,1,1,0,0,0,1]`
- `[1,0,0,0,1,0,0,0]`
- `[0,0,1,0,1,0,1,0]`

### Retro

Risposta: `[0,0,0,1,0,1,1,1]`

## FC-0138 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Il Program Counter contiene:

- l'indirizzo dell'istruzione corrente
- il risultato della ALU
- il dato letto dalla memoria
- il codice operativo dell'istruzione

### Retro

Risposta: l'indirizzo dell'istruzione corrente

## FC-0139 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel datapath multi-ciclo, rispetto al single-cycle, il ciclo di clock e':

- sempre piu' lungo
- piu' corto
- assente
- uguale al tempo dell'istruzione piu' lunga

### Retro

Risposta: piu' corto

## FC-0140 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, istruzioni diverse possono richiedere:

- sempre 1 ciclo
- numeri diversi di cicli
- solo 2 cicli
- nessun ciclo di clock

### Retro

Risposta: numeri diversi di cicli

## FC-0141 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel datapath multi-ciclo, i registri aggiuntivi servono a:

- memorizzare risultati intermedi tra cicli
- sostituire completamente il register file
- eliminare il PC
- evitare il clock

### Retro

Risposta: memorizzare risultati intermedi tra cicli

## FC-0142 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

`IR` significa:

- Instruction Register
- Immediate Register
- Internal Result
- Instruction Reset

### Retro

Risposta: Instruction Register

## FC-0143 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

`MDR` significa:

- Main Datapath Register
- Memory Data Register
- MIPS Decode Register
- Memory Destination Register

### Retro

Risposta: Memory Data Register

## FC-0144 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, il registro `ALUOut` contiene:

- sempre l'istruzione corrente
- l'output della ALU
- sempre il dato letto dalla memoria
- solo il valore del funct code

### Retro

Risposta: l'output della ALU

## FC-0145 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel passo di fetch multi-ciclo si eseguono:

- `IR <- M[PC]` e `PC <- PC + 4`
- `Reg[rd] <- ALUOut`
- `M[ALUOut] <- B`
- `PC <- IR[15:0]`

### Retro

Risposta: `IR <- M[PC]` e `PC <- PC + 4`

## FC-0146 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel passo di decode/register fetch si esegue anche:

- scrittura in memoria
- calcolo anticipato del branch target in `ALUOut`
- scrittura del risultato R-Type
- completamento del load

### Retro

Risposta: calcolo anticipato del branch target in `ALUOut`

## FC-0147 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, una istruzione `lw` richiede:

- 3 passi
- 4 passi
- 5 passi
- 1 passo

### Retro

Risposta: 5 passi

## FC-0148 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, una istruzione R-Type richiede:

- 3 passi
- 4 passi
- 5 passi
- 1 passo

### Retro

Risposta: 4 passi

## FC-0149 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, `beq` completa l'esecuzione in:

- 3 passi
- 4 passi
- 5 passi
- 6 passi

### Retro

Risposta: 3 passi

## FC-0150 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel passo 3 di una R-Type si esegue:

- `ALUOut <- A op B`
- `MDR <- M[ALUOut]`
- `PC <- jump target`
- `IR <- M[PC]`

### Retro

Risposta: `ALUOut <- A op B`

## FC-0151 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel passo 4 di una R-Type si esegue:

- `IR <- M[PC]`
- `Reg[IR[15:11]] <- ALUOut`
- `M[ALUOut] <- B`
- `PC <- ALUOut` sempre

### Retro

Risposta: `Reg[IR[15:11]] <- ALUOut`

## FC-0152 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel passo 5 di `lw` si esegue:

- `M[ALUOut] <- B`
- `Reg[IR[20:16]] <- MDR`
- `ALUOut <- A op B`
- `IR <- M[PC]`

### Retro

Risposta: `Reg[IR[20:16]] <- MDR`

## FC-0153 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, `IorD=0` significa:

- la memoria usa il PC come indirizzo
- la memoria usa ALUOut come indirizzo
- il PC viene scritto condizionatamente
- si scrive il register file

### Retro

Risposta: la memoria usa il PC come indirizzo

## FC-0154 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, `IorD=1` significa:

- la memoria usa il PC come indirizzo
- la memoria usa ALUOut come indirizzo
- l'ALU usa il registro B
- il register file scrive in rd

### Retro

Risposta: la memoria usa ALUOut come indirizzo

## FC-0155 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, `ALUSrcA=0` seleziona come primo operando ALU:

- PC
- A
- B
- MDR

### Retro

Risposta: PC

## FC-0156 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, `ALUSrcA=1` seleziona come primo operando ALU:

- PC
- A
- costante 4
- ALUOut

### Retro

Risposta: A

## FC-0157 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, `ALUSrcB=01` seleziona:

- B
- costante 4
- immediato esteso
- immediato esteso shiftato

### Retro

Risposta: costante 4

## FC-0158 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, `PCSource=10` seleziona:

- ALU output
- ALUOut branch target
- jump target
- MDR

### Retro

Risposta: jump target

## FC-0159 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, `PCWriteCond` scrive il PC:

- sempre
- solo se anche `Zero` e' attivo
- solo per `lw`
- solo se `RegWrite=1`

### Retro

Risposta: solo se anche `Zero` e' attivo

## FC-0160 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

La control unit multi-ciclo puo' essere rappresentata come:

- un circuito puramente combinatorio senza stato
- una FSM
- una ALU
- una data memory

### Retro

Risposta: una FSM

## FC-0161 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel circuito sequenziale per il controllo, lo state register memorizza:

- lo stato corrente
- il dato letto dalla memoria
- il campo immediate
- il risultato della ALU

### Retro

Risposta: lo stato corrente

## FC-0162 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Quale tra queste istruzioni e' aritmetico-logica nel subset considerato?

- `add`
- `lw`
- `sw`
- `beq`

### Retro

Risposta: `add`

## FC-0163 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Quale tra queste istruzioni e' memory-reference?

- `add`
- `lw`
- `beq`
- `j`

### Retro

Risposta: `lw`

## FC-0164 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Quale tra queste istruzioni e' control-flow?

- `sub`
- `or`
- `lw`
- `beq`

### Retro

Risposta: `beq`

## FC-0165 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Per realizzare un datapath, il primo passo e':

- stabilire il set di istruzioni da implementare
- scegliere casualmente i mux
- scrivere direttamente il codice assembly
- eliminare la control unit

### Retro

Risposta: stabilire il set di istruzioni da implementare

## FC-0166 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Durante il fetch, l'indirizzo dell'istruzione da leggere si trova in:

- PC
- ALUOut
- MDR
- RegWrite

### Retro

Risposta: PC

## FC-0167 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Durante il fetch, dopo la lettura dell'istruzione, il PC viene:

- decrementato di 4
- incrementato di 4
- azzerato
- copiato nel register file

### Retro

Risposta: incrementato di 4

## FC-0168 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel decode, il processore identifica il tipo di istruzione usando:

- opcode
- solo il PC
- solo MemWrite
- solo il dato letto dalla memoria

### Retro

Risposta: opcode

## FC-0169 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Se necessario, per identificare l'operazione specifica il processore usa anche:

- `PCSrc`
- funct code
- `MemtoReg`
- `Write data`

### Retro

Risposta: funct code

## FC-0170 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Per implementare il fetch servono:

- instruction memory, PC e adder
- solo data memory
- solo register file
- solo multiplexer

### Retro

Risposta: instruction memory, PC e adder

## FC-0171 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Per `lw` e `sw`, oltre a register file e ALU servono:

- solo il PC
- data memory e sign-extension unit
- solo shift left 2
- solo jump address

### Retro

Risposta: data memory e sign-extension unit

## FC-0172 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Per `beq`, il datapath usa la ALU per:

- scrivere sempre in memoria
- valutare la condizione del branch
- incrementare sempre il registro destinazione
- scegliere il campo funct

### Retro

Risposta: valutare la condizione del branch

## FC-0173 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel single-cycle, ogni istruzione viene eseguita:

- in un ciclo di clock
- in un numero variabile di cicli
- sempre in due cicli
- senza clock

### Retro

Risposta: in un ciclo di clock

## FC-0174 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Lo svantaggio principale del single-cycle indicato nella lezione e':

- impossibilita di eseguire `lw`
- spreco di tempo
- assenza di ALU
- impossibilita di usare il PC

### Retro

Risposta: spreco di tempo

## FC-0175 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multi-ciclo, istruzioni di tipo diverso:

- devono durare sempre un ciclo
- possono essere eseguite in un numero diverso di cicli
- non usano il clock
- non usano il datapath

### Retro

Risposta: possono essere eseguite in un numero diverso di cicli

## FC-0176 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

In MIPS, l'indirizzo sequenziale dell'istruzione successiva e':

- `PC + 1`
- `PC + 2`
- `PC + 4`
- `PC << 2`

### Retro

Risposta: `PC + 4`

## FC-0177 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Il register file MIPS ha numeri di registro larghi:

- 4 bit
- 5 bit
- 16 bit
- 32 bit

### Retro

Risposta: 5 bit

## FC-0178 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Perche' i numeri di registro sono larghi 5 bit?

- perche' le istruzioni sono lunghe 5 byte
- perche' ci sono 32 registri, cioe' `2^5`
- perche' il PC e' di 5 bit
- perche' ogni registro contiene 5 parole

### Retro

Risposta: perche' ci sono 32 registri, cioe' `2^5`

## FC-0179 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel datapath single-cycle, una istruzione viene eseguita:

- in un solo ciclo di clock
- sempre in cinque cicli
- solo in mezzo ciclo
- con una FSM di piu' stati

### Retro

Risposta: in un solo ciclo di clock

## FC-0180 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Perche' il datapath single-cycle usa instruction memory e data memory separate?

- perche' istruzioni e dati hanno sempre formato diverso
- perche' e' sempre meno costoso
- perche' in un ciclo puo' servire accedere sia all'istruzione sia ai dati
- perche' il register file non puo' essere letto

### Retro

Risposta: perche' in un ciclo puo' servire accedere sia all'istruzione sia ai dati

## FC-0181 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Per una istruzione R-format, `RegDst` vale:

- 0
- 1
- X sempre
- uguale a `Zero`

### Retro

Risposta: 1

## FC-0182 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Per una `lw`, `MemtoReg` deve selezionare:

- ALU result
- dato letto da data memory
- branch target
- PC+4

### Retro

Risposta: dato letto da data memory

## FC-0183 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Per una `sw`, `RegWrite` vale:

- 0
- 1
- X
- uguale a `MemRead`

### Retro

Risposta: 0

## FC-0184 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Per una `beq`, il segnale `Branch` vale:

- 0
- 1
- X
- sempre uguale a `RegWrite`

### Retro

Risposta: 1

## FC-0185 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Il segnale `PCSrc` per `beq` viene ottenuto da:

- `RegWrite AND MemRead`
- `Branch AND Zero`
- `ALUSrc OR MemtoReg`
- solo dal campo `funct`

### Retro

Risposta: `Branch AND Zero`

## FC-0186 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Il branch target address in MIPS si calcola come:

- `PC + offset`
- `PC + 4 + offset`
- `PC + 4 + (sign_extend(offset) << 2)`
- `PC << 2`

### Retro

Risposta: `PC + 4 + (sign_extend(offset) << 2)`

## FC-0187 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Per confrontare i registri in `beq`, la ALU esegue tipicamente:

- addizione
- sottrazione
- OR
- shift left 2

### Retro

Risposta: sottrazione

## FC-0188 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Il segnale `Zero` della ALU e' usato in `beq` per capire se:

- i due registri sono uguali
- il PC e' nullo
- la memoria e' vuota
- il registro destinazione e' `rd`

### Retro

Risposta: i due registri sono uguali

## FC-0189 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel datapath multicycle, `IR` indica:

- Instruction Register
- Immediate Register
- Internal RAM
- Instruction Reset

### Retro

Risposta: Instruction Register

## FC-0190 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel datapath multicycle, `MDR` conserva:

- il valore del PC
- il dato letto dalla memoria
- il codice ALUOp
- il branch target sempre

### Retro

Risposta: il dato letto dalla memoria

## FC-0191 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel multicycle, la control unit e' spesso rappresentata come:

- una sola porta AND
- una FSM
- una memoria dati
- un registro MIPS

### Retro

Risposta: una FSM

## FC-0192 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Una eccezione e':

- un evento sincrono generato all'interno del processore
- un evento asincrono generato sempre da I/O
- una normale istruzione di salto
- un registro del coprocessore 0

### Retro

Risposta: un evento sincrono generato all'interno del processore

## FC-0193 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Una interruzione e':

- un evento sempre causato da overflow
- un evento asincrono esterno al processore
- una istruzione non valida
- il contenuto del registro `EPC`

### Retro

Risposta: un evento asincrono esterno al processore

## FC-0194 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel modello MIPS della lezione, la causa dell'eccezione viene salvata in:

- `EPC`
- `Cause`
- `MDR`
- `ALUOut`

### Retro

Risposta: `Cause`

## FC-0195 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel modello multi-ciclo della lezione, quando avviene una eccezione si salva:

- `EPC <- PC + 4`
- `EPC <- PC - 4`
- `EPC <- MDR`
- `EPC <- ALUOut + 4`

### Retro

Risposta: `EPC <- PC - 4`

## FC-0196 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

L'indirizzo fisso dell'handler MIPS mostrato nella lezione e':

- `0x00400000`
- `0x10010000`
- `0x80000180`
- `0x00000030`

### Retro

Risposta: `0x80000180`

## FC-0197 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nel datapath con eccezioni, `PCSource=11` seleziona:

- il branch target in `ALUOut`
- il jump target
- l'output diretto della ALU
- l'indirizzo fisso dell'handler

### Retro

Risposta: l'indirizzo fisso dell'handler

## FC-0198 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Il registro CP0 numero 14 e':

- `Cause`
- `Status`
- `EPC`
- `BadVAddr`

### Retro

Risposta: `EPC`

## FC-0199 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Il registro CP0 numero 13 e':

- `EPC`
- `BadVAddr`
- `Cause`
- `MDR`

### Retro

Risposta: `Cause`

## FC-0200 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Il codice `AdEL` indica:

- address error in load o instruction fetch
- arithmetic overflow
- syscall
- breakpoint

### Retro

Risposta: address error in load o instruction fetch

## FC-0201 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Il codice `Ov` indica:

- address error in store
- arithmetic overflow
- reserved instruction
- hardware interrupt

### Retro

Risposta: arithmetic overflow

## FC-0202 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nell'esempio di overflow della lezione, dopo l'eccezione il `PC` vale:

- `0x00400030`
- `0x80000180`
- `0x10010003`
- `0x00000000`

### Retro

Risposta: `0x80000180`

## FC-0203 - datapath - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/datapath_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/datapath_filtri]].

### Fronte

Nell'esercizio con `lw $t2, 3($t0)` e `$t0 = 0x10010000`, `BadVAddr` vale:

- `0x10010000`
- `0x10010004`
- `0x10010003`
- `0x0040002c`

### Retro

Risposta: `0x10010003`

## FC-0204 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel contesto dei sistemi informatici, l'Input/Output riguarda:

- l'interazione tra CPU e periferiche esterne
- solo la comunicazione tra registri
- solo l'esecuzione di istruzioni aritmetiche
- solo la cache

### Retro

Risposta: l'interazione tra CPU e periferiche esterne

## FC-0205 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il common bus collega:

- processore, memoria e periferiche
- solo ALU e registri
- solo CPU e clock
- solo memoria e cache

### Retro

Risposta: processore, memoria e periferiche

## FC-0206 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Quale bus trasporta gli indirizzi?

- Data Bus
- Address Bus
- Control Bus
- Status Bus

### Retro

Risposta: Address Bus

## FC-0207 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Quale bus trasporta segnali di controllo e sincronizzazione?

- Data Bus
- Address Bus
- Control Bus
- Register Bus

### Retro

Risposta: Control Bus

## FC-0208 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il principale svantaggio del common bus e' che:

- e' condiviso e puo' diventare collo di bottiglia
- non permette periferiche diverse
- non trasporta dati
- non richiede protocolli

### Retro

Risposta: e' condiviso e puo' diventare collo di bottiglia

## FC-0209 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Memory Mapped I/O alcuni indirizzi rappresentano:

- registri di periferiche
- sempre celle RAM
- solo istruzioni
- solo immediati

### Retro

Risposta: registri di periferiche

## FC-0210 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Memory Mapped I/O la CPU puo' usare:

- istruzioni load/store
- solo jump
- solo add/sub
- nessuna istruzione

### Retro

Risposta: istruzioni load/store

## FC-0211 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il registro di stato indica tipicamente:

- busy/ready della periferica
- il Program Counter
- la frequenza del clock
- il risultato della ALU

### Retro

Risposta: busy/ready della periferica

## FC-0212 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

In QTSPIM, la separazione tra indirizzi accessibili solo al sistema operativo e programmi utente:

- e' implementata completamente
- non e' implementata
- vale solo per la ALU
- riguarda solo il registro `$zero`

### Retro

Risposta: non e' implementata

## FC-0213 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Programmed I/O, chi controlla il trasferimento?

- la CPU
- la periferica autonomamente
- il DMA
- il linker

### Retro

Risposta: la CPU

## FC-0214 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il polling e':

- interrogazione ripetuta del registro di stato
- salvataggio del contesto
- trasferimento diretto memoria-periferica
- una tecnica di cache

### Retro

Risposta: interrogazione ripetuta del registro di stato

## FC-0215 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il principale svantaggio del busy waiting e':

- la CPU resta occupata e non puo' fare altro
- la periferica comunica troppo velocemente
- richiede DMA
- impedisce l'uso del bus

### Retro

Risposta: la CPU resta occupata e non puo' fare altro

## FC-0216 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Un interrupt e':

- un evento asincrono che interrompe il normale flusso della CPU
- una istruzione aritmetica
- un registro dati
- un tipo di bus

### Retro

Risposta: un evento asincrono che interrompe il normale flusso della CPU

## FC-0217 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nell'I/O ad interrupt, la periferica:

- invia un interrupt alla CPU
- aspetta polling continuo
- scrive sempre direttamente in RAM
- modifica il clock

### Retro

Risposta: invia un interrupt alla CPU

## FC-0218 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Prima di gestire un interrupt, il sistema deve:

- salvare il contesto del programma corrente
- cancellare tutti i registri
- spegnere la periferica
- azzerare il bus dati

### Retro

Risposta: salvare il contesto del programma corrente

## FC-0219 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Secondo la dispensa, rispetto al Programmed I/O la risposta a interrupt puo' avere:

- latenza sempre nulla
- latenza maggiore perche' la gestione e' piu' complessa
- nessun overhead
- assenza di handler

### Retro

Risposta: latenza maggiore perche' la gestione e' piu' complessa

## FC-0220 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

DMA significa:

- Direct Memory Access
- Direct MIPS Addressing
- Data Memory Arithmetic
- Device Manual Access

### Retro

Risposta: Direct Memory Access

## FC-0221 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Con DMA il trasferimento effettivo e' gestito:

- dalla periferica/controller DMA
- sempre dalla CPU istruzione per istruzione
- dal compilatore
- dal Program Counter

### Retro

Risposta: dalla periferica/controller DMA

## FC-0222 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Alla fine di un trasferimento DMA, la periferica segnala il completamento tramite:

- interrupt
- polling
- istruzione add
- reset obbligatorio

### Retro

Risposta: interrupt

## FC-0223 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

QTSPIM supporta DMA?

- si'
- no, perche' non simula l'hardware necessario
- solo per tastiera
- solo per cache

### Retro

Risposta: no, perche' non simula l'hardware necessario

## FC-0224 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La banda passante misura:

- dati trasferiti per unita di tempo
- tempo tra periferica pronta e trasferimento
- numero di registri
- durata del clock

### Retro

Risposta: dati trasferiti per unita di tempo

## FC-0225 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La latenza misura:

- dati per unita di tempo
- tempo tra periferica pronta e trasferimento
- numero di bit del bus
- dimensione registro dati

### Retro

Risposta: tempo tra periferica pronta e trasferimento

## FC-0226 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Secondo la dispensa, quale tecnica ha latenza minima ma spreca CPU?

- Programmed I/O
- Interrupt I/O
- DMA
- Cache I/O

### Retro

Risposta: Programmed I/O

## FC-0227 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Secondo la dispensa, quale tecnica ha banda passante massima?

- Programmed I/O
- Interrupt I/O
- DMA
- Polling

### Retro

Risposta: DMA

## FC-0228 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Quali tecniche di gestione I/O sono realizzabili in SPIM secondo l'esercitazione?

- Busy wait e interrupt
- Busy wait, interrupt e DMA
- Solo DMA
- Solo interrupt

### Retro

Risposta: Busy wait e interrupt

## FC-0229 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Per usare il terminal device SPIM bisogna abilitare:

- Enable Mapped I/O
- Bare Machine
- Delayed Branches
- Floating Point Mode

### Retro

Risposta: Enable Mapped I/O

## FC-0230 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il Receiver del terminal device SPIM:

- legge caratteri ASCII dalla tastiera
- stampa caratteri sulla console
- esegue DMA
- gestisce la ALU

### Retro

Risposta: legge caratteri ASCII dalla tastiera

## FC-0231 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il Transmitter del terminal device SPIM:

- legge caratteri dalla tastiera
- visualizza caratteri ASCII sulla console
- calcola indirizzi
- abilita il clock

### Retro

Risposta: visualizza caratteri ASCII sulla console

## FC-0232 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Qual e' l'indirizzo del Receiver Control register?

- `0xffff0000`
- `0xffff0004`
- `0xffff0008`
- `0xffff000c`

### Retro

Risposta: `0xffff0000`

## FC-0233 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Qual e' l'indirizzo del Receiver Data register?

- `0xffff0000`
- `0xffff0004`
- `0xffff0008`
- `0xffff000c`

### Retro

Risposta: `0xffff0004`

## FC-0234 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Qual e' l'indirizzo del Transmitter Control register?

- `0xffff0000`
- `0xffff0004`
- `0xffff0008`
- `0xffff000c`

### Retro

Risposta: `0xffff0008`

## FC-0235 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Qual e' l'indirizzo del Transmitter Data register?

- `0xffff0000`
- `0xffff0004`
- `0xffff0008`
- `0xffff000c`

### Retro

Risposta: `0xffff000c`

## FC-0236 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Receiver Control, il bit 0 indica:

- keyboard ready bit
- interrupt enable bit
- codice ASCII
- exception level

### Retro

Risposta: keyboard ready bit

## FC-0237 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Receiver Control, il bit 1 indica:

- ready bit
- keyboard interrupt enable bit
- byte ricevuto
- Program Counter

### Retro

Risposta: keyboard interrupt enable bit

## FC-0238 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La lettura del Receiver Data register:

- riporta a 0 il ready bit del Receiver Control
- abilita automaticamente DMA
- scrive sulla console
- imposta il ready bit del Transmitter a 0

### Retro

Risposta: riporta a 0 il ready bit del Receiver Control

## FC-0239 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Se il ready bit del Transmitter Control e' 0 e si scrive nel Transmitter Data:

- i dati scritti vengono ignorati
- il carattere viene comunque stampato
- viene generato DMA
- viene azzerato il Cause register

### Retro

Risposta: i dati scritti vengono ignorati

## FC-0240 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Quale registro del Coprocessore 0 contiene interrupt mask e interrupt enable?

- Status
- Cause
- EPC
- Config

### Retro

Risposta: Status

## FC-0241 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Quale registro del Coprocessore 0 contiene exception type e pending interrupt bits?

- Status
- Cause
- EPC
- Count

### Retro

Risposta: Cause

## FC-0242 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Status register, il bit 0 indica:

- interrupt enable globale
- receiver ready
- codice ASCII
- indirizzo Transmitter Data

### Retro

Risposta: interrupt enable globale

## FC-0243 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel caso di interrupt, i bit dell'exception code nel Cause register sono impostati a:

- 0
- 1
- 8
- `0xffff0000`

### Retro

Risposta: 0

## FC-0244 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

DMA significa:

- Direct Memory Access
- Direct MIPS Access
- Data Memory Allocation
- Device Mapped Addressing

### Retro

Risposta: Direct Memory Access

## FC-0245 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il DMA permette principalmente di:

- rendere la periferica autonoma nell'accesso alla memoria
- eliminare completamente la memoria
- eseguire solo busy wait
- sostituire il clock della CPU

### Retro

Risposta: rendere la periferica autonoma nell'accesso alla memoria

## FC-0246 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il DMA e' particolarmente utile quando bisogna:

- trasferire velocemente grosse quantita di dati
- trasferire un solo bit ogni tanto
- evitare qualunque accesso alla memoria
- eseguire istruzioni aritmetiche

### Retro

Risposta: trasferire velocemente grosse quantita di dati

## FC-0247 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Per usare DMA, oltre ai registri stato e dati, servono registri per:

- indirizzo di memoria e quantita dati
- opcode e funct
- PC e IR
- solo ready e interrupt enable

### Retro

Risposta: indirizzo di memoria e quantita dati

## FC-0248 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel passo di predisposizione DMA, la CPU imposta:

- luogo in memoria e quantita di dati
- solo il registro ALU
- solo il Program Counter
- solo il ready bit del clock

### Retro

Risposta: luogo in memoria e quantita di dati

## FC-0249 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel passo di attivazione DMA, la CPU:

- fa partire il trasferimento con un bit nel registro di stato/controllo
- trasferisce tutti i dati manualmente
- resta obbligatoriamente in busy wait
- cancella il registro dati

### Retro

Risposta: fa partire il trasferimento con un bit nel registro di stato/controllo

## FC-0250 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Durante un trasferimento elementare DMA, la periferica:

- accede alla memoria e aggiorna puntatore/contatore
- chiede alla CPU di eseguire ogni istruzione
- ignora il contatore
- usa solo il registro PC

### Retro

Risposta: accede alla memoria e aggiorna puntatore/contatore

## FC-0251 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel DMA, quando `Cont = 0`:

- il trasferimento e' finito
- parte sempre un nuovo trasferimento elementare
- la CPU entra in busy wait
- il registro dati viene ignorato

### Retro

Risposta: il trasferimento e' finito

## FC-0252 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il modo piu' efficace per notificare alla CPU la fine di un trasferimento DMA e':

- generare un interrupt finale
- busy wait continuo
- cancellare la memoria
- disabilitare il bus dati

### Retro

Risposta: generare un interrupt finale

## FC-0253 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Con DMA, secondo il materiale, la banda passante e':

- massima
- minima
- nulla
- indipendente dal bus

### Retro

Risposta: massima

## FC-0254 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Con DMA, la latenza residua e' dovuta principalmente:

- al tempo per ottenere accesso al bus
- all'esecuzione di una istruzione CPU per ogni dato
- al busy wait
- alla mancanza del registro dati

### Retro

Risposta: al tempo per ottenere accesso al bus

## FC-0255 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel corso vengono trattati nel dettaglio i meccanismi di arbitraggio bus del DMA?

- si', completamente
- no, viene solo indicato che richiedono controllo e complessita aggiuntiva
- si', ma solo in MIPS assembly
- no, perche' non servono mai

### Retro

Risposta: no, viene solo indicato che richiedono controllo e complessita aggiuntiva

## FC-0256 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Gli interrupt servono principalmente a:

- liberare la CPU dal busy wait
- obbligare la CPU a interrogare sempre la periferica
- eliminare il bus
- sostituire la memoria

### Retro

Risposta: liberare la CPU dal busy wait

## FC-0257 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La linea di richiesta interrupt serve a:

- trasmettere alla CPU l'informazione di pronto/richiesta della periferica
- trasferire direttamente istruzioni MIPS
- contenere il dato ASCII
- sostituire il registro dati

### Retro

Risposta: trasmettere alla CPU l'informazione di pronto/richiesta della periferica

## FC-0258 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Quando una periferica genera interrupt, la CPU esegue una routine situata:

- in una locazione nota nello spazio riservato al kernel
- in un registro ALU
- sempre nello stack utente
- nel registro dati della periferica

### Retro

Risposta: in una locazione nota nello spazio riservato al kernel

## FC-0259 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Quale operazione avviene all'inizio della gestione interrupt?

- salvataggio dello stato della computazione
- cancellazione della memoria
- reset obbligatorio della CPU
- esecuzione di una somma

### Retro

Risposta: salvataggio dello stato della computazione

## FC-0260 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Dopo la gestione dell'interrupt, il programma riprende:

- dall'istruzione immediatamente successiva all'ultima eseguita prima dell'interrupt
- sempre dall'inizio del programma
- da un indirizzo casuale
- dal registro dati della periferica

### Retro

Risposta: dall'istruzione immediatamente successiva all'ultima eseguita prima dell'interrupt

## FC-0261 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

In un sistema con una sola linea di interrupt, il primo problema e':

- identificare quale periferica ha generato l'interrupt
- calcolare la somma dei registri
- modificare il clock
- disabilitare la memoria

### Retro

Risposta: identificare quale periferica ha generato l'interrupt

## FC-0262 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Con una sola linea di interrupt condivisa, per identificare la periferica la CPU deve:

- controllare i bit di stato nei registri di stato delle periferiche
- usare sempre DMA
- leggere il Program Counter
- ignorare tutte le periferiche

### Retro

Risposta: controllare i bit di stato nei registri di stato delle periferiche

## FC-0263 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La vettorizzazione serve a:

- accelerare l'identificazione della periferica che ha generato l'interrupt
- rallentare la gestione interrupt
- eliminare il Cause register
- impedire l'uso del kernel

### Retro

Risposta: accelerare l'identificazione della periferica che ha generato l'interrupt

## FC-0264 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel meccanismo vettorizzato, la periferica invia:

- un codice identificativo
- il Program Counter
- sempre il dato 0
- il clock della CPU

### Retro

Risposta: un codice identificativo

## FC-0265 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il vettore delle interruzioni contiene:

- gli indirizzi di inizio dei diversi gestori
- solo dati utente
- le istruzioni aritmetiche della ALU
- il registro dati della periferica

### Retro

Risposta: gli indirizzi di inizio dei diversi gestori

## FC-0266 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Secondo le slide, MIPS32 ha:

- un unico gestore e usa i bit del Cause register
- un gestore separato per ogni periferica tramite vettore
- nessun Cause register
- solo interrupt non mascherabili

### Retro

Risposta: un unico gestore e usa i bit del Cause register

## FC-0267 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il mascheramento permette di:

- disabilitare temporaneamente gli interrupt
- generare sempre interrupt
- eliminare il Cause register
- aumentare il clock

### Retro

Risposta: disabilitare temporaneamente gli interrupt

## FC-0268 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Senza mascheramento, i bit del Cause register vengono:

- messi in OR
- sempre ignorati
- messi in XOR con il PC
- cancellati

### Retro

Risposta: messi in OR

## FC-0269 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel mascheramento globale, se il bit globale vale 0:

- l'interrupt non viene generato
- l'interrupt viene sempre generato
- il Cause register viene cancellato
- il bus viene disabilitato

### Retro

Risposta: l'interrupt non viene generato

## FC-0270 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel MIPS, secondo le slide, per il mascheramento vengono usati:

- i bit dall'8 al 15 dello Status register
- il registro ALU
- il registro dati della periferica
- il Program Counter

### Retro

Risposta: i bit dall'8 al 15 dello Status register

## FC-0271 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Le interruzioni non mascherabili servono per:

- situazioni di emergenza
- trasferimenti aritmetici
- evitare sempre il kernel
- sostituire il bus dati

### Retro

Risposta: situazioni di emergenza

## FC-0272 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Rispetto al controllo di programma, la gestione ad interrupt ha generalmente:

- minore banda passante e maggiore latenza
- maggiore banda passante e minore latenza
- banda infinita
- latenza nulla

### Retro

Risposta: minore banda passante e maggiore latenza

## FC-0273 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel modello didattico del corso, il bus unico viene usato per:

- memoria e periferiche
- solo ALU
- solo clock
- solo registri floating point

### Retro

Risposta: memoria e periferiche

## FC-0274 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

L'I/O e' definito come:

- insieme di architetture e dispositivi per il trasferimento di informazioni da e verso l'elaboratore
- solo trasferimento tra ALU e registri
- solo accesso alla cache
- solo gestione del clock

### Retro

Risposta: insieme di architetture e dispositivi per il trasferimento di informazioni da e verso l'elaboratore

## FC-0275 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

I dispositivi di I/O sono eterogenei per:

- velocita, latenze, sincronizzazione e modalita di interazione
- solo opcode
- solo numero di registri CPU
- solo dimensione della ALU

### Retro

Risposta: velocita, latenze, sincronizzazione e modalita di interazione

## FC-0276 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel corso si considera un bus comune che collega:

- CPU, memoria e periferiche
- solo ALU e register file
- solo cache e ALU
- solo PC e IR

### Retro

Risposta: CPU, memoria e periferiche

## FC-0277 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il bus dati serve a trasferire:

- dati e istruzioni da e verso dispositivi
- solo segnali di controllo
- solo indirizzi
- solo clock

### Retro

Risposta: dati e istruzioni da e verso dispositivi

## FC-0278 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il bus di controllo trasporta:

- informazioni sulle operazioni e sincronizzazione tra dispositivi
- solo dati
- solo indirizzi
- solo codice ASCII

### Retro

Risposta: informazioni sulle operazioni e sincronizzazione tra dispositivi

## FC-0279 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il bus degli indirizzi trasporta:

- indirizzi di memoria o di periferica
- solo dati
- solo segnali ready
- solo interrupt acknowledge

### Retro

Risposta: indirizzi di memoria o di periferica

## FC-0280 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Un vantaggio del bus di sistema comune e':

- elevata flessibilita
- gestione sempre banale del canale condiviso
- assenza di periferiche
- eliminazione della memoria

### Retro

Risposta: elevata flessibilita

## FC-0281 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Uno svantaggio del bus comune e':

- gestione complessa del canale condiviso
- impossibilita di trasferire dati
- assenza del bus indirizzi
- assenza di bus controllo

### Retro

Risposta: gestione complessa del canale condiviso

## FC-0282 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Le interfacce delle periferiche hanno:

- componente hardware e componente software
- solo ALU
- solo Program Counter
- solo clock

### Retro

Risposta: componente hardware e componente software

## FC-0283 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Una interfaccia di periferica contiene:

- registri dati/buffer e registri di stato
- solo registri floating point
- solo istruzioni jump
- solo cache lines

### Retro

Risposta: registri dati/buffer e registri di stato

## FC-0284 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel memory-mapped I/O, i registri della periferica:

- sono mappati in memoria
- sono sempre dentro la ALU
- non hanno indirizzo
- sono accessibili solo con istruzioni branch

### Retro

Risposta: sono mappati in memoria

## FC-0285 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

I registri memory-mapped delle periferiche sono accessibili direttamente da un programma utente?

- si', sempre
- no, il programma utente deve passare dal sistema operativo
- solo se usa add
- solo se usa sub

### Retro

Risposta: no, il programma utente deve passare dal sistema operativo

## FC-0286 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Dal punto di vista della CPU, l'accesso a una periferica memory-mapped e' simile a:

- accesso alla memoria, per esempio con lw/sw
- esecuzione di una somma
- fetch del clock
- incremento automatico del PC

### Retro

Risposta: accesso alla memoria, per esempio con lw/sw

## FC-0287 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Programmed I/O la periferica ha ruolo:

- passivo
- autonomo come nel DMA
- identico alla CPU
- di interrupt controller

### Retro

Risposta: passivo

## FC-0288 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Programmed I/O la CPU:

- si occupa sia del controllo sia del trasferimento dati
- non interviene mai
- usa sempre DMA
- non legge mai il registro stato

### Retro

Risposta: si occupa sia del controllo sia del trasferimento dati

## FC-0289 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Lo svantaggio principale del Programmed I/O e':

- CPU bloccata in busy waiting
- impossibilita di trasferire dati
- assenza di ready bit
- assenza di bus dati

### Retro

Risposta: CPU bloccata in busy waiting

## FC-0290 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Un interrupt e':

- evento asincrono che interrompe il normale funzionamento del processore
- istruzione aritmetica
- registro dati
- bus indirizzi

### Retro

Risposta: evento asincrono che interrompe il normale funzionamento del processore

## FC-0291 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La periferica avvisa la CPU attivando:

- interrupt request
- Program Counter
- ALUOp
- Data segment

### Retro

Risposta: interrupt request

## FC-0292 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La CPU informa la periferica di aver rilevato l'interrupt tramite:

- interrupt acknowledge
- opcode
- funct
- Stack Pointer

### Retro

Risposta: interrupt acknowledge

## FC-0293 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Un vantaggio dell'I/O ad interrupt rispetto al Programmed I/O e':

- la CPU non fa piu' busy waiting
- la CPU non gestisce mai il trasferimento
- non serve contesto
- non serve periferica

### Retro

Risposta: la CPU non fa piu' busy waiting

## FC-0294 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il DMA e' usato soprattutto quando:

- si trasferiscono velocemente grandi quantita di dati
- si trasferisce un solo bit raramente
- si vuole eliminare la memoria
- si vuole bloccare la CPU in busy wait

### Retro

Risposta: si trasferiscono velocemente grandi quantita di dati

## FC-0295 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Con DMA la periferica:

- diventa autonoma nell'accesso alla memoria
- resta completamente passiva
- non puo' accedere alla memoria
- sostituisce il clock

### Retro

Risposta: diventa autonoma nell'accesso alla memoria

## FC-0296 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Per DMA servono due registri aggiuntivi per:

- indirizzo di memoria e quantita di dati
- opcode e funct
- PC e IR
- solo ready e busy

### Retro

Risposta: indirizzo di memoria e quantita di dati

## FC-0297 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Alla fine del trasferimento DMA, la periferica:

- invia un interrupt alla CPU
- entra in busy waiting
- cancella il bus
- aggiorna il Program Counter utente

### Retro

Risposta: invia un interrupt alla CPU

## FC-0298 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La banda passante misura:

- quantita di dati trasferiti per unita di tempo
- tempo tra periferica pronta e trasferimento
- numero di registri
- durata del clock

### Retro

Risposta: quantita di dati trasferiti per unita di tempo

## FC-0299 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La latenza misura:

- tempo tra periferica pronta e dato trasferito
- quantita di dati per unita di tempo
- dimensione della ALU
- numero di istruzioni ISA

### Retro

Risposta: tempo tra periferica pronta e dato trasferito

## FC-0300 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Secondo la lezione, Programmed I/O ha:

- banda alta e latenza minima
- banda minima e latenza massima
- banda nulla
- latenza infinita

### Retro

Risposta: banda alta e latenza minima

## FC-0301 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Secondo la lezione, Interrupt I/O ha rispetto al Programmed I/O:

- minor banda passante e maggior latenza
- maggior banda e minor latenza
- nessuna operazione aggiuntiva
- latenza sempre nulla

### Retro

Risposta: minor banda passante e maggior latenza

## FC-0302 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Secondo la lezione, DMA ha:

- banda massima e latenza minima
- banda minima e latenza massima
- busy waiting obbligatorio
- nessun accesso alla memoria

### Retro

Risposta: banda massima e latenza minima

## FC-0303 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il bus di sistema e' composto da:

- bus dati, bus controllo, bus indirizzi
- solo Program Counter e ALU
- solo cache e clock
- solo registro dati e registro istruzioni

### Retro

Risposta: bus dati, bus controllo, bus indirizzi

## FC-0304 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel modello del corso, la memoria utente arriva fino a:

- `0x7FFFFFFC`
- `0xFFFF0000`
- `0x00000000`
- `0x80000180`

### Retro

Risposta: `0x7FFFFFFC`

## FC-0305 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Memory Mapped I/O significa che:

- i registri della periferica appaiono in memoria
- la memoria viene eliminata
- la CPU non usa indirizzi
- tutte le periferiche usano DMA

### Retro

Risposta: i registri della periferica appaiono in memoria

## FC-0306 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

La selezione della periferica si attiva quando:

- sul bus indirizzi compare la combinazione corrispondente al suo indirizzo
- il bus dati vale sempre zero
- il clock e' spento
- la CPU esegue sempre una syscall

### Retro

Risposta: sul bus indirizzi compare la combinazione corrispondente al suo indirizzo

## FC-0307 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

I due registri principali di interfaccia di una periferica sono:

- registro di stato e registro dati
- PC e IR
- ALU e control unit
- registro opcode e funct

### Retro

Risposta: registro di stato e registro dati

## FC-0308 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il registro di stato:

- rappresenta lo stato della periferica ed e' letto dalla CPU
- contiene sempre il codice macchina
- e' il Program Counter
- contiene solo indirizzi di salto

### Retro

Risposta: rappresenta lo stato della periferica ed e' letto dalla CPU

## FC-0309 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

PCSPIM simula:

- console alfanumerica e tastiera utente
- hard disk e scheda video reale
- stampante fisica e scanner
- solo DMA

### Retro

Risposta: console alfanumerica e tastiera utente

## FC-0310 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

In PCSPIM Receiver e Transmitter sono:

- indipendenti
- lo stesso dispositivo
- sempre sincronizzati automaticamente
- usati solo per DMA

### Retro

Risposta: indipendenti

## FC-0311 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Un tasto premuto sulla tastiera in PCSPIM:

- non viene automaticamente mostrato sulla console
- viene sempre stampato automaticamente
- cancella il Transmitter
- genera sempre DMA

### Retro

Risposta: non viene automaticamente mostrato sulla console

## FC-0312 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

L'indirizzo del Receiver Control e':

- `0xFFFF0000`
- `0xFFFF0004`
- `0xFFFF0008`
- `0xFFFF000C`

### Retro

Risposta: `0xFFFF0000`

## FC-0313 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

L'indirizzo del Receiver Data e':

- `0xFFFF0000`
- `0xFFFF0004`
- `0xFFFF0008`
- `0xFFFF000C`

### Retro

Risposta: `0xFFFF0004`

## FC-0314 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

L'indirizzo del Transmitter Control e':

- `0xFFFF0000`
- `0xFFFF0004`
- `0xFFFF0008`
- `0xFFFF000C`

### Retro

Risposta: `0xFFFF0008`

## FC-0315 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

L'indirizzo del Transmitter Data e':

- `0xFFFF0000`
- `0xFFFF0004`
- `0xFFFF0008`
- `0xFFFF000C`

### Retro

Risposta: `0xFFFF000C`

## FC-0316 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Receiver Control, il bit 0 indica:

- Ready
- Interrupt Enable
- Data
- Opcode

### Retro

Risposta: Ready

## FC-0317 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Receiver Control, il bit 1 indica:

- Ready
- Interrupt Enable
- Data
- PC

### Retro

Risposta: Interrupt Enable

## FC-0318 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il Receiver Data usa:

- i primi 8 bit per il codice ASCII del tasto premuto
- tutti i 32 bit per il Program Counter
- solo il bit 31
- nessun bit

### Retro

Risposta: i primi 8 bit per il codice ASCII del tasto premuto

## FC-0319 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il codice in Receiver Data e' valido solo se:

- Ready = 1
- Ready = 0
- Interrupt Enable = 0 sempre
- il bus dati e' scollegato

### Retro

Risposta: Ready = 1

## FC-0320 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel Transmitter Control, Ready = 0 significa:

- Transmitter occupato a scrivere il carattere precedente
- Transmitter pronto a scrivere
- Receiver ha ricevuto un carattere
- interrupt sempre abilitati

### Retro

Risposta: Transmitter occupato a scrivere il carattere precedente

## FC-0321 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Se si scrive in Transmitter Data quando Ready = 0:

- il carattere non viene visualizzato e va perso
- viene sempre stampato
- viene salvato automaticamente in coda infinita
- viene generato DMA

### Retro

Risposta: il carattere non viene visualizzato e va perso

## FC-0322 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel controllo di programma, se la periferica non e' pronta, la CPU:

- continua a controllare lo stato della periferica
- esegue DMA
- ignora sempre la periferica
- passa automaticamente a interrupt vettorizzato

### Retro

Risposta: continua a controllare lo stato della periferica

## FC-0323 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Il ciclo in cui la CPU attende controllando continuamente lo stato della periferica e' detto:

- busy wait
- DMA
- vettorizzazione
- cache miss

### Retro

Risposta: busy wait

## FC-0324 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nel controllo di programma, la latenza e' minima perche':

- la CPU controlla continuamente se la periferica e' pronta
- la CPU non controlla mai la periferica
- si usa sempre DMA
- si usa un interrupt non mascherabile

### Retro

Risposta: la CPU controlla continuamente se la periferica e' pronta

## FC-0325 - io - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/io_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/io_filtri]].

### Fronte

Nei trasferimenti multipli con controllo di programma servono:

- un ciclo interno di busy wait e un ciclo esterno sui dati
- solo un registro PC
- solo DMA
- nessun controllo di stato

### Retro

Risposta: un ciclo interno di busy wait e un ciclo esterno sui dati

## FC-0326 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

In MIPS, quanti bit sono riservati all'immediato in una istruzione I-type?

- 5
- 6
- 16
- 32

### Retro

Risposta: 16

## FC-0327 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Qual e' il range rappresentabile da un immediato signed su 16 bit in complemento a 2?

- 0 ... 65535
- -32768 ... 32767
- -32767 ... 32768
- -65536 ... 65535

### Retro

Risposta: -32768 ... 32767

## FC-0328 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

In `lw $10, 4($8)`, quale registro contiene l'indirizzo base?

- `$10`
- `$8`
- `$4`
- `$0`

### Retro

Risposta: `$8`

## FC-0329 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

In `sw $10, 4($8)`, quale registro contiene il dato da scrivere in memoria?

- `$10`
- `$8`
- `$4`
- `$0`

### Retro

Risposta: `$10`

## FC-0330 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Gli offset delle istruzioni `lw`/`sw` sono espressi in:

- byte
- word
- bit
- registri

### Retro

Risposta: byte

## FC-0331 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quale campo non e' presente nel formato I-type?

- opcode
- rs
- rt
- funct

### Retro

Risposta: funct

## FC-0332 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quale istruzione trasferisce una word dalla memoria a un registro?

- `lw`
- `sw`
- `add`
- `slt`

### Retro

Risposta: `lw`

## FC-0333 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quale istruzione trasferisce una word da un registro alla memoria?

- `lw`
- `sw`
- `addi`
- `sub`

### Retro

Risposta: `sw`

## FC-0334 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Se una variabile word e' a offset 56, tre word piu avanti corrisponde a quale offset?

- 59
- 60
- 68
- 72

### Retro

Risposta: 68

## FC-0335 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quanti bit ha il campo address nel formato J-type MIPS?

- 16
- 21
- 26
- 32

### Retro

Risposta: 26

## FC-0336 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Qual e' l'opcode dell'istruzione `j`?

- `000000`
- `000001`
- `000010`
- `000101`

### Retro

Risposta: `000010`

## FC-0337 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Perche nel formato J-type si aggiungono due zeri a destra all'indirizzo?

- perche gli indirizzi sono sempre pari
- perche le istruzioni sono allineate a word, quindi gli ultimi 2 bit sono `00`
- perche il formato J-type ha solo 24 bit
- perche il PC e' sempre zero

### Retro

Risposta: perche le istruzioni sono allineate a word, quindi gli ultimi 2 bit sono `00`

## FC-0338 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quale formula descrive il target di un branch MIPS?

- `target = CA + offset`
- `target = CA + offset * 4`
- `target = CA + 4 + offset * 4`
- `target = PC * 4 + offset`

### Retro

Risposta: `target = CA + 4 + offset * 4`

## FC-0339 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

In `bne $s0, $s1, Exit`, cosa rappresenta `Exit`?

- un registro
- un opcode
- una etichetta tradotta dall'assembler in uno spiazzamento
- un valore immediato sempre positivo

### Retro

Risposta: una etichetta tradotta dall'assembler in uno spiazzamento

## FC-0340 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quale modalita di indirizzamento usa tipicamente un branch condizionato MIPS?

- Register addressing
- Base addressing
- PC-relative addressing
- Immediate addressing puro

### Retro

Risposta: PC-relative addressing

## FC-0341 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quale modalita di indirizzamento usa `lw $t0, 8($s0)`?

- Immediate addressing
- Register addressing
- Base addressing
- Pseudodirect addressing

### Retro

Risposta: Base addressing

## FC-0342 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quale modalita di indirizzamento usa `j Exit`?

- Base addressing
- PC-relative addressing
- Pseudodirect addressing
- Register addressing

### Retro

Risposta: Pseudodirect addressing

## FC-0343 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Un'istruzione MIPS assemblata occupa:

- 8 bit
- 16 bit
- 32 bit
- dipende dall'istruzione

### Retro

Risposta: 32 bit

## FC-0344 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

La stringa assembly `j xx`, se rappresentata in ASCII con 4 caratteri, occupa:

- 4 bit
- 8 bit
- 16 bit
- 32 bit

### Retro

Risposta: 32 bit

## FC-0345 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Se l'opcode di un'istruzione MIPS e' `001000`, l'istruzione e':

- `add`
- `addi`
- `lw`
- `j`

### Retro

Risposta: `addi`

## FC-0346 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Se l'opcode e' 0 in una istruzione MIPS R-type, per identificare l'operazione specifica bisogna guardare:

- `rs`
- `rt`
- `rd`
- `funct`

### Retro

Risposta: `funct`

## FC-0347 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

L'istruzione `lw $4, 0($29)` usa:

- register addressing
- base addressing
- pseudodirect addressing
- PC-relative addressing

### Retro

Risposta: base addressing

## FC-0348 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

In un accesso a una word 14 parole dopo un indirizzo base, l'offset in byte e':

- 14
- 28
- 56
- 64

### Retro

Risposta: 56

## FC-0349 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Nel formato J-type il campo target e' lungo:

- 16 bit
- 26 bit
- 28 bit
- 32 bit

### Retro

Risposta: 26 bit

## FC-0350 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Nel calcolo dell'indirizzo di una `j target`, perche vengono aggiunti due zeri finali?

- perche MIPS usa solo indirizzi pari
- perche le istruzioni sono allineate a multipli di 4 byte
- perche il target e' signed
- perche il PC viene azzerato

### Retro

Risposta: perche le istruzioni sono allineate a multipli di 4 byte

## FC-0351 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

L'opcode di `beq` e':

- `000000`
- `000010`
- `000100`
- `000101`

### Retro

Risposta: `000100`

## FC-0352 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quale tra queste e' una pseudoistruzione MIPS?

- `add`
- `and`
- `move`
- `sub`

### Retro

Risposta: `move`

## FC-0353 - isa - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/isa_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/isa_filtri]].

### Fronte

Quale istruzione nativa puo copiare `$2` in `$1`?

- `move $1, $2`
- `add $1, $2, $zero`
- `li $1, $2`
- `j $2`

### Retro

Risposta: `add $1, $2, $zero`

## FC-0354 - memoria - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/memoria_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/memoria_filtri]].

### Fronte

Una RAM da `4096 Kbit` con parola da `4 byte` ha altezza:

- `2^12`
- `2^15`
- `2^17`
- `2^22`

### Retro

Risposta: `2^17`

## FC-0355 - memoria - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/memoria_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/memoria_filtri]].

### Fronte

Se una memoria ha `2^17` parole, servono indirizzi di:

- 8 bit
- 16 bit
- 17 bit
- 32 bit

### Retro

Risposta: 17 bit

## FC-0356 - memoria - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/memoria_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/memoria_filtri]].

### Fronte

Una memoria con indirizzi di parola da 30 bit e parole da 64 bit ha capacita:

- 1024 MB
- 4096 MB
- 8192 MB
- `2^30 MB`

### Retro

Risposta: 8192 MB

## FC-0357 - memoria - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/memoria_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/memoria_filtri]].

### Fronte

Il tempo d'accesso SRAM, secondo l'esercitazione, dipende da posizione, dimensione o tipo di dato?

- solo posizione
- solo dimensione
- solo tipo di dato
- nessuna delle tre

### Retro

Risposta: nessuna delle tre

## FC-0358 - memoria - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/memoria_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/memoria_filtri]].

### Fronte

Le DRAM richiedono refresh periodico?

- si
- no

### Retro

Risposta: si

## FC-0359 - memoria - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/memoria_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/memoria_filtri]].

### Fronte

Le DRAM sono generalmente piu' lente delle SRAM?

- si, circa 5-10 volte
- no, sono piu' veloci
- hanno la stessa velocita
- dipende dal tipo di dato

### Retro

Risposta: si, circa 5-10 volte

## FC-0360 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Un circuito combinatorio calcola funzioni che dipendono:

- solo dagli input correnti
- dallo stato precedente
- dal contenuto dei latch
- solo dal clock

### Retro

Risposta: solo dagli input correnti

## FC-0361 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

In un S-R latch con NOR, cosa succede con `S=0, R=0`?

- mantiene il valore precedente
- forza `Q=1`
- forza `Q=0`
- produce sempre configurazione proibita

### Retro

Risposta: mantiene il valore precedente

## FC-0362 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

In un S-R latch con NOR, cosa succede con `S=0, R=1`?

- set
- reset
- hold
- configurazione proibita

### Retro

Risposta: reset

## FC-0363 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

In un S-R latch con NOR, cosa succede con `S=1, R=0`?

- set
- reset
- hold
- configurazione proibita

### Retro

Risposta: set

## FC-0364 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

In un S-R latch con NOR, la configurazione `S=1, R=1` produce:

- `Q=1, Q'=0`
- `Q=0, Q'=1`
- `Q=0, Q'=0`
- mantiene sempre `Old_Q`

### Retro

Risposta: `Q=0, Q'=0`

## FC-0365 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Perche' `S=1, R=1` e' una configurazione non valida in un S-R latch con NOR?

- perche' produce `Q=1, Q'=1`
- perche' produce `Q=0, Q'=0`, violando la complementarieta
- perche' mantiene il valore precedente
- perche' equivale a reset valido

### Retro

Risposta: perche' produce `Q=0, Q'=0`, violando la complementarieta

## FC-0366 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel caso `S=0, R=1, Old_Q=1`, il risultato finale e':

- `Q=1, Q'=0`
- `Q=0, Q'=1`
- `Q=0, Q'=0`
- indefinito

### Retro

Risposta: `Q=0, Q'=1`

## FC-0367 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel caso `S=1, R=0, Old_Q=0`, il risultato finale e':

- `Q=1, Q'=0`
- `Q=0, Q'=1`
- `Q=0, Q'=0`
- mantiene sempre `Old_Q=0`

### Retro

Risposta: `Q=1, Q'=0`

## FC-0368 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Un circuito sequenziale calcola funzioni che dipendono anche da:

- solo ingressi correnti
- uno stato memorizzato
- solo porte AND
- solo segnali di reset

### Retro

Risposta: uno stato memorizzato

## FC-0369 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Quale tra questi e' un esempio di circuito sequenziale asincrono?

- SR latch
- D flip-flop
- ALU
- decoder

### Retro

Risposta: SR latch

## FC-0370 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Quale tra questi e' un esempio di circuito sequenziale sincrono?

- SR latch puro
- Flip-flop
- porta OR
- decoder

### Retro

Risposta: Flip-flop

## FC-0371 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

La frequenza del clock e':

- `T`
- `1/T`
- `T^2`
- indipendente dal periodo

### Retro

Risposta: `1/T`

## FC-0372 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Il clock e' tipicamente rappresentato come:

- una tensione costante
- un'onda quadra periodica
- una porta NOR
- un indirizzo di memoria

### Retro

Risposta: un'onda quadra periodica

## FC-0373 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Un SR latch con porte NOR e' composto da:

- due porte AND indipendenti
- due porte NOR concatenate
- un solo mux
- una ALU a 1 bit

### Retro

Risposta: due porte NOR concatenate

## FC-0374 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel SR latch, `S` significa:

- Set
- Store
- Shift
- Select

### Retro

Risposta: Set

## FC-0375 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel SR latch, `R` significa:

- Reset
- Read
- Register
- Ripple

### Retro

Risposta: Reset

## FC-0376 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel SR latch, la combinazione `S=0, R=0`:

- mantiene il valore precedente
- forza Q=1
- forza Q=0
- e' sempre instabile

### Retro

Risposta: mantiene il valore precedente

## FC-0377 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel SR latch, la combinazione `S=1, R=0`:

- forza Q=1
- forza Q=0
- mantiene il valore precedente
- produce Q=Q'=1

### Retro

Risposta: forza Q=1

## FC-0378 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel SR latch, la combinazione `S=0, R=1`:

- forza Q=1
- forza Q=0
- mantiene il valore precedente
- e' il caso di set

### Retro

Risposta: forza Q=0

## FC-0379 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel SR latch con NOR, la combinazione `S=1, R=1`:

- mantiene il valore precedente
- e' sempre corretta
- viola la complementarieta' tra Q e Q'
- equivale a clock deasserted

### Retro

Risposta: viola la complementarieta' tra Q e Q'

## FC-0380 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel D latch, quando il clock e' deasserted:

- viene mantenuto il valore precedente
- Q segue sempre D
- S e R sono entrambi 1
- il circuito diventa combinatorio puro

### Retro

Risposta: viene mantenuto il valore precedente

## FC-0381 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel D latch, quando il clock e' asserted:

- viene memorizzato un valore in funzione di D
- il valore D viene ignorato
- il latch e' sempre instabile
- il clock non ha effetto

### Retro

Risposta: viene memorizzato un valore in funzione di D

## FC-0382 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Un D flip-flop e' realizzato ponendo in serie:

- due D latch, master e slave
- due ALU
- due decoder
- due porte XOR

### Retro

Risposta: due D latch, master e slave

## FC-0383 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Un flip-flop e' tipicamente:

- level-sensitive
- edge-triggered
- senza stato
- sempre asincrono

### Retro

Risposta: edge-triggered

## FC-0384 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Un registro a 32 bit puo' essere costruito con:

- 32 D flip-flop
- 1 solo latch
- 32 ALU
- 1 decoder

### Retro

Risposta: 32 D flip-flop

## FC-0385 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel register file, il decoder serve principalmente a:

- selezionare il registro da scrivere
- sommare due registri
- invertire il clock
- generare il valore della ALU

### Retro

Risposta: selezionare il registro da scrivere

## FC-0386 - sequenziali - chiusa

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/closed_questions/sequenziali_filtri.md`.

Riferimenti: [[06_exam_training/closed_questions/sequenziali_filtri]].

### Fronte

Nel datapath, il segnale `Write` determina:

- se al fronte di clock il valore D deve essere memorizzato
- quale operazione fa la ALU
- la frequenza del clock
- il valore di Q'

### Retro

Risposta: se al fronte di clock il valore D deve essere memorizzato

