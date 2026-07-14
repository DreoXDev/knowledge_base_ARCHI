# Flashcards - codex_gap_coverage

Formato: domanda sul fronte, risposta sul retro. Provenienza sempre esplicita.

## FC-0578 - numeri_codifica - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Qual e il range CA2 su n bit?

### Retro

Da -2^(n-1) a 2^(n-1)-1.

## FC-0579 - numeri_codifica - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Qual e il range unsigned su n bit?

### Retro

Da 0 a 2^n - 1.

## FC-0580 - numeri_codifica - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Quando c e overflow nella somma CA2?

### Retro

Quando sommi due numeri dello stesso segno e ottieni risultato di segno opposto.

## FC-0581 - numeri_codifica - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Perche in CA2 esiste un negativo in piu rispetto ai positivi?

### Retro

Perche lo zero occupa una configurazione tra i non negativi; con n bit ci sono 2^n configurazioni totali e il range e asimmetrico.

## FC-0582 - numeri_codifica - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

A cosa serve il bit nascosto in IEEE 754?

### Retro

Nei normalizzati binari il primo bit della mantissa e sempre 1, quindi non viene memorizzato e si guadagna un bit di precisione.

## FC-0583 - numeri_codifica - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Come si calcola l esponente reale in IEEE 754 single precision?

### Retro

e = E - 127, dove E e l esponente memorizzato su 8 bit.

## FC-0584 - isa_mips - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Formato R-type MIPS: campi e dimensioni.

### Retro

op 6, rs 5, rt 5, rd 5, shamt 5, funct 6.

## FC-0585 - isa_mips - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Formato I-type MIPS: campi e dimensioni.

### Retro

op 6, rs 5, rt 5, immediate 16.

## FC-0586 - isa_mips - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Formato J-type MIPS: campi e dimensioni.

### Retro

op 6, address 26.

## FC-0587 - isa_mips - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Formula target branch MIPS.

### Retro

target = PC + 4 + (sign_extend(immediate) << 2).

## FC-0588 - isa_mips - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Perche offset lw/sw e in byte?

### Retro

MIPS e byte-addressable: gli indirizzi identificano byte, anche quando si carica una word.

## FC-0589 - assembly_catena - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Differenza tra .ascii e .asciiz.

### Retro

.ascii memorizza i caratteri senza terminatore; .asciiz aggiunge byte zero finale.

## FC-0590 - assembly_catena - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Perche le procedure non foglia salvano $ra?

### Retro

Ogni jal sovrascrive $ra; se la procedura chiama un altra procedura deve preservare il proprio indirizzo di ritorno.

## FC-0591 - assembly_catena - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Differenza caller-saved e callee-saved.

### Retro

Caller-saved: il chiamante salva registri temporanei che vuole conservare. Callee-saved: la procedura chiamata salva/ripristina registri saved che usa.

## FC-0592 - circuiti - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

A cosa serve un decoder?

### Retro

Attiva una sola uscita tra 2^n in base agli n bit di ingresso, spesso per selezione one-hot.

## FC-0593 - circuiti - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

A cosa serve un multiplexer?

### Retro

Seleziona uno tra piu ingressi dati in base alle linee di selezione.

## FC-0594 - circuiti - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Che cos e un latch SR con NOR?

### Retro

Elemento di memoria bistabile con ingressi Set e Reset; mantiene stato quando S=R=0, setta/resetta con un ingresso attivo, S=R=1 e proibito/instabile.

## FC-0595 - datapath - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Segnali principali per lw single-cycle.

### Retro

RegDst=0, ALUSrc=1, MemtoReg=1, RegWrite=1, MemRead=1, MemWrite=0, Branch=0, ALUOp=00.

## FC-0596 - datapath - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Segnali principali per sw single-cycle.

### Retro

ALUSrc=1, RegWrite=0, MemRead=0, MemWrite=1, Branch=0, ALUOp=00.

## FC-0597 - datapath - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Segnali principali per R-type single-cycle.

### Retro

RegDst=1, ALUSrc=0, MemtoReg=0, RegWrite=1, MemRead=0, MemWrite=0, Branch=0, ALUOp=10.

## FC-0598 - datapath - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Perche il datapath multiciclo usa registri intermedi?

### Retro

Per conservare valori tra cicli diversi mentre riusa le stesse unita funzionali in fasi successive.

## FC-0599 - eccezioni - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Cosa contiene Cause[6:2]?

### Retro

Il codice dell eccezione.

## FC-0600 - eccezioni - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

A cosa serve EPC?

### Retro

Memorizza l indirizzo dell istruzione coinvolta/interrotta, usato per riprendere o avanzare dopo la gestione.

## FC-0601 - io_dma_interrupt - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Differenza tra programmed I/O e interrupt-driven I/O.

### Retro

Programmed I/O: CPU controlla continuamente/polla la periferica. Interrupt: periferica segnala evento alla CPU, riducendo busy waiting ma aggiungendo overhead handler.

## FC-0602 - io_dma_interrupt - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Cosa sono Receiver Control e Receiver Data in SPIM?

### Retro

Registri memory-mapped del terminal device: controllo/stato del ricevitore e dato ricevuto.

## FC-0603 - cache_memoria - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Come si calcolano tag, index, offset in cache direct mapped?

### Retro

Offset seleziona byte/word nel blocco, index seleziona linea/set, tag identifica quale blocco di memoria e presente.

## FC-0604 - cache_memoria - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Differenza hit e miss.

### Retro

Hit: dato richiesto presente in cache. Miss: assente, serve caricare dal livello inferiore con penalita.

## FC-0605 - cache_memoria - mista

Provenienza: `codex_generata_da_kb`. Stato: `confirmed`.

Fonte: `generated_from_kb`.

Riferimenti: [[00_index/INDEX]].

### Fronte

Differenza write allocate e no-write allocate.

### Retro

Write allocate carica il blocco in cache su write miss; no-write allocate scrive direttamente al livello inferiore senza caricare.

