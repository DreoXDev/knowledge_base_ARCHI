# Piano studio question-first - esame ARCHI 22 luglio 2026

Fonte: flashcard generate in [[06_exam_training/flashcards/FLASHCARDS_INDEX]], Mega question bank e KB ufficiale. Vincolo: 7 giorni, 3 ore/giorno = 21 ore.

File guida principale: [[00_index/BIBBIA_ESAME_ARCHI]].

## Principio

Parti sempre da domande concrete. La teoria si apre solo per correggere errori o completare una risposta.

Ricorda la struttura reale: le domande chiuse sono filtri di sbarramento. In ogni filtro da 2 domande devi farne almeno 1 giusta. Quindi non basta una media alta: devi evitare buchi totali in ciascuna macroarea.

Priorita':

1. domande reali Mega confermate: [[06_exam_training/flashcards/mega_real_confirmed]];
2. domande ufficiali/KB chiuse: [[06_exam_training/flashcards/official_closed]];
3. domande ufficiali/KB aperte: [[06_exam_training/flashcards/official_open]];
4. copertura buchi: [[06_exam_training/flashcards/codex_gap_coverage]].

## Volumi attuali

- Flashcard totali: 605.
- Reali/KB: 577.
- Generate per copertura buchi: 28.
- Chiuse: 386.
- Aperte: 191.
- Miste/gap: 28.

Peso per macroarea:

| Macroarea | Peso | Perche |
|---|---:|---|
| I/O, interrupt, DMA | molto alto | molte carte e frequenze Mega |
| Datapath, controllo, eccezioni | molto alto | molte carte e domande ricorrenti |
| Assembly, procedure, catena programmativa | alto | ricorrente nelle domande note |
| Cache/memoria/pipelining | alto | frequenze Mega forti |
| Circuiti, ALU, sequenziali | medio-alto | molte chiuse, figure, FSM |
| ISA e codifica istruzioni | medio | meno carte ma esercizi ad alto valore |
| Numeri, reali, testo | medio-basso | fondamentale ma compatto |

## Regola giornaliera delle 3 ore

Ogni giorno:

1. 20 minuti: ripasso errori del giorno prima.
2. 70 minuti: flashcard chiuse, risposta secca e correzione immediata.
3. 55 minuti: flashcard aperte, risposta a voce in 90-120 secondi.
4. 35 minuti: esercizi scritti/codifica/calcoli.
5. 10 minuti: rilettura della sezione corrispondente in [[00_index/BIBBIA_ESAME_ARCHI]].
6. 10 minuti: diario errori e lista carte da rifare.

Segna sempre tre punteggi separati:

- `% reali Mega`;
- `% ufficiali/KB`;
- `% generate Codex`.

## Giorno 1 - 15 luglio: numeri + ISA compatta

Obiettivo: rendere automatici i punti veloci.

Carte:

- 45 carte chiuse da [[06_exam_training/flashcards/official_closed]] su numeri, ISA, ALU base.
- 15 carte aperte da [[06_exam_training/flashcards/official_open]] su overflow, CA2, formati MIPS.
- 8 carte da [[06_exam_training/flashcards/mega_real_confirmed]] su R/J, pseudoistruzioni, overflow.

Esercizi scritti:

- 3 conversioni CA2/overflow.
- 3 codifiche/decodifiche MIPS R/I/J.
- 1 domanda aperta su range CA2 e motivo dell'asimmetria.

Riferimenti solo se sbagli:

- [[10_method_cards/sistemi_numerici/MC_overflow_CA2]]
- [[03_method_cards/isa/encode_r_type_instruction]]
- [[05_method_cards/isa/branch_offset]]
- [[05_method_cards/isa/jump_address]]

## Giorno 2 - 16 luglio: assembly e catena programmativa

Obiettivo: rispondere a codice, stack, procedure e toolchain.

Carte:

- 55 carte chiuse ASM/catena da [[06_exam_training/flashcards/official_closed]].
- 25 carte aperte ASM/catena da [[06_exam_training/flashcards/official_open]].
- Tutte le carte pertinenti di [[06_exam_training/flashcards/mega_real_confirmed]] su assemblatore/linker/pseudoistruzioni.

Esercizi scritti:

- 2 trace di registri.
- 2 esercizi `lw/la` e label.
- 1 stack frame/procedura non foglia.
- 1 esercizio catena programmativa da [[04_exercises/asm/11_catena_programmativa]].

## Giorno 3 - 17 luglio: circuiti, ALU, sequenziali

Obiettivo: coprire domande chiuse con figure e domande aperte definitorie.

Carte:

- 60 carte chiuse circuiti/ALU/sequenziali.
- 20 carte aperte circuiti/ALU/sequenziali.
- 5 carte gap se senti buchi su latch/FSM.

Esercizi scritti:

- full-adder e controllo ALU;
- mux/decoder;
- SR latch;
- una FSM semplice;
- register file read/write.

Nota: per domande con figura ancora non trascritta, apri l'asset in `raw_assets/Mega` e segna la domanda in [[06_exam_training/mega_question_bank/mega_image_transcriptions]].

## Giorno 4 - 18 luglio: datapath single/multicycle

Obiettivo: sapere spiegare flussi e segnali senza guardare schemi.

Carte:

- 65 carte datapath da [[06_exam_training/flashcards/official_closed]].
- 30 carte aperte datapath da [[06_exam_training/flashcards/official_open]].
- Carte Mega su CPU multiciclo e segnali da [[06_exam_training/flashcards/mega_real_confirmed]].

Esercizi scritti:

- tabella segnali R-type, `lw`, `sw`, `beq`;
- fetch/decode multiciclo;
- FSM multiciclo;
- domanda: "quali istruzioni usano una certa risorsa/segnale".

## Giorno 5 - 19 luglio: eccezioni + I/O

Obiettivo: coprire handler, Cause/EPC, interrupt, programmed I/O, DMA.

Carte:

- 70 carte I/O/eccezioni chiuse.
- 25 carte aperte I/O/eccezioni.
- Tutte le carte Mega su DMA, Memory Mapped I/O, interrupt ed eccezioni.

Esercizi scritti:

- decodifica Cause;
- descrizione hardware exception;
- SPIM receiver/transmitter;
- calcolo uso CPU programmed/interruzione/DMA;
- confronto DMA vs interrupt.

## Giorno 6 - 20 luglio: cache, memoria, pipelining

Obiettivo: dominare le ricorrenze Mega.

Carte:

- 50 carte cache/memoria.
- 20 carte aperte cache/pipelining.
- Tutte le carte Mega frequenti su write-through/write-back, cache L1 grande, random replacement, pipeline.

Esercizi scritti:

- tag/index/offset;
- simulazione hit/miss;
- LRU;
- AMAT/CPI;
- write policies.

## Giorno 7 - 21 luglio: simulazione totale

Obiettivo: prestazione d'esame, non studio nuovo.

Sessione:

1. 45 minuti: 60 domande chiuse random da deck reali.
2. 45 minuti: 12 domande aperte random, risposta a voce.
3. 45 minuti: 6 esercizi scritti misti: numeri, ISA, ASM, datapath, I/O, cache.
4. 30 minuti: solo carte sbagliate nei giorni 1-6.
5. 15 minuti: leggere [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

## Soglia di sicurezza

Prima dell'esame devi arrivare almeno a:

- 85% sulle chiuse reali/KB;
- 75% sulle aperte reali/KB;
- 90% sulle carte Mega ad alta frequenza;
- zero errori ripetuti su CA2, codifica MIPS, segnali datapath, DMA e cache tag/index/offset.

## Se hai meno di 3 ore un giorno

Fai solo:

1. 30 carte chiuse reali;
2. 8 carte aperte reali;
3. 2 esercizi scritti;
4. carte Mega frequenti sbagliate.
