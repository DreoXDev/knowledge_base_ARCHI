# Domande aperte - Datapath e control

Fonte: `Cap5_Datapath.pdf`. Affidabilita: alta.

## Spiega la differenza tra datapath e control unit

Punti:

- datapath contiene e manipola dati;
- control unit genera segnali;
- mux selezionano sorgenti;
- segnali abilitano scritture;
- ALU control sceglie operazione ALU;
- tutto dipende dal tipo di istruzione.

---

## Spiega i passi comuni dell'esecuzione di un'istruzione MIPS

Punti:

- PC manda indirizzo a instruction memory;
- instruction memory restituisce istruzione;
- PC viene incrementato a PC+4;
- register file legge uno o due registri;
- dopo questi passi il flusso dipende dalla classe dell'istruzione.

---

## Spiega il datapath per una istruzione R-type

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

## Spiega il datapath per `lw`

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

## Spiega il datapath per `sw`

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

## Spiega il datapath per `beq`

Punti:

- legge due registri;
- ALU sottrae;
- se risultato zero, `Zero=1`;
- branch target = `PC+4+(sign_extend(offset)<<2)`;
- PCSrc = `Branch AND Zero`;
- se branch non presa, PC = `PC+4`.

---

## Spiega perche serve `shift left 2` nel branch

Punti:

- offset branch espresso in parole;
- istruzioni MIPS lunghe 4 byte;
- shift left 2 equivale a moltiplicare per 4;
- si ottiene offset in byte;
- target = `PC+4+(offset<<2)`.

---

## Spiega la tabella dei segnali di controllo single-cycle

Punti:

- R-format scrive `rd`, usa ALU e non memoria;
- `lw` usa ALU per indirizzo, legge memoria, scrive `rt`;
- `sw` usa ALU per indirizzo, scrive memoria, non scrive registro;
- `beq` confronta con ALU, non scrive registri/memoria, usa Branch.

---

## Spiega single-cycle vs multicycle

Punti:

- single-cycle: una istruzione per ciclo, ciclo lungo, controllo semplice;
- multicycle: istruzione in piu' cicli, ciclo piu' corto, risorse riusate;
- multicycle richiede registri intermedi;
- multicycle control come FSM;
- CPI single-cycle = 1, multicycle variabile.

---

## Spiega i registri intermedi nel multicycle datapath

Punti:

- `IR`: conserva istruzione;
- `MDR`: conserva dato letto da memoria;
- `A` e `B`: conservano valori letti dal register file;
- `ALUOut`: conserva risultato ALU;
- servono perche' i dati devono vivere tra cicli diversi.

---

## Spiega come viene scritto il PC nel multicycle

Punti:

- `PCWrite` scrive PC incondizionatamente;
- `PCWriteCond` abilita scrittura condizionata per branch;
- `Zero` indica confronto vero;
- controllo finale: `PCWrite OR (PCWriteCond AND Zero)`.

---

## Come si realizza un datapath?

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

## Spiega fetch, decode, execute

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

## Spiega cosa serve per implementare il fetch

Punti:

- instruction memory;
- PC;
- adder;
- PC contiene indirizzo istruzione;
- instruction memory restituisce istruzione;
- adder calcola `PC+4`.

---

## Spiega execute per R-Type secondo la Lezione 4

Punti:

- usa register file e ALU;
- legge due registri;
- ALU esegue operazione;
- risultato scritto nel register file;
- segnali importanti: `RegWrite`, `ALU operation`.

---

## Spiega execute per load/store secondo la Lezione 4

Punti:

- usa data memory;
- usa sign extend da 16 a 32 bit;
- ALU calcola indirizzo;
- `lw` legge da memoria e scrive nel registro;
- `sw` scrive in memoria;
- segnali importanti: `MemRead`, `MemWrite`.

---

## Spiega execute per beq secondo la Lezione 4

Punti:

- legge due registri;
- ALU valuta condizione;
- segnale `Zero` indica uguaglianza;
- sign extend dell'offset;
- shift left 2;
- adder calcola branch target;
- control logic decide se usare branch target o `PC+4`.

---

## Perche servono i multiplexer nel datapath?

Punti:

- per integrare componenti condivisi;
- la stessa ALU serve per R-Type, load/store e branch;
- mux seleziona input ALU da registro o immediato;
- mux seleziona write-back da ALU o memoria;
- mux seleziona PC successivo tra `PC+4` e branch target.

---

## Confronta single-cycle e multi-cycle secondo la Lezione 4

Punti:

- single-cycle: un ciclo per istruzione, ciclo lungo quanto istruzione piu' lunga, spreco di tempo;
- multi-cycle: ciclo piu' corto, ogni istruzione usa piu' cicli, istruzioni diverse possono avere numero diverso di cicli.

---

## Spiega il datapath multi-ciclo

Punti:

- istruzione divisa in piu' passi;
- ogni passo in un ciclo di clock;
- ciclo piu' corto rispetto al single-cycle;
- istruzioni diverse possono usare numeri diversi di cicli;
- unita funzionali riusate;
- meno replicazione;
- registri intermedi per salvare risultati parziali.

---

## Quali registri aggiuntivi usa il datapath multi-ciclo?

Punti:

- `IR`: Instruction Register, istruzione letta;
- `MDR`: Memory Data Register, dato letto dalla memoria;
- `A` e `B`: valori letti dal register file;
- `ALUOut`: output della ALU;
- servono per conservare valori tra cicli successivi.

---

## Spiega i primi due passi comuni nel multi-ciclo

Punti:

- fetch: `IR <- M[PC]`, `PC <- PC+4`;
- decode/register fetch: `A <- Reg[IR[25:21]]`, `B <- Reg[IR[20:16]]`;
- in decode si calcola anche `ALUOut <- PC + (sign-extend(IR[15:0]) << 2)`;
- il branch target viene precomputato.

---

## Spiega i passi di una R-Type nel multi-ciclo

Punti:

- fetch;
- decode/register fetch;
- execute: `ALUOut <- A op B`;
- completion: `Reg[IR[15:11]] <- ALUOut`;
- totale 4 passi.

---

## Spiega i passi di `lw` nel multi-ciclo

Punti:

- fetch;
- decode/register fetch;
- address computation: `ALUOut <- A + sign-extend(IR[15:0])`;
- memory access: `MDR <- M[ALUOut]`;
- write-back: `Reg[IR[20:16]] <- MDR`;
- totale 5 passi.

---

## Spiega i passi di `sw` nel multi-ciclo

Punti:

- fetch;
- decode/register fetch;
- address computation: `ALUOut <- A + sign-extend(IR[15:0])`;
- memory write: `M[ALUOut] <- B`;
- totale 4 passi.

---

## Spiega i passi di `beq` nel multi-ciclo

Punti:

- fetch;
- decode/register fetch con calcolo anticipato branch target in `ALUOut`;
- branch completion: confronta `A` e `B`;
- se uguali, `PC <- ALUOut`;
- segnali: `ALUOp=01`, `PCWriteCond`, `PCSource=01`;
- totale 3 passi.

---

## Spiega i passi di `j` nel multi-ciclo

Punti:

- fetch;
- decode;
- jump completion: `PC <- {PC[31:28], IR[25:0] << 2}`;
- segnali: `PCWrite`, `PCSource=10`;
- totale 3 passi.

---

## Spiega i segnali di controllo a 1 bit del multi-ciclo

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

## Spiega i segnali di controllo a 2 bit del multi-ciclo

Punti:

- `ALUOp`: `00` add, `01` subtract, `10` funct;
- `ALUSrcB`: `00` B, `01` 4, `10` immediato esteso, `11` immediato esteso shiftato;
- `PCSource`: `00` ALU output, `01` ALUOut branch target, `10` jump target.

---

## Spiega la FSM di controllo multi-ciclo

Punti:

- la control unit e' una FSM;
- state register memorizza stato corrente;
- blocco combinatorio/PLA calcola next-state e output;
- opcode determina il tipo di istruzione;
- per R-Type serve anche funct code;
- ogni stato produce segnali di controllo;
- dopo completamento istruzione si torna a fetch.

---

## Spiega il controllo a due livelli

Punti:

- primo livello: opcode determina classe istruzione;
- secondo livello: per R-Type il funct code determina operazione ALU;
- state register mantiene lo stato corrente;
- PLA/blocco combinatorio calcola next-state e output;
- output controllano datapath.

---

## Distingui eccezione e interruzione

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

## Spiega la gestione generale di una eccezione

Punti:

- interrompere il programma corrente;
- salvare almeno parte dello stato;
- salvare un indirizzo utile per riprendere o diagnosticare;
- saltare a un handler del sistema operativo;
- eseguire l'handler;
- se possibile ripristinare lo stato e continuare;
- se non e' possibile, terminare il programma.

---

## Confronta indirizzo fisso e interruzioni vettorizzate

Punti:

- indirizzo fisso: si salta sempre allo stesso handler;
- la causa viene salvata in un registro dedicato, per esempio `Cause`;
- l'handler legge `Cause` e decide cosa fare;
- interruzioni vettorizzate: cause diverse hanno handler diversi;
- un vettore associa la causa all'indirizzo dell'handler;
- MIPS nella lezione usa indirizzo fisso con `Cause`.

---

## Spiega come MIPS gestisce una eccezione

Punti:

- individua evento e causa;
- scrive la causa in `Cause`;
- salva in `EPC` l'indirizzo dell'istruzione corrente;
- nel multi-ciclo della lezione: `EPC <- PC - 4`;
- carica `PC = 0x80000180`;
- l'handler usa `Cause` ed `EPC`;
- altri registri non vengono salvati automaticamente dal processore nel modello MIPS.

---

## Spiega le modifiche al datapath per gestire eccezioni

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

## Spiega il ruolo dei registri CP0 nelle eccezioni

Punti:

- `BadVAddr` numero 8: indirizzo problematico;
- `Status` numero 12: stato e maschere;
- `Cause` numero 13: causa dell'evento;
- `EPC` numero 14: indirizzo dell'istruzione coinvolta;
- `mfc0` legge da CP0;
- `mtc0` scrive su CP0.

---

## Analizza l'esempio di overflow della lezione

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

## Analizza l'esercizio con accesso memoria non allineato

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
