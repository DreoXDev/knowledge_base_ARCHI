# Bibbia esame ARCHI

Fonte: KB ufficiale, domande note Mega, flashcard e ingestion report. Scopo: avere un unico file operativo per passare l'esame, con struttura coerente con i filtri reali.

## Struttura reale dell'esame

Schema da tenere in testa:

1. Primo parziale: 4 filtri di domande chiuse, 2 domande per filtro. Se in un filtro non fai almeno 1 corretta, sei bocciato.
2. Primo parziale: 1 filtro di domande aperte, serve sufficienza.
3. Secondo parziale: 4 filtri di domande chiuse.
4. Secondo parziale: 1 filtro di domande aperte, serve sufficienza.

Assunzione operativa sui parziali:

- primo parziale = prime 4 aree di `raw_assets/Lezioni Corso/`: rappresentazione informazione, ISA, assembly/catena, circuiti digitali;
- secondo parziale = ultime 4 aree: datapath, eccezioni, I/O/interruzioni, gerarchia memoria/cache.

Strategia:

- Le chiuse sono gate: prima memorizza pattern e risposte secche.
- Le aperte richiedono forma: definizione, meccanismo, vantaggi/svantaggi, esempio.
- Le domande Mega ricorrenti valgono oro: spesso bastano per sopravvivere ai filtri.

## Come usare questa Bibbia

1. Leggi il filtro.
2. Identifica macroarea.
3. Rispondi con la formula/pattern qui sotto.
4. Se sbagli, apri la method card collegata.
5. Ripeti con [[06_exam_training/flashcards/FLASHCARDS_INDEX]].

## Primo parziale - filtro chiuso 1: rappresentazione informazione

### Range da sapere

| Rappresentazione | Range su n bit |
|---|---|
| unsigned | `0 ... 2^n - 1` |
| modulo e segno | `-(2^(n-1)-1) ... +(2^(n-1)-1)` |
| CA1 | `-(2^(n-1)-1) ... +(2^(n-1)-1)` |
| CA2 | `-2^(n-1) ... 2^(n-1)-1` |

Domanda tipica: intervallo CA2 su 5 bit.

Risposta: `-16 ... +15`.

### Overflow CA2

Regola:

- positivo + positivo = negativo -> overflow;
- negativo + negativo = positivo -> overflow;
- segni diversi -> niente overflow.

Risposta aperta breve:

> L'overflow avviene quando il risultato matematico non e' rappresentabile con il numero di bit disponibili. In CA2 si riconosce quando sommando due operandi dello stesso segno si ottiene un risultato di segno opposto.

### Ottenere `-x` in CA2

Procedura:

1. Scrivi `x` su n bit.
2. Inverti tutti i bit.
3. Aggiungi 1.

### IEEE 754 single precision

Formato:

```text
S EEEEEEEE MMMMMMMMMMMMMMMMMMMMMMM
1 8        23
```

Formula:

```text
(-1)^S * (1.M) * 2^(E-127)
```

Tips:

- esponente reale = `E - 127`;
- bit nascosto = `1` implicito nei normalizzati;
- maggiore range rispetto alla virgola fissa, ma possibile perdita di precisione.

## Primo parziale - filtro chiuso 2: ISA MIPS

### Formati

R-type:

```text
op rs rt rd shamt funct
6  5  5  5  5     6
```

I-type:

```text
op rs rt immediate
6  5  5  16
```

J-type:

```text
op address
6  26
```

### Codifica R-type

Ricorda: assembly `rd, rs, rt`, binario `rs rt rd`.

Esempio reale:

```asm
sub $s0, $s4, $s1
```

Risposta:

```text
0000 0010 1001 0001 1000 0000 0010 0010
```

### Branch

Formula:

```text
target = PC + 4 + offset * 4
offset = (target - (PC + 4)) / 4
```

### Jump

Formula:

```text
target = {PC+4[31:28], address, 00}
```

Risposta aperta sui 26 bit:

> Il campo address ha 26 bit, ma le istruzioni sono allineate a word, quindi gli ultimi due bit del target sono sempre `00`. Dopo lo shift left 2 si ottengono 28 bit; i 4 bit piu significativi arrivano dal PC, quindi il salto resta nella stessa regione da 256 MiB.

## Primo parziale - filtro chiuso 3: assembly e catena programmativa

### Pseudoistruzioni

Risposta secca:

> Una pseudoistruzione non e' nativa dell'ISA; l'assemblatore la traduce in una o piu istruzioni macchina native, eventualmente usando `$at`.

Scelta corretta tipica:

- una o piu istruzioni macchina.

### Label

Risposta secca:

> Una label identifica una locazione di memoria ed e' gestita dall'assemblatore tramite symbol table.

### `.ascii` vs `.asciiz`

- `.ascii`: non aggiunge terminatore;
- `.asciiz`: aggiunge `\0`.

### Catena programmativa

Ordine:

```text
compilatore -> assemblatore -> linker -> loader
```

Object file contiene:

- header;
- text;
- data;
- relocation information;
- symbol table;
- debugging information.

Linker:

> Risolve riferimenti esterni tra object file/librerie, riloca indirizzi e produce eseguibile senza unresolved references.

## Primo parziale - filtro chiuso 4: circuiti digitali

### Combinatoria vs sequenziale

Risposta:

> Una rete combinatoria dipende solo dagli ingressi correnti; una rete sequenziale dipende dagli ingressi e dallo stato precedente, quindi contiene memoria.

### Full-adder

Ingressi:

- `A`;
- `B`;
- `CarryIn`.

Uscite:

- `Sum`;
- `CarryOut`.

### Mux/decoder

Mux:

> seleziona uno tra piu ingressi dati tramite linee di selezione.

Decoder:

> attiva una uscita tra `2^n` in base agli n bit di ingresso.

### SR latch

Con NOR:

- `S=1`: set;
- `R=1`: reset;
- `S=R=0`: mantiene stato;
- `S=R=1`: proibito/instabile.

### FSM

Negli archi del grafo si rappresentano transizioni tra stati, spesso etichettate con input e output/condizioni.

## Primo parziale - aperte

### Risposta modello: catena programmativa

Una catena programmativa trasforma un programma sorgente in un programma eseguibile in memoria. Il compilatore traduce il linguaggio ad alto livello in assembly. L'assemblatore traduce assembly in object file, costruendo symbol table, codice macchina, dati e relocation information. Il linker combina object file e librerie, risolve riferimenti esterni e produce un eseguibile. Il loader carica l'eseguibile in memoria e prepara l'esecuzione.

### Risposta modello: pseudoistruzioni

Le pseudoistruzioni sono istruzioni simboliche non implementate direttamente dall'hardware MIPS. Servono a rendere il codice piu leggibile. L'assemblatore le espande in una o piu istruzioni native, usando se necessario il registro `$at`, riservato proprio all'assemblatore.

### Risposta modello: j vs jr

`j` e' un salto incondizionato con formato J-type: il target e' codificato nel campo address da 26 bit, shiftato di 2 e concatenato ai bit alti del PC. `jr` e' un salto incondizionato a indirizzo contenuto in un registro, tipicamente `$ra`, ed e' R-type con `funct=001000`.

### Risposta modello: combinatoria vs sequenziale

Una rete combinatoria produce uscite determinate solo dagli ingressi presenti in quell'istante. Una rete sequenziale contiene elementi di memoria, quindi l'uscita e lo stato futuro dipendono dagli ingressi e dallo stato corrente. Esempi sequenziali sono latch, flip-flop e FSM.

## Secondo parziale - filtro chiuso 1: datapath

### Segnali single-cycle

R-type:

```text
RegDst=1 ALUSrc=0 MemtoReg=0 RegWrite=1 MemRead=0 MemWrite=0 Branch=0 ALUOp=10
```

`lw`:

```text
RegDst=0 ALUSrc=1 MemtoReg=1 RegWrite=1 MemRead=1 MemWrite=0 Branch=0 ALUOp=00
```

`sw`:

```text
ALUSrc=1 RegWrite=0 MemWrite=1 ALUOp=00
```

`beq`:

```text
ALUSrc=0 RegWrite=0 Branch=1 ALUOp=01 PCSrc=Branch AND Zero
```

### Multiciclo

Fetch:

```text
MemRead IorD=0 IRWrite ALUSrcA=0 ALUSrcB=01 ALUOp=00 PCWrite PCSource=00
```

Decode:

```text
ALUSrcA=0 ALUSrcB=11 ALUOp=00
```

Perche multiciclo:

- ciclo piu corto;
- riuso unita;
- registri intermedi;
- FSM controllo.

## Secondo parziale - filtro chiuso 2: eccezioni

Hardware:

1. salva in `EPC`;
2. scrive codice in `Cause`;
3. aggiorna `PC = 0x80000180`;
4. salta all'handler.

Cause:

```text
Cause[6:2] = codice eccezione
0x0030 -> 01100 -> 12 -> Arithmetic Overflow
```

Handler:

- salva registri;
- puo usare `$k0/$k1`;
- legge Cause con `mfc0`;
- ritorna con `eret`.

## Secondo parziale - filtro chiuso 3: I/O, interrupt, DMA

Programmed I/O:

- polling;
- busy waiting;
- bassa latenza;
- spreco CPU.

Interrupt:

- periferica avvisa CPU;
- handler;
- meno busy waiting;
- overhead salvataggio/ripristino.

DMA:

- CPU configura controller;
- trasferimento periferica-memoria;
- CPU libera durante trasferimento;
- serve interrupt finale o notifica.

Memory Mapped:

> la CPU accede ai registri periferica con normali load/store, perche sono mappati nello spazio indirizzi.

## Secondo parziale - filtro chiuso 4: memoria/cache/pipelining

### Cache

Hit/miss:

- hit = dato presente;
- miss = dato assente, serve livello inferiore.

Tag/index/offset:

- offset = posizione dentro blocco;
- index = linea/set;
- tag = identifica blocco.

Write policies:

- write-through: aggiorna subito memoria, semplice ma traffico alto;
- write-back: aggiorna memoria al rimpiazzo se dirty, meno traffico ma piu complesso.

Replacement random:

> scelto per semplicita' hardware e basso costo; evita contatori/timestamp e non aumenta troppo hit time.

### Pipelining

Risposta ricorrente:

> Il pipelining aumenta il throughput, cioe' il numero di istruzioni completate per unita' di tempo, ma non riduce necessariamente la latenza della singola istruzione, che deve attraversare tutte le fasi.

Hazard:

- data hazard;
- control hazard;
- structural hazard.

## Secondo parziale - aperte

### Risposta modello: DMA

Il DMA e' una tecnica di I/O in cui un controller dedicato trasferisce dati direttamente tra periferica e memoria. La CPU configura i registri del controller, indicando indirizzo, quantita' di dati e direzione. Poi puo' proseguire l'esecuzione. Il DMA riduce busy waiting e overhead rispetto a programmed I/O e interrupt per ogni dato. Serve comunque una notifica finale, tipicamente interrupt.

### Risposta modello: hardware eccezione

Quando avviene un'eccezione, l'hardware MIPS salva in `EPC` l'indirizzo dell'istruzione coinvolta, scrive il codice nel registro `Cause`, imposta il PC all'indirizzo del gestore `0x80000180` e trasferisce il controllo all'exception handler. Il software del gestore preserva i registri, tratta la causa e ritorna con `eret`.

### Risposta modello: write-through/write-back

Write-through aggiorna cache e memoria a ogni scrittura: e' semplice e mantiene il livello inferiore coerente, ma aumenta traffico e puo' richiedere write buffer. Write-back aggiorna solo la cache e marca la linea dirty, scrivendo in memoria al rimpiazzo: riduce traffico, ma richiede dirty bit e gestione piu complessa.

### Risposta modello: cache L1 grande

Una cache L1 molto grande riduce capacity miss, ma puo' peggiorare hit time, area e consumo. Poiche L1 e' nel cammino critico del processore, spesso conviene mantenerla piccola e veloce, spostando la capacita' su L2/L3.

### Risposta modello: data hazards

Un data hazard avviene quando un'istruzione usa un valore prodotto da una precedente non ancora disponibile. Esempio: `add $t0,$t1,$t2` seguita da `sub $t3,$t0,$t4`. Si puo' gestire con forwarding, stall, hazard detection o riordinamento delle istruzioni.

## Domande Mega ad alta priorita'

Da sapere prima dell'esame:

- write-through vs write-back;
- cache L1 molto grande;
- replacement random;
- pipelining throughput vs latenza;
- data hazards;
- DMA vs programmed/interrupt;
- architettura DMA senza interrupt;
- operazioni hardware eccezione;
- formati R/J e numero registri/finestra jump;
- segnali datapath e CPU multiciclo;
- pseudoistruzioni;
- linker/assembler/loader;
- full-adder e combinatoria vs sequenziale.

## Routine di emergenza

Se hai poco tempo:

1. fai [[06_exam_training/flashcards/mega_real_confirmed]];
2. fai 60 carte da [[06_exam_training/flashcards/official_closed]];
3. ripeti questa Bibbia ad alta voce;
4. scrivi a mano: CA2, R/I/J, branch/jump, stack frame, segnali datapath, DMA, cache.

## Collegamenti principali

- [[04_cheatsheets/assembly_catena_cheatsheet]]
- [[04_cheatsheets/datapath_io_cache_cheatsheet]]
- [[04_cheatsheets/sistemi_numerici_cheatsheet]]
- [[06_exam_training/flashcards/FLASHCARDS_INDEX]]
- [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]]
- [[00_index/PIANO_STUDIO_DOMANDE_FIRST_2026-07-22]]
