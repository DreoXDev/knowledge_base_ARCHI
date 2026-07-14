# Flashcards - official_open

Formato: domanda sul fronte, risposta sul retro. Provenienza sempre esplicita.

## FC-0387 - alu - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/alu_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/alu_open_questions]].

### Fronte

Spiega cos'e' la ALU

### Retro

Punti:

- Arithmetic Logic Unit;
- parte del processore che svolge operazioni aritmetico-logiche;
- insieme di circuiti combinatori;
- operazioni aritmetiche: add, sub;
- operazioni logiche: and, or, nor;
- confronto: slt, beq/bne.

---

## FC-0388 - alu - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/alu_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/alu_open_questions]].

### Fronte

Spiega come si costruisce una ALU a 1 bit

### Retro

Punti:

- blocchi base: AND, OR, inverter, mux, full-adder;
- AND e OR calcolati in parallelo;
- full-adder calcola la somma;
- mux seleziona il risultato;
- `Operation` decide quale uscita usare.

---

## FC-0389 - alu - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/alu_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/alu_open_questions]].

### Fronte

Spiega il full-adder

### Retro

Punti:

- input: `a`, `b`, `CarryIn`;
- output: `Sum`, `CarryOut`;
- `CarryOut` vale 1 se almeno due ingressi valgono 1;
- formula `CarryOut = a*b + a*CarryIn + b*CarryIn`;
- `Sum = a XOR b XOR CarryIn`.

---

## FC-0390 - alu - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/alu_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/alu_open_questions]].

### Fronte

Spiega come la ALU implementa la sottrazione

### Retro

Punti:

- in CA2 `a - b = a + (b' + 1)`;
- si inverte `b`;
- si mette `CarryIn = 1`;
- si riusa lo stesso sommatore dell'addizione;
- `Bnegate` puo' unificare `Binvert` e `CarryIn`.

---

## FC-0391 - alu - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/alu_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/alu_open_questions]].

### Fronte

Spiega ripple carry

### Retro

Punti:

- ALU a 32 bit = 32 ALU a 1 bit;
- CarryOut di un bit va al CarryIn del successivo;
- semplice da implementare;
- possibile lentezza per propagazione del carry.

---

## FC-0392 - alu - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/alu_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/alu_open_questions]].

### Fronte

Spiega come implementare NOR nella ALU

### Retro

Punti:

- NOR = `NOT(a OR b)`;
- per De Morgan `NOT(a OR b) = NOT a AND NOT b`;
- invertendo `a` e `b` e selezionando AND si ottiene NOR;
- servono segnali `Ainvert` e `Binvert`.

---

## FC-0393 - alu - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/alu_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/alu_open_questions]].

### Fronte

Spiega come la ALU implementa SLT

### Retro

Punti:

- `slt rd, rs, rt`;
- produce 1 se `rs < rt`;
- si calcola `rs - rt`;
- se il risultato e' negativo, `rs < rt`;
- il bit 0 riceve il valore del confronto;
- gli altri bit vengono posti a 0;
- usare `Less`.

---

## FC-0394 - alu - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/alu_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/alu_open_questions]].

### Fronte

Spiega come la ALU implementa BEQ

### Retro

Punti:

- `beq rs, rt, label`;
- si calcola `rs - rt`;
- se il risultato e' zero, i registri sono uguali;
- la ALU produce segnale `Zero`;
- se `Zero = 1`, branch preso per BEQ;
- per BNE branch preso se `Zero = 0`.

## FC-0395 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Tracciare l'esecuzione di istruzioni aritmetiche

### Retro

Data una sequenza di `add`/`sub` e valori iniziali nei registri, calcolare i valori finali.

Metodo:

- eseguire una istruzione alla volta;
- aggiornare solo il registro destinazione;
- usare valori gia' aggiornati nelle istruzioni successive.

---

## FC-0396 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiegare differenza tra `lw` e `la`

### Retro

Punti:

- label = indirizzo;
- `la` carica indirizzo;
- `lw` carica contenuto in memoria;
- offset in byte.

---

## FC-0397 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Scrivere un ciclo su array di word

### Retro

Punti:

- inizializzare puntatore;
- inizializzare contatore;
- leggere con `lw`;
- aggiornare valore;
- salvare con `sw`;
- avanzare puntatore di 4;
- branch per ripetere.

---

## FC-0398 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Tradurre un if-then-else in MIPS

### Retro

Punti:

- usare branch per casi positivi/negativi/zero;
- usare label `then`, `else`, `fine`;
- usare `j fine` per non eseguire piu' rami;
- salvare risultato con `sw`.

---

## FC-0399 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiegare procedure foglia e non foglia

### Retro

Punti:

- `jal` salva return address in `$ra`;
- `jr $ra` ritorna;
- procedura foglia non chiama altre procedure;
- procedura non foglia deve salvare `$ra`;
- stack pointer cresce verso indirizzi piu' bassi;
- usare `addi $sp, $sp, -4`, `sw`, `lw`, `addi $sp, $sp, 4`.

---

## FC-0400 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega la catena programmativa

### Retro

Punti da includere:

- linguaggio alto livello;
- compilatore;
- assembly;
- assembler;
- file oggetto;
- linker;
- file eseguibile;
- loader;
- programma caricato in memoria.

---

## FC-0401 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega il ruolo dell'assembler

### Retro

Punti:

- traduce assembly in linguaggio macchina;
- gestisce mnemonici;
- gestisce registri simbolici;
- gestisce label;
- costruisce tabella dei simboli;
- gestisce pseudoistruzioni;
- lavora in due passi per risolvere riferimenti in avanti.

---

## FC-0402 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega il ruolo del linker

### Retro

Punti:

- unisce file oggetto e librerie;
- risolve riferimenti interni ed esterni;
- corregge riferimenti in sospeso;
- genera il file eseguibile.

---

## FC-0403 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega il ruolo del loader

### Retro

Punti:

- legge intestazione dell'eseguibile;
- crea spazio di indirizzamento;
- copia testo e dati in memoria;
- inizializza registri e stack pointer;
- chiama startup;
- startup chiama main;
- alla fine termina il programma.

---

## FC-0404 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega le direttive dell'assemblatore

### Retro

Punti:

- non sono istruzioni macchina;
- danno indicazioni all'assembler;
- `.data`;
- `.text`;
- `.word`;
- `.byte`;
- `.globl`;
- servono per segmenti, dati e simboli.

---

## FC-0405 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega pseudoistruzioni e fai esempi

### Retro

Punti:

- pseudoistruzione = assembly senza istruzione macchina corrispondente diretta;
- tradotta dall'assembler in una sequenza;
- `li $s0, 4000000` -> `lui` + `ori`;
- `move $t0, $t1` -> `add $t0, $zero, $t1`.

---

## FC-0406 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Come si carica una costante di 32 bit in MIPS?

### Retro

Punti:

- immediato da 16 bit;
- dividere costante in parte alta e bassa;
- `lui` carica parte alta;
- `ori` completa parte bassa;
- esempio `4000000 = 0x003D0900`.

---

## FC-0407 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega `jal` e `jr`

### Retro

Punti:

- `jal` significa jump and link;
- salta alla procedura;
- salva in `$ra` l'indirizzo dell'istruzione successiva;
- `$ra` e' registro 31;
- `jr registro` salta all'indirizzo contenuto nel registro;
- `jr $ra` torna al chiamante.

---

## FC-0408 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega il passaggio parametri in MIPS

### Retro

Punti:

- `$a0-$a3` per parametri;
- `$v0-$v1` per risultati;
- e' una convenzione software;
- dal punto di vista hardware sono registri normali;
- parametri possono essere dati o indirizzi;
- collegamento con `lw` e `la`.

---

## FC-0409 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega i sei passi di una procedura

### Retro

Punti:

1. impostare parametri;
2. trasferire controllo;
3. acquisire risorse;
4. eseguire compito;
5. mettere risultato in luogo accessibile al chiamante;
6. restituire controllo.

---

## FC-0410 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega syscall MIPS

### Retro

Punti:

- simula chiamate al sistema operativo;
- analoga a chiamata a procedura;
- codice syscall in `$v0`;
- parametri in `$a0-$a3`;
- eseguire `syscall`;
- esempio `print_int` codice 1 per valore;
- esempio `print_string` codice 4 per indirizzo.

---

## FC-0411 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Scrivere una procedura che somma due interi

### Retro

Punti:

- parametri in `$a0`, `$a1`;
- risultato in `$v0`;
- `add $v0, $a0, $a1`;
- ritorno con `jr $ra`.

---

## FC-0412 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Calcolare lunghezza di una stringa

### Retro

Punti:

- stringa termina con `\0`;
- passare indirizzo in `$a0`;
- usare `lb`;
- incrementare puntatore di 1;
- contare caratteri fino al terminatore;
- restituire risultato in `$v0`.

---

## FC-0413 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega la differenza tra registri `$t` e `$s`

### Retro

Punti:

- `$t` sono temporary;
- procedura chiamata puo' modificarli;
- se il chiamante vuole conservarli, li salva prima della chiamata;
- `$s` sono saved temporaries;
- la procedura chiamata deve preservarli se li usa;
- si salvano sullo stack.

---

## FC-0414 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega procedure foglia e non foglia

### Retro

Punti:

- foglia = non chiama altre procedure;
- non foglia = chiama altre procedure;
- ogni `jal` sovrascrive `$ra`;
- procedura non foglia deve salvare `$ra`;
- salvare e ripristinare avviene sullo stack.

---

## FC-0415 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega uso dello stack nelle procedure

### Retro

Punti:

- parametri oltre i primi 4;
- registri salvati;
- return address;
- frame pointer;
- variabili locali;
- dati con lifetime limitato alla procedura;
- stack cresce verso indirizzi piu' bassi;
- `$sp` decrementato all'inizio e incrementato alla fine.

---

## FC-0416 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega stack frame, `$sp` e `$fp`

### Retro

Punti:

- stack frame = blocco di memoria associato a una procedura;
- `$sp` punta alla prima parola del frame;
- `$fp` punta all'ultima parola del frame;
- frame spesso multiplo di 8 byte;
- esempio frame da 32 byte:
  - `addi $sp, $sp, -32`;
  - `addi $fp, $sp, 28`;
  - `sw $ra, 0($fp)`.

---

## FC-0417 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Descrivi prologo ed epilogo di procedura

### Retro

Punti:

- prologo:
  - allocare frame;
  - salvare registri da preservare;
  - impostare `$fp`;
- epilogo:
  - mettere risultato in `$v0/$v1`;
  - ripristinare registri;
  - liberare frame;
  - `jr $ra`.

---

## FC-0418 - asm - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/asm_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/asm_open_questions]].

### Fronte

Spiega l'esercizio `min_array`

### Retro

Punti:

- `main` passa indirizzo array in `$a0`;
- passa dimensione in `$a1`;
- chiama `min_array`;
- `min_array` e' non foglia perche' chiama `min2numeri`;
- salva `$ra` e registri necessari sullo stack;
- `min2numeri` confronta due numeri con `slt`;
- il minimo finale rimane in `$v0`;
- `main` stampa `$v0` tramite syscall `print_int`.

## FC-0419 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega il mappaggio diretto

### Retro

Punti:

- ogni blocco di memoria puo' andare in una sola posizione della cache;
- con blocchi da 1 word e indirizzi alla word: `index = indirizzo % numero_blocchi`;
- se il numero blocchi e' potenza di due, l'indice corrisponde agli ultimi bit;
- blocchi diversi possono avere stesso indice e causare conflitti;
- il tag serve a distinguere quale blocco e' davvero presente.

---

## FC-0420 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega TAG, INDEX e OFFSET

### Retro

Punti:

- indirizzo diviso in `TAG | INDEX | OFFSET`;
- index seleziona riga cache;
- offset seleziona word/byte dentro il blocco;
- tag distingue i blocchi di memoria che mappano sulla stessa riga;
- con indirizzi al byte e blocchi da 4 word l'offset e' 4 bit;
- formula: `tag_bits = address_bits - index_bits - offset_bits`.

---

## FC-0421 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega come simulare hit/miss in una cache direct-mapped

### Retro

Punti:

- calcola index e tag;
- controlla valid bit;
- se invalid, miss;
- se valid e tag uguale, hit;
- se valid e tag diverso, miss con sostituzione;
- su miss aggiorna riga con nuovo tag e dato;
- in cache inizialmente vuota i primi accessi a righe nuove sono miss.

---

## FC-0422 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega come calcolare la dimensione totale di una cache

### Retro

Punti:

- non basta contare i dati;
- per ogni blocco servono dati, tag e valid bit;
- calcolare numero blocchi;
- calcolare bit dati per blocco;
- calcolare tag;
- aggiungere 1 valid bit;
- moltiplicare per numero blocchi.

---

## FC-0423 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega la differenza tra direct-mapped e fully-associative

### Retro

Punti:

- direct-mapped: ogni blocco di memoria ha una sola riga possibile;
- fully-associative: un blocco puo' stare in qualunque riga;
- fully-associative riduce conflict miss;
- se cache piena serve politica di rimpiazzamento;
- LRU sostituisce il blocco usato meno recentemente.

---

## FC-0424 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega come si calcolano le prestazioni con hit probability e miss penalty

### Retro

Punti:

- `P(miss)=1-P(hit)`;
- usare media pesata secondo la convenzione della traccia;
- esempio slide: `0,75*5 + 0,25*15 = 7,5`;
- per istruzioni/sec: `frequenza_clock / CPI_medio`;
- esempio: `600MHz / 3 = 200 milioni istr/sec`.

---

## FC-0425 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega perche' si usa una gerarchia di memoria

### Retro

Punti:

- memoria ideale sarebbe grande, veloce ed economica;
- questo non e' possibile;
- memorie piu' veloci costano di piu' per bit;
- si usano piu' livelli;
- vicino alla CPU: veloce, piccolo, costoso;
- lontano dalla CPU: grande, lento, economico;
- i dati vengono trasferiti tra livelli adiacenti.

---

## FC-0426 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega il principio di localita

### Retro

Punti:

- un programma accede solo a una piccola porzione dello spazio di indirizzamento;
- localita temporale: riuso dello stesso elemento dopo poco tempo;
- localita spaziale: accesso a elementi con indirizzi vicini;
- la cache sfrutta entrambe;
- i programmi non vedono la gerarchia.

---

## FC-0427 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega hit, miss, hit rate e miss rate

### Retro

Punti:

- hit: dato trovato;
- miss: dato non trovato, serve livello sottostante;
- hit rate: frazione accessi trovati;
- miss rate: frazione accessi non trovati;
- `miss rate = 1 - hit rate`;
- tempo di hit;
- tempo di miss.

---

## FC-0428 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Confronta direct mapped, fully associative e set associative

### Retro

Punti:

- direct mapped: una sola possibile locazione, semplice e veloce, piu' conflict miss;
- fully associative: ogni blocco puo' stare ovunque, ricerca in tutte le linee, costosa perche' serve ricerca parallela;
- set associative: compromesso, un blocco puo' stare in N locazioni del suo set, richiede piu' comparatori e multiplexer.

---

## FC-0429 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega il valid bit e il dirty bit

### Retro

Punti:

- valid bit indica se la linea contiene dati validi;
- a cache vuota `valid = 0`;
- hit richiede valid bit attivo e tag uguale;
- dirty bit indica se i dati sono stati modificati in cache;
- dirty bit serve con write-back;
- se dirty = 1, prima del rimpiazzo bisogna scrivere in RAM.

---

## FC-0430 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega la gestione di un miss in lettura

### Retro

Punti:

- CPU in stallo;
- invio indirizzo a memoria;
- lettura dal livello inferiore;
- scrittura in cache di dato, tag e valid bit;
- riavvio dell'istruzione che ha causato il miss.

---

## FC-0431 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega le politiche di sostituzione

### Retro

Punti:

- direct mapped: non c'e' scelta;
- fully associative: tutti i blocchi candidati;
- set associative: scelta dentro il set;
- Random;
- LRU;
- FIFO;
- LFU;
- MRU;
- LRU sfrutta localita temporale.

---

## FC-0432 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega LRU

### Retro

Punti:

- Least Recently Used;
- sostituisce il blocco meno recentemente usato;
- usa lista ordinata, contatori o bit;
- contatore globale aumenta a ogni accesso;
- contatore locale aggiornato per il blocco acceduto;
- in set associative si applica solo dentro il set.

---

## FC-0433 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega write-through e write-back

### Retro

Punti:

- scrivere solo in cache crea incoerenza;
- write-through: scrive cache e livello inferiore, semplice e coerente, lento e piu' traffico bus;
- write-back: scrive solo in cache, aggiorna livello inferiore quando blocco dirty viene sostituito, richiede dirty bit, meno traffico ma piu' complesso.

---

## FC-0434 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega write allocate e no-write allocate

### Retro

Punti:

- write miss = scrittura su blocco non presente in cache;
- write allocate: carica blocco in cache e poi scrive, tipico con write-back;
- no-write allocate: scrive direttamente nel livello inferiore, tipico con write-through.

---

## FC-0435 - cache - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/cache_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/cache_open_questions]].

### Fronte

Spiega perche' blocchi piu' grandi possono aumentare la miss penalty

### Retro

Punti:

- blocchi grandi sfruttano localita spaziale;
- possono ridurre miss;
- pero' aumentano costo di ogni miss;
- se troppo grandi rispetto alla cache riducono il numero di blocchi disponibili;
- miss penalty = latenza prima parola + trasferimento resto blocco.

## FC-0436 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega la differenza tra rete combinatoria e sequenziale

### Retro

Punti:

- combinatoria: output dipende solo dagli input correnti;
- non ha memoria;
- esempi: porte, decoder, mux;
- sequenziale: dipende anche da stato/valori precedenti;
- ha memoria.

---

## FC-0437 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega le porte logiche fondamentali e derivate

### Retro

Punti:

- AND prodotto logico;
- OR somma logica;
- NOT negazione;
- NAND = NOT(AND);
- NOR = NOT(OR);
- XOR = disgiunzione esclusiva.

---

## FC-0438 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Perche NAND e NOR sono universali?

### Retro

Punti:

- qualunque funzione puo' essere costruita con AND/OR/NOT;
- NAND e NOR permettono di ottenere NOT e le altre operazioni;
- esempio `A NAND 1 = NOT(A)`.

---

## FC-0439 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega il decoder

### Retro

Punti:

- n ingressi;
- `2^n` uscite;
- input unsigned;
- una sola uscita attiva;
- uscita attiva corrisponde al valore decimale dell'input.

---

## FC-0440 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega il multiplexer

### Retro

Punti:

- detto selettore;
- `2^n` ingressi;
- `n` selettori;
- 1 uscita;
- formula 2-to-1;
- struttura con decoder, AND, OR.

---

## FC-0441 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega somma di prodotti e PLA

### Retro

Punti:

- selezionare righe con uscita 1;
- costruire minterm;
- OR dei minterm;
- PLA implementa funzioni come somma di prodotti.

---

## FC-0442 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega bus e array di elementi logici

### Retro

Punti:

- bus = insieme di linee trattate come segnale unico;
- operazioni a 32 bit richiedono array;
- mux 32 bit = 32 mux a 1 bit.

---

## FC-0443 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Come si ricava una funzione logica da un circuito?

### Retro

Punti:

- partire dagli ingressi;
- calcolare output intermedi;
- associare ogni porta alla relativa operazione;
- comporre la formula finale;
- semplificare solo se richiesto.

---

## FC-0444 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Come si calcola la sequenza di output di un circuito?

### Retro

Punti:

- usare l'ordine delle righe della tabella di input;
- per ogni riga calcolare le porte intermedie;
- valutare la porta finale;
- scrivere la sequenza nello stesso ordine.

---

## FC-0445 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Come si ricava una somma di prodotti da una tabella?

### Retro

Punti:

- prendere righe con uscita 1;
- per ogni riga costruire un prodotto;
- variabile negata se input 0;
- variabile diretta se input 1;
- fare OR di tutti i prodotti;
- esempio esercizio 5 o 6.

---

## FC-0446 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega l'universalita della porta NAND

### Retro

Punti:

- `NAND(x,y)=NOT(x AND y)`;
- `NOT(x)=NAND(x,x)`;
- `AND(x,y)=NAND(NAND(x,y),NAND(x,y))`;
- `OR(x,y)=NAND(NAND(x,x),NAND(y,y))`;
- quindi NAND permette di costruire NOT, AND e OR.

---

## FC-0447 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega l'esercizio del display a 7 segmenti

### Retro

Punti:

- costruire tabella di verita;
- input 0 accende orizzontali `a,d,g`;
- input 1 accende verticali `b,c,e,f`;
- punto `h` sempre spento;
- `a=d=g=not(input)`;
- `b=c=e=f=input`;
- `h=0`.

---

## FC-0448 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega il register file MIPS32

### Retro

Punti:

- legge due registri e puo' scriverne uno;
- ingressi: due registri da leggere, registro da scrivere, dato da scrivere, segnale Write;
- uscite: Read Data 1, Read Data 2;
- se Write=0 non scrive;
- se Write=1 scrive al fronte attivo del clock;
- leggere `$8` e `$9` restituisce i valori contenuti in quei registri.

---

## FC-0449 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega cos'e' il clock e come si calcola la frequenza

### Retro

Punti:

- onda quadra periodica;
- periodo predeterminato e costante;
- frequenza misurata in Hertz;
- `f=1/T`;
- esempi: `0,02 us -> 50 MHz`, `10 ns -> 100 MHz`.

---

## FC-0450 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega come costruire una FSM da una descrizione

### Retro

Punti:

- identificare stati;
- identificare input;
- identificare output;
- disegnare transizioni;
- costruire tabella stato/input/next;
- ricavare next-state function;
- per FSM Moore, output dipende dallo stato.

---

## FC-0451 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega la FSM del coin locker

### Retro

Punti:

- stati: Locked, Unlocked;
- input: Coin, Push;
- da Locked con Coin passa a Unlocked;
- da Locked con Push resta Locked;
- da Unlocked con Coin resta Unlocked;
- da Unlocked con Push passa a Locked.

---

## FC-0452 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega la FSM dell'ascensore a 2 piani

### Retro

Punti:

- stati: piano 0, piano 1;
- input: chiamata piano 0, chiamata piano 1;
- se chiamato all'altro piano, si sposta;
- se chiamato a entrambi i piani, prevale la chiamata al piano dove non si trova;
- funzione semplificata: `Next_state(p,ch0,ch1)=p*not(ch0)+not(p)*ch1`.

---

## FC-0453 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega la FSM del motore con A/S

### Retro

Punti:

- stati: spento/acceso;
- input A=accendi, S=spegni;
- S prevale su A;
- se spento si accende solo con A=1 e S=0;
- se acceso si spegne con S=1;
- funzione semplificata `next = not(S)*(A+state)`.

---

## FC-0454 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega la FSM della cassaforte

### Retro

Punti:

- sequenza corretta `2 -> 6 -> 5`;
- stati: q0, q1, q2, q3;
- q0 iniziale;
- q1 dopo 2;
- q2 dopo `2 -> 6`;
- q3 dopo `2 -> 6 -> 5`;
- input sbagliato riporta a q0.

---

## FC-0455 - circuiti - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/circuiti_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/circuiti_open_questions]].

### Fronte

Spiega la FSM delle lampadine

### Retro

Punti:

- output SCD;
- input I;
- se I=0 sequenza `100 -> 010 -> 001 -> 100`;
- se I=1 sequenza `110 -> 011 -> 101 -> 110`;
- 6 stati ammissibili;
- output dello stato coincide con configurazione lampadine.

## FC-0456 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega la differenza tra datapath e control unit

### Retro

Punti:

- datapath contiene e manipola dati;
- control unit genera segnali;
- mux selezionano sorgenti;
- segnali abilitano scritture;
- ALU control sceglie operazione ALU;
- tutto dipende dal tipo di istruzione.

---

## FC-0457 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i passi comuni dell'esecuzione di un'istruzione MIPS

### Retro

Punti:

- PC manda indirizzo a instruction memory;
- instruction memory restituisce istruzione;
- PC viene incrementato a PC+4;
- register file legge uno o due registri;
- dopo questi passi il flusso dipende dalla classe dell'istruzione.

---

## FC-0458 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega il datapath per una istruzione R-type

### Retro

Punti:

- legge due registri;
- ALU esegue operazione;
- risultato scritto in `rd`;
- `RegDst=1`;
- `ALUSrc=0`;
- `MemtoReg=0`;
- `RegWrite=1`;
- `ALUOp=10`.

---

## FC-0459 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega il datapath per `lw`

### Retro

Punti:

- legge registro base;
- sign-extend offset;
- ALU calcola indirizzo;
- data memory legge;
- dato letto scritto in `rt`;
- `RegDst=0`;
- `ALUSrc=1`;
- `MemtoReg=1`;
- `RegWrite=1`;
- `MemRead=1`.

---

## FC-0460 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega il datapath per `sw`

### Retro

Punti:

- legge registro base e registro dati;
- sign-extend offset;
- ALU calcola indirizzo;
- data memory scrive;
- non scrive nel register file;
- `ALUSrc=1`;
- `MemWrite=1`;
- `RegWrite=0`.

---

## FC-0461 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega il datapath per `beq`

### Retro

Punti:

- legge due registri;
- ALU sottrae;
- se risultato zero, `Zero=1`;
- branch target = `PC+4+(sign_extend(offset)<<2)`;
- PCSrc = `Branch AND Zero`;
- se branch non presa, PC = `PC+4`.

---

## FC-0462 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega perche serve `shift left 2` nel branch

### Retro

Punti:

- offset branch espresso in parole;
- istruzioni MIPS lunghe 4 byte;
- shift left 2 equivale a moltiplicare per 4;
- si ottiene offset in byte;
- target = `PC+4+(offset<<2)`.

---

## FC-0463 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega la tabella dei segnali di controllo single-cycle

### Retro

Punti:

- R-format scrive `rd`, usa ALU e non memoria;
- `lw` usa ALU per indirizzo, legge memoria, scrive `rt`;
- `sw` usa ALU per indirizzo, scrive memoria, non scrive registro;
- `beq` confronta con ALU, non scrive registri/memoria, usa Branch.

---

## FC-0464 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega single-cycle vs multicycle

### Retro

Punti:

- single-cycle: una istruzione per ciclo, ciclo lungo, controllo semplice;
- multicycle: istruzione in piu' cicli, ciclo piu' corto, risorse riusate;
- multicycle richiede registri intermedi;
- multicycle control come FSM;
- CPI single-cycle = 1, multicycle variabile.

---

## FC-0465 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i registri intermedi nel multicycle datapath

### Retro

Punti:

- `IR`: conserva istruzione;
- `MDR`: conserva dato letto da memoria;
- `A` e `B`: conservano valori letti dal register file;
- `ALUOut`: conserva risultato ALU;
- servono perche' i dati devono vivere tra cicli diversi.

---

## FC-0466 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega come viene scritto il PC nel multicycle

### Retro

Punti:

- `PCWrite` scrive PC incondizionatamente;
- `PCWriteCond` abilita scrittura condizionata per branch;
- `Zero` indica confronto vero;
- controllo finale: `PCWrite OR (PCWriteCond AND Zero)`.

---

## FC-0467 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Come si realizza un datapath?

### Retro

Punti:

- stabilire set di istruzioni;
- identificare componenti;
- stabilire metodologia di clocking;
- assemblare datapath;
- identificare segnali di controllo;
- analizzare implementazione di ogni istruzione;
- determinare setting dei segnali;
- assemblare logica di controllo.

---

## FC-0468 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega fetch, decode, execute

### Retro

Punti:

- fetch legge istruzione da memoria;
- l'indirizzo e' nel PC;
- istruzione salvata nell'Instruction Register;
- PC incrementato di 4;
- decode legge campi istruzione;
- opcode identifica tipo istruzione;
- funct code usato se necessario;
- execute esegue i passi specifici dell'istruzione.

---

## FC-0469 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega cosa serve per implementare il fetch

### Retro

Punti:

- instruction memory;
- PC;
- adder;
- PC contiene indirizzo istruzione;
- instruction memory restituisce istruzione;
- adder calcola `PC+4`.

---

## FC-0470 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega execute per R-Type secondo la Lezione 4

### Retro

Punti:

- usa register file e ALU;
- legge due registri;
- ALU esegue operazione;
- risultato scritto nel register file;
- segnali importanti: `RegWrite`, `ALU operation`.

---

## FC-0471 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega execute per load/store secondo la Lezione 4

### Retro

Punti:

- usa data memory;
- usa sign extend da 16 a 32 bit;
- ALU calcola indirizzo;
- `lw` legge da memoria e scrive nel registro;
- `sw` scrive in memoria;
- segnali importanti: `MemRead`, `MemWrite`.

---

## FC-0472 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega execute per beq secondo la Lezione 4

### Retro

Punti:

- legge due registri;
- ALU valuta condizione;
- segnale `Zero` indica uguaglianza;
- sign extend dell'offset;
- shift left 2;
- adder calcola branch target;
- control logic decide se usare branch target o `PC+4`.

---

## FC-0473 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Perche servono i multiplexer nel datapath?

### Retro

Punti:

- per integrare componenti condivisi;
- la stessa ALU serve per R-Type, load/store e branch;
- mux seleziona input ALU da registro o immediato;
- mux seleziona write-back da ALU o memoria;
- mux seleziona PC successivo tra `PC+4` e branch target.

---

## FC-0474 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Confronta single-cycle e multi-cycle secondo la Lezione 4

### Retro

Punti:

- single-cycle: un ciclo per istruzione, ciclo lungo quanto istruzione piu' lunga, spreco di tempo;
- multi-cycle: ciclo piu' corto, ogni istruzione usa piu' cicli, istruzioni diverse possono avere numero diverso di cicli.

---

## FC-0475 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega il datapath multi-ciclo

### Retro

Punti:

- istruzione divisa in piu' passi;
- ogni passo in un ciclo di clock;
- ciclo piu' corto rispetto al single-cycle;
- istruzioni diverse possono usare numeri diversi di cicli;
- unita funzionali riusate;
- meno replicazione;
- registri intermedi per salvare risultati parziali.

---

## FC-0476 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Quali registri aggiuntivi usa il datapath multi-ciclo?

### Retro

Punti:

- `IR`: Instruction Register, istruzione letta;
- `MDR`: Memory Data Register, dato letto dalla memoria;
- `A` e `B`: valori letti dal register file;
- `ALUOut`: output della ALU;
- servono per conservare valori tra cicli successivi.

---

## FC-0477 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i primi due passi comuni nel multi-ciclo

### Retro

Punti:

- fetch: `IR <- M[PC]`, `PC <- PC+4`;
- decode/register fetch: `A <- Reg[IR[25:21]]`, `B <- Reg[IR[20:16]]`;
- in decode si calcola anche `ALUOut <- PC + (sign-extend(IR[15:0]) << 2)`;
- il branch target viene precomputato.

---

## FC-0478 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i passi di una R-Type nel multi-ciclo

### Retro

Punti:

- fetch;
- decode/register fetch;
- execute: `ALUOut <- A op B`;
- completion: `Reg[IR[15:11]] <- ALUOut`;
- totale 4 passi.

---

## FC-0479 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i passi di `lw` nel multi-ciclo

### Retro

Punti:

- fetch;
- decode/register fetch;
- address computation: `ALUOut <- A + sign-extend(IR[15:0])`;
- memory access: `MDR <- M[ALUOut]`;
- write-back: `Reg[IR[20:16]] <- MDR`;
- totale 5 passi.

---

## FC-0480 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i passi di `sw` nel multi-ciclo

### Retro

Punti:

- fetch;
- decode/register fetch;
- address computation: `ALUOut <- A + sign-extend(IR[15:0])`;
- memory write: `M[ALUOut] <- B`;
- totale 4 passi.

---

## FC-0481 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i passi di `beq` nel multi-ciclo

### Retro

Punti:

- fetch;
- decode/register fetch con calcolo anticipato branch target in `ALUOut`;
- branch completion: confronta `A` e `B`;
- se uguali, `PC <- ALUOut`;
- segnali: `ALUOp=01`, `PCWriteCond`, `PCSource=01`;
- totale 3 passi.

---

## FC-0482 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i passi di `j` nel multi-ciclo

### Retro

Punti:

- fetch;
- decode;
- jump completion: `PC <- {PC[31:28], IR[25:0] << 2}`;
- segnali: `PCWrite`, `PCSource=10`;
- totale 3 passi.

---

## FC-0483 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i segnali di controllo a 1 bit del multi-ciclo

### Retro

Punti:

- `RegDst`: rt/rd;
- `RegWrite`: scrive register file;
- `ALUSrcA`: PC/A;
- `MemRead`: legge memoria;
- `MemWrite`: scrive memoria;
- `MemtoReg`: ALUOut/MDR;
- `IorD`: PC/ALUOut come indirizzo memoria;
- `IRWrite`: scrive IR;
- `PCWrite`: scrive PC;
- `PCWriteCond`: scrive PC se Zero attivo.

---

## FC-0484 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega i segnali di controllo a 2 bit del multi-ciclo

### Retro

Punti:

- `ALUOp`: `00` add, `01` subtract, `10` funct;
- `ALUSrcB`: `00` B, `01` 4, `10` immediato esteso, `11` immediato esteso shiftato;
- `PCSource`: `00` ALU output, `01` ALUOut branch target, `10` jump target.

---

## FC-0485 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega la FSM di controllo multi-ciclo

### Retro

Punti:

- la control unit e' una FSM;
- state register memorizza stato corrente;
- blocco combinatorio/PLA calcola next-state e output;
- opcode determina il tipo di istruzione;
- per R-Type serve anche funct code;
- ogni stato produce segnali di controllo;
- dopo completamento istruzione si torna a fetch.

---

## FC-0486 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega il controllo a due livelli

### Retro

Punti:

- primo livello: opcode determina classe istruzione;
- secondo livello: per R-Type il funct code determina operazione ALU;
- state register mantiene lo stato corrente;
- PLA/blocco combinatorio calcola next-state e output;
- output controllano datapath.

---

## FC-0487 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Distingui eccezione e interruzione

### Retro

Punti:

- eccezione: evento sincrono;
- eccezione: generata dentro il processore;
- eccezione: legata all'esecuzione di una istruzione;
- esempi: overflow, istruzione non valida, errore memoria;
- interruzione: evento asincrono;
- interruzione: generata fuori dal processore;
- esempio: fine operazione I/O;
- interruzione gestita tra due istruzioni consecutive.

---

## FC-0488 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega la gestione generale di una eccezione

### Retro

Punti:

- interrompere il programma corrente;
- salvare almeno parte dello stato;
- salvare un indirizzo utile per riprendere o diagnosticare;
- saltare a un handler del sistema operativo;
- eseguire l'handler;
- se possibile ripristinare lo stato e continuare;
- se non e' possibile, terminare il programma.

---

## FC-0489 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Confronta indirizzo fisso e interruzioni vettorizzate

### Retro

Punti:

- indirizzo fisso: si salta sempre allo stesso handler;
- la causa viene salvata in un registro dedicato, per esempio `Cause`;
- l'handler legge `Cause` e decide cosa fare;
- interruzioni vettorizzate: cause diverse hanno handler diversi;
- un vettore associa la causa all'indirizzo dell'handler;
- MIPS nella lezione usa indirizzo fisso con `Cause`.

---

## FC-0490 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega come MIPS gestisce una eccezione

### Retro

Punti:

- individua evento e causa;
- scrive la causa in `Cause`;
- salva in `EPC` l'indirizzo dell'istruzione corrente;
- nel multi-ciclo della lezione: `EPC <- PC - 4`;
- carica `PC = 0x80000180`;
- l'handler usa `Cause` ed `EPC`;
- altri registri non vengono salvati automaticamente dal processore nel modello MIPS.

---

## FC-0491 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega le modifiche al datapath per gestire eccezioni

### Retro

Punti:

- aggiungere registro `EPC`;
- aggiungere registro `Cause`;
- aggiungere segnale `EPCWrite`;
- aggiungere segnale `CauseWrite`;
- aggiungere selezione `IntCause`;
- estendere il mux del `PC` con `PCSource=11`;
- `PCSource=11` seleziona `0x80000180`;
- aggiungere stati FSM per istruzione non valida e overflow.

---

## FC-0492 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Spiega il ruolo dei registri CP0 nelle eccezioni

### Retro

Punti:

- `BadVAddr` numero 8: indirizzo problematico;
- `Status` numero 12: stato e maschere;
- `Cause` numero 13: causa dell'evento;
- `EPC` numero 14: indirizzo dell'istruzione coinvolta;
- `mfc0` legge da CP0;
- `mtc0` scrive su CP0.

---

## FC-0493 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Analizza l'esempio di overflow della lezione

### Retro

Punti:

- `li $t0, 0x7fffffff`;
- `li $t1, 2`;
- `add $a0, $t0, $t1` genera overflow;
- `0x7fffffff` e' il massimo positivo signed a 32 bit;
- dopo l'eccezione `PC = 0x80000180`;
- `EPC = 0x00400030`;
- `Cause = 0x00000030`;
- `BadVAddr = 0x00000000`;
- il messaggio "Exception occurred" e' prodotto dal simulatore.

---

## FC-0494 - datapath - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/datapath_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/datapath_open_questions]].

### Fronte

Analizza l'esercizio con accesso memoria non allineato

### Retro

Punti:

- `dato` si trova a `0x10010000`;
- `lw $t1, 0($t0)` e' allineata;
- `lw $t2, 3($t0)` calcola `0x10010003`;
- una `lw` richiede indirizzo multiplo di 4;
- l'istruzione genera eccezione;
- `BadVAddr = 0x10010003`;
- `Cause = AdEL`;
- se `la` e' contata come singola istruzione, `EPC = 0x0040002c`;
- in simulatore `la` puo' espandersi e cambiare gli indirizzi effettivi.

## FC-0495 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega cos'e' l'Input/Output

### Retro

Punti:

- comunicazione tra CPU e periferiche;
- serve un canale di comunicazione;
- CPU e periferiche possono essere molto diverse;
- servono interfacce standard hardware e software;
- la soluzione migliore dipende dal contesto.

---

## FC-0496 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il bus di sistema

### Retro

Punti:

- collega processore, memoria e periferiche;
- Data Bus: dati e istruzioni;
- Control Bus: tipo di operazione e sincronizzazione;
- Address Bus: indirizzi;
- vantaggi: costo, semplicita, flessibilita;
- svantaggi: bus condiviso, collo di bottiglia, necessita di protocollo di accesso.

---

## FC-0497 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il Memory Mapped I/O

### Retro

Punti:

- alcuni indirizzi rappresentano registri di periferica;
- registro di stato;
- registro dati;
- CPU usa load/store;
- QTSPIM usa questo modello;
- normalmente accessibile solo al sistema operativo;
- QTSPIM non implementa la separazione tra SO e programmi utente.

---

## FC-0498 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il Programmed I/O

### Retro

Punti:

- tecnica software;
- CPU controlla stato e trasferimento;
- periferica passiva;
- polling/busy waiting;
- vantaggio: latenza minima;
- svantaggio: CPU occupata e sprecata.

---

## FC-0499 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega l'I/O ad interrupt

### Retro

Punti:

- periferica invia interrupt;
- interrupt = evento asincrono;
- CPU invia acknowledge;
- salvataggio contesto;
- handler/gestore eccezioni;
- trasferimento dati;
- ritorno al programma;
- niente busy waiting;
- overhead e latenza maggiore rispetto al polling secondo la dispensa.

---

## FC-0500 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il DMA

### Retro

Punti:

- Direct Memory Access;
- hardware dedicato;
- CPU configura trasferimento;
- registri aggiuntivi: indirizzo e quantita;
- periferica/controller trasferisce direttamente da o verso memoria;
- CPU libera;
- completamento tramite interrupt;
- QTSPIM non supporta DMA.

---

## FC-0501 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Confronta Programmed I/O, Interrupt I/O e DMA

### Retro

Punti:

- Programmed I/O: polling, latenza minima, CPU sprecata;
- Interrupt I/O: periferica segnala, niente busy waiting, overhead interrupt, latenza maggiore;
- DMA: trasferimento hardware diretto, CPU libera, banda massima, richiede hardware dedicato.

---

## FC-0502 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega banda passante e latenza nell'I/O

### Retro

Punti:

- banda passante = quantita di dati trasferiti per unita di tempo;
- latenza = tempo tra periferica pronta e dato trasferito;
- Programmed I/O: banda alta e latenza minima, ma CPU occupata;
- Interrupt I/O: banda minore e latenza maggiore per overhead;
- DMA: banda massima e latenza minima secondo la dispensa.

---

## FC-0503 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il terminal device SPIM

### Retro

Punti:

- SPIM simula una periferica terminal device;
- permette input da tastiera e output su console;
- richiede `Enable Mapped I/O`;
- e' diviso in Receiver e Transmitter;
- Receiver legge caratteri ASCII;
- Transmitter stampa caratteri ASCII;
- sono indipendenti: serve eco esplicito.

---

## FC-0504 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega i quattro registri memory-mapped del terminal device

### Retro

Punti:

- Receiver Control `0xffff0000`;
- Receiver Data `0xffff0004`;
- Transmitter Control `0xffff0008`;
- Transmitter Data `0xffff000c`;
- registri di controllo: ready bit e interrupt enable bit;
- registri dati: 8 bit ASCII;
- Receiver Data valido solo se ready=1;
- scrivere Transmitter Data e' valido solo se Transmitter ready=1.

---

## FC-0505 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il busy wait su Receiver in SPIM

### Retro

Punti:

- CPU legge Receiver Control;
- isola bit 0 con `andi`;
- se bit 0 = 0, ripete il ciclo;
- se bit 0 = 1, legge Receiver Data;
- lettura di Receiver Data azzera il ready bit;
- poi il programma puo' stampare o salvare il carattere.

---

## FC-0506 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega come abilitare interrupt da tastiera in SPIM

### Retro

Punti:

- abilitare interrupt globali nella CPU con Status bit 0;
- abilitare interrupt mask del Receiver nello Status;
- abilitare interrupt enable bit nel Receiver Control;
- usare `mfc0` e `mtc0` per Status;
- usare `lw/sw` su `0xffff0000` per Receiver Control;
- interrupt effettivo richiede sia abilitazione periferica sia CPU.

---

## FC-0507 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il ruolo dei registri Status e Cause

### Retro

Punti:

- Status contiene interrupt enable globale;
- Status contiene interrupt mask;
- Status contiene exception level;
- Cause contiene exception type;
- Cause contiene pending interrupt bits;
- CPU viene interrotta solo se interrupt e' pending in Cause e abilitato in Status;
- in interrupt l'exception code e' 0.

---

## FC-0508 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega l'esempio di interrupt handler per Receiver

### Retro

Punti:

- controlla Cause register copiato in `$k0`;
- isola pending interrupt bits;
- verifica se e' interrupt da Receiver;
- disabilita temporaneamente interrupt da Receiver nella periferica;
- disabilita interrupt da Receiver nella CPU;
- legge il carattere da Receiver Data;
- stampa/gestisce il carattere;
- riabilita interrupt a fine handler.

---

## FC-0509 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega come si calcola l'uso CPU nei trasferimenti I/O

### Retro

Punti:

- Programmed I/O: cicli utili per byte/word, tempo periferica, cicli totali disponibili, percentuale;
- Interrupt: interrupt al secondo, cicli per interrupt, rapporto con frequenza CPU;
- DMA: costo setup + interrupt finale, DMA al secondo, cicli CPU usati, rapporto con frequenza CPU;
- risultati tipici: `0,00008%`, `50%`, `0,3%`, `10^-11`, `2%`, `80%`.

---

## FC-0510 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega perche' si usa DMA

### Retro

Punti:

- DMA = Direct Memory Access;
- supera limiti di banda e latenza dell'I/O a interrupt;
- evita busy wait;
- rende periferica autonoma nell'accesso alla memoria;
- utile per trasferimenti veloci di grandi quantita di dati;
- libera la CPU dal trasferimento elementare.

---

## FC-0511 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega i registri necessari per DMA

### Retro

Punti:

- registri base: controllo/stato e dati;
- registri aggiuntivi: indirizzo di memoria e quantita dati;
- sono mappati in memoria;
- servono per sapere dove trasferire e quanti dati trasferire;
- il contatore viene aggiornato durante il trasferimento.

---

## FC-0512 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega i quattro passi del DMA

### Retro

Punti:

- predisposizione: CPU imposta indirizzo e quantita;
- attivazione: CPU avvia trasferimento con un bit di controllo e poi puo' fare altro;
- trasferimento elementare: periferica accede alla memoria, trasferisce dato, aggiorna puntatore e contatore;
- se `Cont > 0`, continua con un altro trasferimento elementare;
- se `Cont = 0`, il trasferimento e' finito;
- interruzione finale: periferica genera interrupt per notificare la fine.

---

## FC-0513 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il problema dell'arbitraggio nel DMA

### Retro

Punti:

- periferica accede direttamente alla memoria;
- anche la CPU puo' voler accedere alla memoria;
- esempi CPU: fetch istruzione, `lw`, `sw`;
- serve arbitraggio per decidere chi usa il bus;
- nel corso i dettagli non vengono trattati;
- richiede linee di controllo e interfacce piu' complesse.

---

## FC-0514 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega perche' il DMA ha banda massima e latenza minima

### Retro

Punti:

- CPU non esegue istruzioni per ogni trasferimento;
- trasferimento diretto tra periferica e memoria;
- la CPU configura e poi puo' fare altro;
- banda massima perche' non c'e' passaggio continuo attraverso la CPU;
- latenza minima perche' l'unico ritardo rilevante e' ottenere accesso al bus;
- a fine trasferimento si usa interrupt finale.

---

## FC-0515 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega perche' si usano gli interrupt

### Retro

Punti:

- servono a liberare la CPU dal busy wait;
- permettono alla CPU di fare altro mentre la periferica lavora;
- la periferica segnala quando e' pronta;
- richiedono una linea di richiesta interrupt;
- richiedono una leggera complicazione hardware.

---

## FC-0516 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il flusso di gestione di un interrupt

### Retro

Punti:

- periferica genera interrupt;
- controllo passa automaticamente alla routine nel kernel;
- save dello stato;
- identificazione periferica;
- gestione periferica / trasferimento dati;
- restore dello stato;
- ritorno dall'interrupt con `rfe`;
- ripresa dall'istruzione successiva all'ultima eseguita.

---

## FC-0517 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il problema dell'identificazione della periferica

### Retro

Punti:

- con una sola linea di interrupt la CPU sa solo che una periferica ha interrotto;
- non sa quale;
- deve controllare i bit di stato delle periferiche;
- questa operazione e' onerosa se le periferiche sono molte;
- la vettorizzazione serve a migliorare questo aspetto.

---

## FC-0518 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega la vettorizzazione degli interrupt

### Retro

Punti:

- la periferica invia un codice identificativo;
- esiste una base del vettore delle interruzioni;
- il codice viene usato come spiazzamento;
- la CPU esegue il gestore a `base_vettore + codice_periferica`;
- il vettore contiene gli indirizzi dei gestori;
- MIPS32 ha un unico gestore e usa i bit del Cause register.

---

## FC-0519 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il mascheramento degli interrupt

### Retro

Punti:

- serve a disabilitare temporaneamente gli interrupt;
- utile quando non si vuole essere interrotti;
- esempio: mentre si sta gia' gestendo un interrupt;
- mascheramento globale: un bit abilita/disabilita tutti gli interrupt;
- mascheramento per linea: AND tra Cause bit e mask bit;
- in MIPS si usano i bit 8-15 dello Status register;
- esistono interrupt non mascherabili per emergenze.

---

## FC-0520 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega perche' l'I/O ad interrupt ha minore banda e maggiore latenza rispetto al controllo di programma

### Retro

Punti:

- per ogni trasferimento bisogna attraversare piu' codice;
- overhead iniziale;
- passaggio alla routine interrupt;
- save dello stato;
- identificazione periferica;
- gestione;
- restore;
- ritorno;
- quindi il trasferimento richiede piu' tempo.

---

## FC-0521 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il modello di bus di sistema usato nel corso

### Retro

Punti:

- modello didattico con unico bus;
- usato sia per memoria sia per periferiche;
- composto da bus dati, controllo, indirizzi;
- le architetture reali possono usare gerarchie di bus;
- nel corso ci si limita al modello semplificato.

---

## FC-0522 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il Memory Mapped I/O secondo il modello del corso

### Retro

Punti:

- i registri della periferica appaiono in memoria;
- ogni registro ha una locazione dedicata;
- lo spazio oltre `0x7FFFFFFC` e' riservato al sistema e usato anche per periferiche;
- accedere a periferiche diventa simile a leggere/scrivere memoria;
- non tutte le architetture usano questo schema.

---

## FC-0523 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega come viene selezionata una periferica

### Retro

Punti:

- la CPU pone un indirizzo sul bus indirizzi;
- ogni periferica ha un circuito di selezione;
- la selezione si attiva solo se la combinazione di bit corrisponde all'indirizzo della periferica;
- solo la periferica selezionata partecipa al trasferimento.

---

## FC-0524 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega l'interfaccia di una periferica

### Retro

Punti:

- CPU comunica con la periferica tramite registri;
- due registri principali: stato e dati;
- registro stato: dice se periferica pronta/occupata;
- registro dati: contiene il dato da leggere o scrivere;
- insieme costituiscono l'interfaccia della periferica.

---

## FC-0525 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega l'esempio della stampante

### Retro

Punti:

- stampante pronta se ha finito di stampare il dato precedente;
- quando pronta scrive 1 nel registro di stato;
- CPU legge registro di stato;
- se trova 1, scrive prossimo carattere nel registro dati;
- dopo la scrittura, stato diventa 0;
- CPU deve attendere che torni a 1.

---

## FC-0526 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega le periferiche in PCSPIM

### Retro

Punti:

- PCSPIM simula tastiera e console;
- tastiera = Receiver;
- console = Transmitter;
- entrambe usano registri memory-mapped;
- servono quattro registri: Receiver Control, Receiver Data, Transmitter Control, Transmitter Data;
- Receiver e Transmitter sono indipendenti;
- un tasto premuto non appare automaticamente su console;
- serve eco esplicito.

---

## FC-0527 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega Receiver Control e Receiver Data

### Retro

Punti:

- Receiver Control usa bit 0 e 1;
- bit 0 Ready;
- bit 1 Interrupt Enable;
- Ready = 1 se e' stato ricevuto un carattere;
- Ready e' a sola lettura;
- Receiver Data usa i primi 8 bit;
- contiene codice ASCII del tasto premuto;
- codice valido solo se Ready = 1;
- dopo lettura di Receiver Data, Ready torna a 0.

---

## FC-0528 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega Transmitter Control e Transmitter Data

### Retro

Punti:

- Transmitter Control usa bit 0 e 1;
- bit 0 Ready;
- bit 1 Interrupt Enable;
- Ready = 1 se puo' inviare un nuovo carattere;
- Ready = 0 se sta ancora scrivendo il carattere precedente;
- Transmitter Data usa i primi 8 bit;
- contiene codice ASCII del carattere da stampare;
- se si scrive quando Ready = 0, il carattere va perso.

---

## FC-0529 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il controllo di programma

### Retro

Punti:

- tecnica piu' semplice;
- CPU controlla stato periferica;
- se periferica non pronta, CPU continua a controllare;
- se periferica pronta, CPU trasferisce il dato;
- ciclo `READY?`;
- busy wait;
- latenza minima;
- CPU sprecata durante l'attesa.

---

## FC-0530 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega i trasferimenti multipli con controllo di programma

### Retro

Punti:

- spesso bisogna trasferire piu' di un byte;
- si usano due cicli: ciclo interno per attendere ready, ciclo esterno per trasferire tutti i dati;
- bisogna decrementare contatore;
- bisogna incrementare puntatore;
- bisogna testare fine trasferimento;
- il busy wait puo' rendere il metodo inefficiente.

---

## FC-0531 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega perche' alcune periferiche sono critiche

### Retro

Punti:

- periferiche diverse hanno urgenze diverse;
- una stampante e' lenta e spesso non critica;
- un disco puo' generare dati che devono essere letti prima che vengano persi/sovrascritti;
- il controllo di programma non sempre basta;
- servono interrupt o DMA.

---

## FC-0532 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega cosa si intende per Input/Output nella lezione 2025-2026

### Retro

Punti:

- insieme di architetture e dispositivi;
- trasferimento di informazioni da e verso l'elaboratore;
- dispositivi eterogenei per velocita, latenza, sincronizzazione e modalita di interazione;
- necessita di tecniche diverse di gestione.

---

## FC-0533 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega il bus di sistema nella lezione 2025-2026

### Retro

Punti:

- nel corso si usa un bus comune;
- collega CPU, memoria e periferiche;
- contiene dati, indirizzi e segnali di controllo;
- bus dati: dati e istruzioni;
- bus controllo: operazioni e sincronizzazione;
- bus indirizzi: indirizzi memoria/periferica;
- vantaggi: flessibilita, semplicita, basso costo;
- svantaggio: gestione complessa del canale condiviso.

---

## FC-0534 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega le periferiche e le interfacce nella lezione 2025-2026

### Retro

Punti:

- periferiche = dispositivi per I/O;
- collegate tramite bus e/o interfacce;
- interfacce standardizzate;
- componente hardware: controllore;
- componente software: driver;
- interfaccia con registri dati/buffer e registri di stato.

---

## FC-0535 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega le periferiche mappate in memoria nella lezione 2025-2026

### Retro

Punti:

- parte della memoria riservata al sistema e' usata per periferiche;
- ogni periferica ha spazio dedicato e identificatore/indirizzo unico;
- registri dell'interfaccia mappati in memoria;
- non accessibili direttamente da programmi utente;
- utenti passano dal sistema operativo;
- per la CPU accesso simile a memoria, per esempio `lw`/`sw`;
- non tutte le architetture usano questa soluzione.

---

## FC-0536 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega i passi semplificati dell'I/O

### Retro

Punti:

- CPU interroga stato della periferica;
- periferica restituisce stato;
- se pronta, CPU richiede trasferimento;
- CPU invia o riceve dati.

---

## FC-0537 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega Programmed I/O nella lezione 2025-2026

### Retro

Punti:

- periferica passiva;
- CPU controlla e trasferisce;
- CPU predispone controllore periferica;
- CPU interroga registro stato;
- attende ready bit;
- vantaggio: risposta veloce al ready bit;
- svantaggio: CPU bloccata in busy waiting.

---

## FC-0538 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega Interrupt Driven I/O nella lezione 2025-2026

### Retro

Punti:

- interrupt = evento asincrono;
- periferica segnala attenzione sul bus controllo;
- attiva interrupt request;
- CPU se ne accorge, per esempio in fetch;
- CPU invia interrupt acknowledge;
- CPU salva contesto;
- esegue procedura di risposta;
- riprende programma interrotto;
- vantaggio: no busy waiting;
- svantaggio: CPU gestisce ancora trasferimento.

---

## FC-0539 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Spiega DMA nella lezione 2025-2026

### Retro

Punti:

- Direct Memory Access;
- usato per trasferire velocemente grandi quantita di dati;
- periferica autonoma nell'accesso alla memoria;
- CPU non interviene nel trasferimento;
- servono due registri aggiuntivi:
  - indirizzo memoria;
  - quantita dati;
- anche questi registri sono memory-mapped;
- a fine trasferimento periferica invia interrupt.

---

## FC-0540 - io - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/io_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/io_open_questions]].

### Fronte

Confronta le prestazioni delle tre tecniche I/O nella lezione 2025-2026

### Retro

Punti:

- definire banda passante;
- definire latenza;
- Programmed I/O: banda alta, latenza minima, busy waiting;
- Interrupt I/O: banda minore, latenza maggiore, piu' operazioni da eseguire;
- DMA: banda massima, latenza minima, CPU non esegue istruzioni per il trasferimento.

## FC-0541 - isa - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/isa_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/isa_open_questions]].

### Fronte

Spiega il funzionamento di `lw` e `sw` in MIPS

### Retro

### Risposta attesa

`lw` e `sw` sono istruzioni I-type che usano indirizzamento base + offset. L'indirizzo effettivo e' `contenuto registro base + offset`. `lw` trasferisce una word da memoria a registro, quindi `rt` e' destinazione. `sw` trasferisce una word da registro a memoria, quindi `rt` e' sorgente. Gli offset sono in byte e una word vale 4 byte.

### Punti da includere

- I-type.
- Registro base + offset.
- Offset in byte.
- Differenza del ruolo di `rt`.

## FC-0542 - isa - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/isa_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/isa_open_questions]].

### Fronte

Spiegare jump J-type

### Retro

Punti:

- campo target da 26 bit;
- indirizzo effettivo costruito con primi 4 bit del PC, target, `00`;
- istruzioni allineate a word;
- se i primi 4 bit non coincidono, il salto non e' possibile con singola `j`.

## FC-0543 - isa - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/isa_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/isa_open_questions]].

### Fronte

Spiegare branch offset

### Retro

Punti:

- branch I-type;
- offset su 16 bit;
- offset indica numero di istruzioni/word;
- per indirizzo byte si moltiplica per 4;
- attenzione a PC gia incrementato o meno.

## FC-0544 - memoria - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/memoria_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/memoria_open_questions]].

### Fronte

Come si calcola l'altezza di una RAM e il numero di bit di indirizzo?

### Retro

Punti:

- convertire capacita totale in bit;
- convertire dimensione parola in bit;
- numero parole = capacita / dimensione parola;
- se numero parole = `2^n`, servono `n` bit di indirizzo;
- esempio `4096 Kbit`, parola `4 byte` -> `2^17` parole -> `17 bit`.

---

## FC-0545 - memoria - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/memoria_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/memoria_open_questions]].

### Fronte

Spiega SRAM e DRAM

### Retro

Punti:

- SRAM: piu' veloce, piu' piccola, volatile, no refresh;
- DRAM: piu' grande, piu' lenta, volatile, refresh periodico;
- refresh ritarda accessi circa 1%-2%;
- DRAM 5-10 volte piu' lente delle SRAM secondo materiale.

## FC-0546 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Spiega la differenza tra circuiti combinatori e sequenziali

### Retro

Punti:

- combinatori: dipendono solo dagli input;
- sequenziali: dipendono anche dallo stato;
- lo stato e' informazione memorizzata;
- circuiti sequenziali = elementi di memoria + rete combinatoria;
- esempi: latch, flip-flop, register file.

---

## FC-0547 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Spiega cos'e' il clock

### Retro

Punti:

- segnale periodico a onda quadra;
- periodo `T`;
- frequenza `F = 1/T`;
- rising edge e falling edge;
- sincronizza scrittura e aggiornamento dello stato;
- il periodo deve permettere stabilita' degli output.

---

## FC-0548 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Spiega l'SR latch

### Retro

Punti:

- circuito asincrono;
- composto da due NOR concatenate;
- memorizza un bit;
- `S = Set`, `R = Reset`;
- `S=R=0` mantiene;
- `S=1,R=0` set;
- `S=0,R=1` reset;
- `S=R=1` configurazione proibita/instabile.

---

## FC-0549 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Spiega perche serve il clock nei circuiti sequenziali

### Retro

Punti:

- gli ingressi del latch possono provenire da circuiti combinatori;
- gli output combinatori si stabilizzano dopo un certo ritardo;
- bisogna evitare di memorizzare valori intermedi;
- il clock abilita la scrittura solo in momenti controllati;
- il circuito diventa sincrono.

---

## FC-0550 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Spiega D latch e D flip-flop

### Retro

Punti:

- D latch elimina la combinazione proibita dell'SR latch;
- quando clock deasserted mantiene;
- quando clock asserted memorizza/segue D;
- D flip-flop = due D latch in serie, master e slave;
- flip-flop edge-triggered;
- nel PDF: falling triggered.

---

## FC-0551 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Spiega setup time e hold time

### Retro

Punti:

- setup time: dato stabile prima del fronte attivo;
- hold time: dato stabile dopo il fronte attivo;
- il periodo di clock deve essere sufficiente;
- se non rispettati, possibile memorizzazione errata/instabile.

---

## FC-0552 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Spiega cos'e' un register file

### Retro

Punti:

- memoria veloce dentro la CPU;
- contiene registri temporanei;
- ogni bit e' memorizzato in un D flip-flop;
- mux per leggere;
- decoder per scrivere;
- segnali di controllo e clock per gestire scrittura;
- collegamento con datapath e ALU.

---

## FC-0553 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Spiega il funzionamento dell'S-R latch con NOR

### Retro

Punti:

- e' composto da due porte NOR concatenate;
- ha input `S` e `R`;
- ha uscite `Q` e `Q'`;
- `S=0,R=0` mantiene il valore precedente;
- `S=0,R=1` resetta, quindi `Q=0`;
- `S=1,R=0` setta, quindi `Q=1`;
- `S=1,R=1` e' proibito perche' produce `Q=0,Q'=0`.

---

## FC-0554 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Perche `S=1,R=1` e' proibito?

### Retro

Punti:

- in un latch NOR entrambe le NOR ricevono almeno un ingresso a 1;
- quindi entrambe producono 0;
- si ottiene `Q=0` e `Q'=0`;
- questo viola la condizione `Q'=NOT(Q)`;
- percio' e' una configurazione non valida.

---

## FC-0555 - sequenziali - aperta

Provenienza: `ufficiale_kb`. Stato: `confirmed`.

Fonte: `06_exam_training/open_questions/sequenziali_open_questions.md`.

Riferimenti: [[06_exam_training/open_questions/sequenziali_open_questions]].

### Fronte

Cosa significa che un S-R latch e' stabile?

### Retro

Punti:

- il circuito ha retroazione;
- le uscite vengono reinserite come ingressi;
- uno stato e' stabile se, reinserendo le uscite, si ottengono gli stessi valori;
- esempi validi stabili: reset `Q=0,Q'=1`, set `Q=1,Q'=0`, hold;
- `S=1,R=1` puo' produrre un valore stabile ma non valido perche' non complementare.

