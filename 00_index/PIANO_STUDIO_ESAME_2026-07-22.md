# Piano studio esame ARCHI - 22 luglio 2026

Fonte: pianificazione operativa basata sulla KB locale. Vincolo: 7 giorni, 3 ore al giorno, dal 15 luglio 2026 al 21 luglio 2026. Esame: 22 luglio 2026.

## Regola delle 3 ore

Ogni sessione:

1. 45 minuti teoria attiva: leggere note e riscrivere a voce definizioni/formule.
2. 90 minuti esercizi: svolgere senza guardare, poi correggere con method card.
3. 30 minuti domande chiuse/aperte: allenamento esame.
4. 15 minuti diario errori: segnare cosa ripassare il giorno dopo.

Aggiornamento Mega: ogni giorno dedica almeno 45-60 minuti alle domande note in [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]] e [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]]. Se il tempo e' stretto, riduci la lettura teorica, non gli esercizi.

## Giorno 1 - 15 luglio: numeri, reali, testo

Obiettivo: non perdere punti sui fondamentali veloci.

Teoria:

- [[02_notes/sistemi_numerici/00_sistemi_numerici_index]]
- [[03_notes/02_numeri_con_segno/complemento_a_2]]
- [[03_notes/02_numeri_con_segno/overflow]]
- [[03_notes/03_numeri_reali/ieee754_singola_precisione]]
- [[03_notes/04_codifica_testo/ascii]]

Esercizi:

- [[04_exercises/01_codifica_numeri_testo/esercitazione_01_svolta]]
- [[05_exercises/sistemi_numerici/esercizi_numeri_con_segno]]

Method card:

- [[05_method_cards/conversione_base_r_a_decimale]]
- [[05_method_cards/conversione_decimale_a_base_r]]
- [[10_method_cards/sistemi_numerici/MC_rappresentare_numero_in_CA2]]
- [[10_method_cards/sistemi_numerici/MC_overflow_CA2]]
- [[03_method_cards/MC_ieee754_encode_base]]
- [[03_method_cards/MC_virgola_mobile_ieee754_decode]]

Mega:

- Cerca nel question bank domande su overflow, CA2, ASCII e IEEE 754.
- Risolvi almeno 10 domande chiuse o esercizi numerici da [[06_exam_training/mega_question_bank/mega_questions_pdf_extracted]].

## Giorno 2 - 16 luglio: ISA e codifica istruzioni

Obiettivo: codificare e decodificare R/I/J, branch e jump.

Teoria:

- [[02_notes/isa/04_formati_istruzioni_mips]]
- [[02_notes/isa/05_r_type_encoding]]
- [[03_notes/isa/02_istruzioni_i_type]]
- [[03_notes/isa/04_load_store]]
- [[03_notes/isa/05_j_type_jump]]
- [[03_notes/isa/06_branch_pc_relative]]
- [[03_notes/isa/07_addressing_modes]]

Esercizi:

- [[04_exercises/isa/lezione1_isa1_esercizi_guidati]]
- [[04_exercises/isa/02_i_type_load_store]]
- [[04_exercises/isa/03_jump_branch_if_else]]
- [[04_exercises/isa/04_codifica_decodifica_istruzioni]]
- [[04_exercises/isa/05_jump_branch_esercizi]]
- [[04_exercises/isa/06_load_store_native_loop]]

Method card:

- [[03_method_cards/isa/encode_r_type_instruction]]
- [[03_method_cards/isa/decode_r_type_instruction]]
- [[05_method_cards/isa/encode_decode_i_type]]
- [[05_method_cards/isa/branch_offset]]
- [[05_method_cards/isa/jump_address]]
- [[05_method_cards/isa/native_vs_pseudo]]

Mega:

- Ripeti le domande frequenti su formati R/J, `jr`, `j`, branch offset e pseudoistruzioni.
- Usa [[06_exam_training/mega_question_bank/mega_image_transcriptions]] per le foto gia' trascritte.

## Giorno 3 - 17 luglio: Assembly e catena programmativa

Obiettivo: leggere codice MIPS, gestire stack/procedure e rispondere su toolchain.

Teoria:

- [[03_notes/asm/01_registri_mips_simbolici]]
- [[03_notes/asm/02_data_text_labels]]
- [[03_notes/asm/03_cicli_array_mips]]
- [[03_notes/asm/05_procedure_stack_jal_jr]]
- [[03_notes/asm/08_toolchain_compiler_assembler_linker_loader]]
- [[03_notes/asm/09_assembler_due_passi_tabella_simboli]]
- [[03_notes/asm/17_stack_frame_sp_fp]]
- [[03_notes/asm/18_prologo_epilogo_procedura]]

Esercizi:

- [[04_exercises/asm/01_registri_operazioni_r_type]]
- [[04_exercises/asm/02_labels_lw_la]]
- [[04_exercises/asm/03_cicli_array]]
- [[04_exercises/asm/05_procedure]]
- [[04_exercises/asm/10_min_array_procedure_stack]]
- [[04_exercises/asm/11_catena_programmativa]]

Method card:

- [[05_method_cards/asm/lw_la_labels]]
- [[05_method_cards/asm/array_loop]]
- [[05_method_cards/asm/procedure_stack]]
- [[05_method_cards/asm/stack_frame]]
- [[05_method_cards/asm/toolchain]]
- [[05_method_cards/asm/symbol_table_two_pass]]

Mega:

- Studia le domande ricorrenti su compilatore, assemblatore, linker, loader e debugger.
- Rifai [[04_exercises/asm/11_catena_programmativa]] senza guardare.

## Giorno 4 - 18 luglio: circuiti digitali, ALU, sequenziali

Obiettivo: coprire porte, mux/decoder, ALU, latch, flip-flop, FSM.

Teoria:

- [[03_notes/circuiti/03_porte_logiche]]
- [[03_notes/circuiti/05_decoder]]
- [[03_notes/circuiti/06_multiplexer]]
- [[03_notes/circuiti/09_alu_intro]]
- [[03_notes/circuiti/16_alu_32bit_ripple_carry]]
- [[03_notes/circuiti/20_controllo_alu]]
- [[03_notes/circuiti/23_sr_latch]]
- [[03_notes/circuiti/26_d_flip_flop]]
- [[03_notes/circuiti/28_register_file]]
- [[03_notes/circuiti/31_fsm_intro_operativa]]

Esercizi:

- [[04_exercises/circuiti/01_tabelle_porte_logiche]]
- [[04_exercises/circuiti/03_multiplexer_funzioni]]
- [[04_exercises/circuiti/05_full_adder]]
- [[04_exercises/circuiti/08_alu_control_table]]
- [[04_exercises/circuiti/09_sr_latch_table]]
- [[04_exercises/circuiti/12_register_file]]
- [[04_exercises/circuiti/20_fsm_coin_locker]]
- [[04_exercises/circuiti/25_fsm_lampadine_sequenza]]

Method card:

- [[05_method_cards/circuiti/porte_logiche]]
- [[05_method_cards/circuiti/multiplexer]]
- [[05_method_cards/circuiti/full_adder]]
- [[05_method_cards/circuiti/alu_control]]
- [[05_method_cards/circuiti/sr_latch]]
- [[05_method_cards/circuiti/fsm_from_description]]

Mega:

- Cerca domande su full-adder, mux, decoder, latch, register file e FSM.
- Per le domande con figure, apri l'asset originale se la trascrizione non e' ancora completa.

## Giorno 5 - 19 luglio: datapath ed eccezioni

Obiettivo: saper descrivere flussi, segnali e gestione eccezioni.

Teoria:

- [[03_notes/datapath/01_intro_datapath_control]]
- [[03_notes/datapath/07_r_type_datapath]]
- [[03_notes/datapath/08_lw_sw_datapath]]
- [[03_notes/datapath/09_branch_beq_datapath]]
- [[03_notes/datapath/15_multicycle_datapath]]
- [[03_notes/datapath/16_multicycle_control_fsm]]
- [[03_notes/datapath/26_eccezioni_interruzioni_intro]]
- [[03_notes/datapath/29_eccezioni_mips]]
- [[03_notes/datapath/30_coprocessore0_registri]]

Esercizi:

- [[04_exercises/datapath/01_instruction_fetch]]
- [[04_exercises/datapath/05_control_signals_table]]
- [[04_exercises/datapath/10_multicycle_control_signals]]
- [[04_exercises/datapath/11_multicycle_fsm_control]]
- [[04_exercises/datapath/17_esercitazione7_datapath]]
- [[04_exercises/datapath/18_esercitazione_eccezioni]]

Method card:

- [[05_method_cards/datapath/instruction_flow]]
- [[05_method_cards/datapath/control_signals_single_cycle]]
- [[05_method_cards/datapath/multicycle_steps]]
- [[05_method_cards/datapath/multicycle_control_signals]]
- [[05_method_cards/datapath/mips_exception_handling]]
- [[05_method_cards/datapath/exception_register_values]]

Mega:

- Priorita' a segnali datapath, CPU multiciclo, operazioni hardware in caso di eccezione, `EPC`, `Cause`, handler.
- Ripassa [[06_exam_training/mega_question_bank/mega_high_frequency_solutions#Operazioni hardware all'attivazione di un'eccezione]].

## Giorno 6 - 20 luglio: I/O, interrupt, DMA, memoria/cache

Obiettivo: chiudere le tecniche I/O e le cache, spesso ricche di esercizi.

Teoria:

- [[03_notes/io/01_intro_input_output]]
- [[03_notes/io/03_memory_mapped_io]]
- [[03_notes/io/04_programmed_io_polling]]
- [[03_notes/io/05_interrupt_driven_io]]
- [[03_notes/io/06_dma]]
- [[03_notes/io/07_prestazioni_io]]
- [[03_notes/memoria/05_cache_intro]]
- [[03_notes/memoria/07_cache_tag_index_offset]]
- [[03_notes/memoria/08_cache_hit_miss_simulation]]
- [[03_notes/memoria/18_politiche_sostituzione_cache]]
- [[03_notes/memoria/20_accesso_scrittura_cache]]

Esercizi:

- [[04_exercises/io/07_spim_busy_wait_keyboard]]
- [[04_exercises/io/09_spim_interrupt_handler_receiver]]
- [[04_exercises/io/10_cpu_usage_programmed_io]]
- [[04_exercises/io/12_cpu_usage_dma]]
- [[04_exercises/io/31_performance_comparison_2025]]
- [[04_exercises/memoria/cache/03_simulazione_cache_8_blocchi]]
- [[04_exercises/memoria/cache/05_bit_tag_index_word]]
- [[04_exercises/memoria/cache/10_miss_penalty_average_cycles]]
- [[04_exercises/memoria/cache/16_lru_trace]]
- [[04_exercises/memoria/cache/17_write_policies]]

Method card:

- [[05_method_cards/io/spim_terminal_registers]]
- [[05_method_cards/io/io_cpu_usage_calculations]]
- [[05_method_cards/io/dma_steps]]
- [[05_method_cards/memoria/cache_tag_index_offset]]
- [[05_method_cards/memoria/cache_hit_miss_simulation]]
- [[05_method_cards/memoria/cache_performance]]
- [[05_method_cards/memoria/cache_lru]]

Mega:

- Priorita' massima alle ricorrenze: write-through/write-back, cache L1 grande, random replacement, DMA, interrupt, I/O memory mapped.
- Ripassa [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

## Giorno 7 - 21 luglio: simulazione e ripasso errori

Obiettivo: trasformare la KB in performance d'esame.

Sessione:

1. 60 minuti: simulazione mista senza appunti, scegliendo 2 esercizi numerici, 2 ISA/ASM, 2 circuiti/datapath, 2 I/O/cache.
2. 45 minuti: correggere solo con method card.
3. 45 minuti: domande chiuse da [[06_exam_training/closed_questions/isa_filtri]], [[06_exam_training/closed_questions/datapath_filtri]], [[06_exam_training/closed_questions/io_filtri]], [[06_exam_training/closed_questions/cache_filtri]].
4. 30 minuti: domande aperte da [[06_exam_training/open_questions/asm_open_questions]], [[06_exam_training/open_questions/circuiti_open_questions]], [[06_exam_training/open_questions/datapath_open_questions]].
5. 45 minuti extra se disponibili: solo Mega ad alta frequenza, partendo da [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

## Priorita' se salta tempo

1. CA2/overflow, IEEE 754, codifica istruzioni MIPS.
2. Procedure/stack e catena programmativa.
3. ALU, segnali datapath, FSM multiciclo.
4. Eccezioni MIPS, Cause/EPC/handler.
5. I/O SPIM, interrupt/DMA, calcoli uso CPU.
6. Cache tag/index/offset, hit/miss, LRU, AMAT.

## Metodo di autovalutazione

Alla fine di ogni giorno segnare:

- 3 cose che sai spiegare senza guardare;
- 3 esercizi sbagliati o lenti;
- 1 method card da rifare il giorno dopo;
- 1 domanda aperta da provare a voce in 2 minuti.
