# Cheatsheet - Datapath, eccezioni, I/O e cache

Fonte: lezioni ufficiali, esercitazioni ufficiali, Mega frequency map. Affidabilita: alta per risposte d'esame.

## Datapath single-cycle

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
ALUSrc=1 RegWrite=0 MemRead=0 MemWrite=1 Branch=0 ALUOp=00
```

`beq`:

```text
ALUSrc=0 RegWrite=0 MemRead=0 MemWrite=0 Branch=1 ALUOp=01
PCSrc = Branch AND Zero
```

## Datapath multiciclo

Perche e' utile:

- ciclo di clock piu corto;
- ogni istruzione usa solo i cicli necessari;
- riusa memoria, ALU e register file in fasi diverse;
- richiede registri intermedi e FSM di controllo.

Registri intermedi:

- `IR`: istruzione letta;
- `MDR`: dato letto da memoria;
- `A`, `B`: registri letti dal register file;
- `ALUOut`: risultato temporaneo ALU;
- `PC`: indirizzo istruzione corrente/prossima.

Fetch:

```text
MemRead=1 IorD=0 IRWrite=1 ALUSrcA=0 ALUSrcB=01 ALUOp=00 PCWrite=1 PCSource=00
```

Decode:

```text
ALUSrcA=0 ALUSrcB=11 ALUOp=00
```

Tip Mega: se una domanda chiede "quali istruzioni usano una certa risorsa", pensa ai passi:

- `lw/sw`: ALU per indirizzo;
- R-type: ALU per operazione;
- branch: ALU per confronto e target;
- jump: PCSource dedicato;
- tutte: fetch e PC+4.

## Eccezioni

Hardware fa:

1. salva indirizzo in `EPC`;
2. scrive codice in `Cause[6:2]`;
3. mette `PC = 0x80000180`;
4. passa al gestore.

Cause ricorrente:

```text
Cause = 0x0030
bit[6:2] = 01100 = 12 -> Arithmetic Overflow
```

Handler:

- sta in kernel text;
- salva registri usati;
- puo usare `$k0`, `$k1`;
- legge Cause con `mfc0`;
- ritorna con `eret`;
- per eccezione sincrona spesso riprende da `EPC+4`, se l'istruzione va saltata.

## I/O

Programmed I/O:

- CPU fa polling;
- latenza minima;
- spreca CPU con busy waiting;
- buono per periferiche semplici/veloci se CPU dedicata.

Interrupt I/O:

- periferica segnala evento;
- CPU esegue handler;
- meno busy waiting;
- overhead di salvataggio/ripristino.

DMA:

- CPU configura controller;
- controller trasferisce tra periferica e memoria;
- usa bus/arbitraggio;
- interrupt finale utile per completamento;
- migliore per grandi trasferimenti.

Memory Mapped I/O:

- registri periferica nello spazio indirizzi;
- CPU usa normali `lw/sw`;
- non servono istruzioni I/O dedicate.

SPIM terminal:

| Registro | Indirizzo |
|---|---|
| Receiver Control | `0xffff0000` |
| Receiver Data | `0xffff0004` |
| Transmitter Control | `0xffff0008` |
| Transmitter Data | `0xffff000c` |

## Cache

Tag/index/offset:

```text
offset = bit per selezionare byte/word nel blocco
index = bit per selezionare linea/set
tag = bit per verificare quale blocco e' presente
```

Direct mapped:

```text
linea = numero_blocco mod numero_linee
```

Hit/miss:

- hit: dato presente;
- miss: carica dal livello inferiore;
- compulsory miss: primo accesso;
- conflict miss: collisione mapping;
- capacity miss: cache troppo piccola.

Politiche scrittura:

- write-through: scrive subito anche in memoria; semplice, piu traffico;
- write-back: scrive in memoria al rimpiazzo se dirty; meno traffico, piu complesso;
- write allocate: su write miss carica blocco;
- no-write allocate: su write miss scrive sotto senza caricare.

Replacement:

- LRU: rimpiazza meno recentemente usato, piu costoso;
- Random: semplice, economico, spesso sufficiente;
- FIFO/LFU/MRU: sapere definizione.

Mega ricorrente: "perche random?"

Risposta: costa poco in hardware, non richiede timestamp/contatori, evita aumento hit time; il vantaggio di politiche piu precise spesso non ripaga il costo.

## Pipelining

Throughput vs latenza:

- aumenta istruzioni completate per unita' di tempo;
- non riduce necessariamente tempo della singola istruzione;
- una singola istruzione attraversa comunque tutte le fasi.

Hazard:

- data hazard: dipendenza da risultato non ancora pronto;
- control hazard: branch/salto;
- structural hazard: risorsa contesa.

Soluzioni:

- forwarding;
- stall;
- hazard detection;
- riordinamento compilatore;
- cache separate istruzioni/dati per ridurre conflitti strutturali.

## Collegamenti

- [[05_method_cards/datapath/multicycle_control_signals]]
- [[05_method_cards/datapath/mips_exception_handling]]
- [[05_method_cards/io/dma]]
- [[05_method_cards/io/io_cpu_usage_calculations]]
- [[05_method_cards/memoria/cache_tag_index_offset]]
- [[05_method_cards/memoria/cache_write_policies]]
- [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]]
