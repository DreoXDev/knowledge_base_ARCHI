# Mega high frequency solutions

Fonte: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]]. Affidabilita: alta per pattern ricorrenti; verificare sempre contro le slide ufficiali se una domanda include dati numerici specifici.

## Write-through e write-back

Frequenza osservata: 4.

Domanda tipo: descrivere write-through e write-back per la gestione delle scritture in memoria, con vantaggi.

Risposta:

- Write-through: ogni scrittura in cache viene propagata subito anche al livello di memoria inferiore. Vantaggio: memoria sempre coerente e gestione piu' semplice. Svantaggio: piu' traffico verso memoria; spesso richiede write buffer.
- Write-back: la scrittura modifica solo la cache e marca la linea con dirty bit; la memoria viene aggiornata quando la linea viene rimpiazzata. Vantaggio: meno traffico e migliori prestazioni quando ci sono molte scritture sulla stessa linea. Svantaggio: gestione piu' complessa e memoria inferiore temporaneamente non aggiornata.

Riferimenti:

- [[03_notes/memoria/20_accesso_scrittura_cache]]
- [[05_method_cards/memoria/cache_write_policies]]
- [[04_exercises/memoria/cache/17_write_policies]]

## Cache di primo livello molto grande

Frequenza osservata: 3.

Risposta:

Una cache L1 molto grande puo' ridurre capacity miss perche' contiene piu' blocchi, ma puo' peggiorare hit time, consumo, area e complessita' della ricerca. Poiche' L1 sta nel cammino critico della CPU, spesso conviene mantenerla piccola e veloce e usare L2/L3 piu' grandi.

Riferimenti:

- [[03_notes/memoria/12_gerarchie_memoria]]
- [[03_notes/memoria/14_definizioni_cache_teoria]]
- [[05_method_cards/memoria/cache_overview]]

## Replacement random

Frequenza osservata: 3.

Risposta:

La sostituzione random sceglie casualmente il blocco da rimpiazzare. E' meno precisa di LRU, ma e' semplice, veloce, economica in hardware e non richiede contatori/timestamp. In molte cache reali il costo di una politica perfetta non vale il piccolo guadagno medio.

Riferimenti:

- [[03_notes/memoria/18_politiche_sostituzione_cache]]
- [[05_method_cards/memoria/cache_replacement_policies]]

## Pipelining: throughput e latenza

Frequenza osservata: 2-3.

Domanda tipo: il pipelining aumenta il numero di istruzioni completate per unita' di tempo ma non riduce il tempo di completamento di una singola istruzione.

Risposta:

L'affermazione e' corretta. Il pipelining sovrappone fasi di istruzioni diverse, quindi aumenta il throughput quando la pipeline e' piena. La latenza della singola istruzione non diminuisce necessariamente: una istruzione deve comunque attraversare tutte le fasi, e puo' anche subire stall.

Riferimenti:

- [[06_exam_training/open_questions/datapath_open_questions]]

## Data hazards

Frequenza osservata: 3.

Risposta:

Un data hazard avviene quando un'istruzione dipende dal risultato di una precedente non ancora disponibile. Esempio:

```asm
add $t0, $t1, $t2
sub $t3, $t0, $t4
```

La `sub` usa `$t0` prodotto dalla `add`. Possibili soluzioni: forwarding/bypassing, stall inseriti dall'hardware, riordinamento delle istruzioni da compilatore, hazard detection unit.

## DMA rispetto a programmed I/O e interrupt

Frequenza osservata: ricorrente.

Risposta:

Il DMA e' migliorativo per trasferimenti grandi perche' la CPU configura il controller e poi puo' proseguire altro lavoro. Il controller DMA trasferisce direttamente tra periferica e memoria, arbitrando il bus. Rispetto al controllo di programma riduce busy waiting; rispetto all'interrupt per ogni dato riduce overhead quando i dati sono molti. Serve comunque un interrupt finale o un meccanismo equivalente per notificare il completamento.

Riferimenti:

- [[03_notes/io/06_dma]]
- [[05_method_cards/io/dma]]
- [[05_method_cards/io/dma_steps]]
- [[05_method_cards/io/dma_bus_arbitration]]

## Architettura solo DMA senza interrupt

Frequenza osservata: 2.

Risposta:

Non e' una buona architettura generale. Il DMA trasferisce dati, ma serve comunque un modo per notificare eventi asincroni, errori o completamento. Senza interrupt la CPU dovrebbe fare polling sul controller DMA, perdendo parte del vantaggio. Una macchina puo' usare DMA per grandi trasferimenti, ma gli interrupt restano utili per segnalazione e sincronizzazione.

Riferimenti:

- [[03_notes/io/05_interrupt_driven_io]]
- [[03_notes/io/06_dma]]

## Operazioni hardware all'attivazione di un'eccezione

Frequenza osservata: 2.

Risposta:

L'hardware salva in `EPC` l'indirizzo dell'istruzione coinvolta, scrive nel registro `Cause` il codice dell'eccezione, aggiorna il `PC` con l'indirizzo del gestore (`0x80000180` nel modello MIPS visto), e trasferisce il controllo all'exception handler. Il software del gestore salva/ripristina registri e ritorna con `eret`.

Riferimenti:

- [[04_exercises/datapath/18_esercitazione_eccezioni]]
- [[05_method_cards/datapath/mips_exception_handling]]
- [[05_method_cards/datapath/exception_register_values]]

## Formati R e J: registri e finestra di salto

Frequenza osservata: 2.

Risposta:

Il formato R usa campi registro da 5 bit, quindi puo' indirizzare 32 registri general purpose. Il formato J dedica 26 bit al campo address; poiche' le istruzioni sono allineate a word, il target viene shiftato di 2 bit e concatenato con i 4 bit alti del PC, ottenendo una finestra di salto entro la stessa regione da 256 MiB.

Riferimenti:

- [[02_notes/isa/04_formati_istruzioni_mips]]
- [[03_notes/isa/05_j_type_jump]]
- [[05_method_cards/isa/jump_address]]

## Segnali tra datapath e unita' di controllo

Frequenza osservata: 2.

Risposta:

La control unit riceve informazioni dall'istruzione e dallo stato del datapath, per esempio opcode/funct e segnali come Zero/Overflow. In uscita produce segnali di controllo per mux, ALU, registri e memoria: `RegWrite`, `MemRead`, `MemWrite`, `ALUSrc`, `ALUOp`, `PCWrite`, `PCSource`, `IorD`, ecc.

Riferimenti:

- [[03_notes/datapath/12_single_cycle_control_signals]]
- [[05_method_cards/datapath/control_signals_single_cycle]]
- [[05_method_cards/datapath/multicycle_control_signals]]
