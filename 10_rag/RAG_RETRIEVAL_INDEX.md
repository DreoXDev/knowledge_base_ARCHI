# RAG retrieval index

## Sistemi numerici

Fonte primaria: `2 - SistemiNumerici.pdf`, slide 1-38. Affidabilita: alta.

| Query possibile | File principali |
|---|---|
| conversione base 10 a base 2 | [[02_notes/sistemi_numerici/04_conversioni_tra_basi]], [[05_method_cards/conversione_decimale_a_base_r]] |
| conversione binario esadecimale | [[02_notes/sistemi_numerici/04_conversioni_tra_basi]], [[05_method_cards/conversione_bin_hex_oct]] |
| conversione ottale binario | [[02_notes/sistemi_numerici/04_conversioni_tra_basi]], [[05_method_cards/conversione_bin_hex_oct]] |
| numero configurazioni k bit | [[02_notes/sistemi_numerici/01_bit_configurazioni]], [[05_method_cards/rappresentabilita_overflow]] |
| overflow rappresentabilita | [[02_notes/sistemi_numerici/05_overflow_rappresentabilita]], [[05_method_cards/rappresentabilita_overflow]] |
| MSB LSB | [[02_notes/sistemi_numerici/03_basi_dec_bin_oct_hex]] |
| word halfword doubleword | [[02_notes/sistemi_numerici/01_bit_configurazioni]] |
| kilo mega giga binario | [[02_notes/sistemi_numerici/06_prefissi_binari_kilo_mega_giga]] |
| sistema numerico posizionale | [[02_notes/sistemi_numerici/02_sistemi_posizionali]] |
| domande chiuse sistemi numerici | [[03_closed_questions/filters/filtro_sistemi_numerici]] |
| domande aperte sistemi numerici | [[04_open_questions/sistemi_numerici_open_questions]] |

## Numeri con segno

Fonte primaria: `3 - NumeriConSegno.pdf`, slide 1-52. Affidabilita: alta.

| Query studente | File da consultare |
|---|---|
| rappresentare numero negativo | [[02_notes/02_sistemi_numerici/03_numeri_con_segno]] |
| modulo e segno | [[02_notes/02_sistemi_numerici/04_modulo_e_segno]], [[10_method_cards/sistemi_numerici/MC_rappresentare_numero_in_MS]] |
| complemento a 1 | [[02_notes/02_sistemi_numerici/05_complemento_a_1]], [[10_method_cards/sistemi_numerici/MC_rappresentare_numero_in_CA1]] |
| complemento a 2 | [[02_notes/02_sistemi_numerici/06_complemento_a_2]], [[10_method_cards/sistemi_numerici/MC_rappresentare_numero_in_CA2]] |
| CA2 a decimale | [[10_method_cards/sistemi_numerici/MC_convertire_CA2_a_decimale]] |
| overflow CA2 | [[02_notes/02_sistemi_numerici/07_overflow_e_rappresentabilita]], [[10_method_cards/sistemi_numerici/MC_overflow_CA2]] |
| estensione del segno | [[10_method_cards/sistemi_numerici/MC_estensione_del_segno]], [[02_notes/02_sistemi_numerici/07_overflow_e_rappresentabilita]] |
| eccesso 128 | [[02_notes/02_sistemi_numerici/09_eccesso_128]], [[10_method_cards/sistemi_numerici/MC_eccesso_128]] |
| shift aritmetico | [[02_notes/02_sistemi_numerici/08_shift]] |
| esercizi numeri con segno | [[05_exercises/sistemi_numerici/esercizi_numeri_con_segno]] |
| cheatsheet numeri con segno | [[04_cheatsheets/sistemi_numerici_cheatsheet]] |

## Numeri reali e caratteri

Fonte primaria: `4 - NumeriDecimaliECaratteri.pdf`, slide 1-45. Affidabilita: primaria.

| Query studente | File da consultare |
|---|---|
| virgola fissa | [[02_teoria/virgola_fissa]], [[03_method_cards/MC_virgola_fissa_conversioni]] |
| converti numero frazionario | [[03_method_cards/MC_virgola_fissa_conversioni]], [[02_teoria/virgola_fissa]] |
| virgola mobile | [[02_teoria/virgola_mobile]] |
| IEEE 754 | [[02_teoria/ieee_754]], [[03_method_cards/MC_virgola_mobile_ieee754_decode]], [[03_method_cards/MC_ieee754_encode_base]] |
| bit nascosto | [[02_teoria/ieee_754#Bit nascosto]] |
| eccesso 127 | [[02_teoria/ieee_754#Esponente in eccesso 127]] |
| perdita precisione floating point | [[02_teoria/ieee_754#Perdita di precisione]] |
| errore assoluto relativo | [[02_teoria/ieee_754#Errore assoluto ed errore relativo]] |
| ASCII Unicode | [[02_teoria/codifica_caratteri]], [[03_method_cards/MC_ascii_unicode]] |
| UTF-8 | [[02_teoria/codifica_caratteri#utf-8]], [[03_method_cards/MC_ascii_unicode]] |
| domande IEEE 754 | [[04_domande_chiuse/filtri/rappresentazione_reali_ieee754]], [[05_domande_aperte/numeri_reali_ieee754]] |
| domande caratteri | [[04_domande_chiuse/filtri/caratteri_ascii_unicode]], [[05_domande_aperte/codifica_caratteri]] |

## Codifica numeri e testo - esercitazione ufficiale

Fonte:

- `01_sources/official_exercises/Esercitazione1-CodificaNumeriTesto.pdf`

Argomenti:

- conversioni tra basi;
- modulo e segno;
- complemento a 2;
- confronto MS/CA2;
- eccesso 128;
- overflow;
- ASCII;
- virgola fissa;
- IEEE 754.

File principali:

- [[03_notes/01_sistemi_numerici/conversioni_basi]]
- [[03_notes/01_sistemi_numerici/prefissi_binari_memoria]]
- [[03_notes/02_numeri_con_segno/modulo_segno]]
- [[03_notes/02_numeri_con_segno/complemento_a_2]]
- [[03_notes/02_numeri_con_segno/confronto_ms_ca2]]
- [[03_notes/02_numeri_con_segno/eccesso_128]]
- [[03_notes/02_numeri_con_segno/overflow]]
- [[03_notes/03_numeri_reali/virgola_fissa]]
- [[03_notes/03_numeri_reali/ieee754_singola_precisione]]
- [[03_notes/04_codifica_testo/ascii]]
- [[04_exercises/01_codifica_numeri_testo/esercitazione_01_svolta]]

Usare quando la domanda chiede conversioni numeriche, rappresentazioni con segno, overflow, codifica ASCII, virgola fissa o IEEE 754.

## ISA, MIPS e formato R-type

Fonte primaria: `Lezione1-ISA1-2025.pdf`, slide 1-28. Affidabilita: alta.

| Query | File da aprire | Note |
|---|---|---|
| big picture computer | [[02_notes/isa/01_big_picture_computer]] | processore, memoria, input/output |
| CPU registri memoria ALU control unit | [[02_notes/isa/02_cpu_registri_memoria]] | componenti e Von Neumann |
| RISC CISC MIPS | [[02_notes/isa/03_risc_cisc_mips]] | teoria chiusa/aperta |
| formato istruzioni MIPS | [[02_notes/isa/04_formati_istruzioni_mips]] | R/I/J e R-type |
| codificare add sub slt MIPS | [[03_method_cards/isa/encode_r_type_instruction]] | Esercizi R-type |
| decodificare codice hex MIPS | [[03_method_cards/isa/decode_r_type_instruction]] | Hex -> binario -> assembly |
| registri MIPS | [[03_method_cards/isa/mips_registers_quick_reference]] | Numeri registri e usage |
| assembly vs machine code | [[02_notes/isa/06_assembly_vs_machine_code]] | Concetti teorici |
| domande chiuse ISA | [[05_closed_questions_bible/isa_domande_chiuse]] | Bibbia ISA |
| esercizi ISA1 R-type | [[04_exercises/isa/lezione1_isa1_esercizi_guidati]] | Esercizi ufficiali |

## Lezione2-ISA2-2025.pdf

Argomenti:

- ISA MIPS
- I-type
- addi
- immediate su 16 bit
- indirizzamento memoria
- byte addressable memory
- word / half word / byte
- lw
- sw
- base + offset
- registro base
- `$gp`
- esercizi load/store
- offset in byte
- tabella simboli
- catena assemblatore/linker/loader

File generati:

- [[03_notes/isa/02_istruzioni_i_type]]
- [[03_notes/isa/03_memoria_indirizzamento]]
- [[03_notes/isa/04_load_store]]
- [[04_exercises/isa/02_i_type_load_store]]
- [[05_method_cards/isa/encode_decode_i_type]]
- [[06_exam_training/closed_questions/isa_filtri]]
- [[06_exam_training/open_questions/isa_open_questions]]

| Query | File da aprire | Note |
|---|---|---|
| codifica addi | [[05_method_cards/isa/encode_decode_i_type]] | I-type |
| codifica lw | [[05_method_cards/isa/encode_decode_i_type]], [[03_notes/isa/04_load_store]] | base + offset |
| codifica sw | [[05_method_cards/isa/encode_decode_i_type]], [[03_notes/isa/04_load_store]] | rt sorgente |
| offset in byte | [[03_notes/isa/03_memoria_indirizzamento]], [[04_exercises/isa/02_i_type_load_store]] | word = 4 byte |
| registro base MIPS | [[03_notes/isa/04_load_store]], [[03_notes/isa/03_memoria_indirizzamento]] | base non modificata automaticamente |
| lw sw differenza | [[03_notes/isa/04_load_store]] | direzione dati e ruolo di rt |

## Lezione3-ISA3-2025.pdf

Argomenti:

- ISA MIPS
- J-type
- jump
- branch
- bne
- PC-relative addressing
- pseudodirect addressing
- immediate addressing
- register addressing
- base addressing
- shift left
- if/else in MIPS
- calcolo branch offset
- calcolo jump word address

File generati:

- [[03_notes/isa/05_j_type_jump]]
- [[03_notes/isa/06_branch_pc_relative]]
- [[03_notes/isa/07_addressing_modes]]
- [[03_notes/isa/08_shift_instructions]]
- [[04_exercises/isa/03_jump_branch_if_else]]
- [[05_method_cards/isa/branch_offset]]
- [[05_method_cards/isa/jump_address]]
- [[05_method_cards/isa/addressing_modes]]

| Query | File da aprire | Note |
|---|---|---|
| branch offset bne | [[05_method_cards/isa/branch_offset]], [[03_notes/isa/06_branch_pc_relative]] | PC-relative |
| jump address J-type | [[05_method_cards/isa/jump_address]], [[03_notes/isa/05_j_type_jump]] | pseudodirect |
| if else MIPS | [[04_exercises/isa/03_jump_branch_if_else]] | bne + j |
| addressing modes MIPS | [[05_method_cards/isa/addressing_modes]], [[03_notes/isa/07_addressing_modes]] | riepilogo |
| shift left MIPS | [[03_notes/isa/08_shift_instructions]] | R-type shift |

## Esercitazione2-ISA.pdf

Argomenti:

- ISA MIPS
- assembly vs codice macchina
- ASCII assembly
- decodifica binaria
- decodifica esadecimale
- R-type
- I-type
- J-type
- addi
- lw
- slt
- sub
- and
- andi
- jump target
- branch offset
- beq
- bne
- load/store
- istruzioni native
- pseudoistruzioni
- cicli con registro base

File generati:

- [[04_exercises/isa/04_codifica_decodifica_istruzioni]]
- [[04_exercises/isa/05_jump_branch_esercizi]]
- [[04_exercises/isa/06_load_store_native_loop]]
- [[05_method_cards/isa/decode_machine_instruction]]
- [[05_method_cards/isa/encode_decode_i_type]]
- [[05_method_cards/isa/encode_decode_r_type]]
- [[05_method_cards/isa/jump_address]]
- [[05_method_cards/isa/branch_offset]]
- [[05_method_cards/isa/native_vs_pseudo]]

| Query | File da aprire | Note |
|---|---|---|
| decodifica MIPS binario hex | [[05_method_cards/isa/decode_machine_instruction]], [[04_exercises/isa/04_codifica_decodifica_istruzioni]] | opcode/funct |
| codifica sub addi and andi | [[05_method_cards/isa/encode_decode_r_type]], [[05_method_cards/isa/encode_decode_i_type]] | R/I type |
| jump campo target massimo | [[05_method_cards/isa/jump_address]], [[04_exercises/isa/05_jump_branch_esercizi]] | J-type |
| branch beq bne massimo offset | [[05_method_cards/isa/branch_offset]], [[04_exercises/isa/05_jump_branch_esercizi]] | PC e offset |
| native pseudoistruzioni move li | [[05_method_cards/isa/native_vs_pseudo]], [[04_exercises/isa/06_load_store_native_loop]] | no pseudo |
| ciclo registro base MIPS | [[04_exercises/isa/06_load_store_native_loop]] | incremento base |

## Esercitazione3-ASM.pdf

Argomenti:

- Assembly MIPS
- registri simbolici MIPS
- add/sub R-type
- codifica binaria R-type con registri simbolici
- `.data`
- `.text`
- `.word`
- `.asciiz`
- label
- `lw`
- `la`
- offset array
- cicli su array
- `beq`, `bgtz`, `bltz`, `blt`, `bgt`
- if-then-else
- procedure foglia
- procedure annidate
- `jal`
- `jr $ra`
- `$ra`
- `$sp`
- stack
- syscall

File generati:

- [[03_notes/asm/01_registri_mips_simbolici]]
- [[03_notes/asm/02_data_text_labels]]
- [[03_notes/asm/03_cicli_array_mips]]
- [[03_notes/asm/04_if_then_else_mips]]
- [[03_notes/asm/05_procedure_stack_jal_jr]]
- [[04_exercises/asm/01_registri_operazioni_r_type]]
- [[04_exercises/asm/02_labels_lw_la]]
- [[04_exercises/asm/03_cicli_array]]
- [[04_exercises/asm/04_if_then_else]]
- [[04_exercises/asm/05_procedure]]
- [[05_method_cards/asm/trace_register_values]]
- [[05_method_cards/asm/lw_la_labels]]
- [[05_method_cards/asm/array_loop]]
- [[05_method_cards/asm/procedure_stack]]
- [[06_exam_training/closed_questions/asm_filtri]]
- [[06_exam_training/open_questions/asm_open_questions]]

| Query | File da aprire | Note |
|---|---|---|
| registri simbolici MIPS t0 s0 | [[03_notes/asm/01_registri_mips_simbolici]], [[04_exercises/asm/01_registri_operazioni_r_type]] | numeri e binario |
| lw la label data segment | [[05_method_cards/asm/lw_la_labels]], [[03_notes/asm/02_data_text_labels]], [[04_exercises/asm/02_labels_lw_la]] | indirizzo vs contenuto |
| ciclo array word MIPS | [[05_method_cards/asm/array_loop]], [[03_notes/asm/03_cicli_array_mips]], [[04_exercises/asm/03_cicli_array]] | +4 byte |
| if then else MIPS bgt blt | [[03_notes/asm/04_if_then_else_mips]], [[04_exercises/asm/04_if_then_else]] | pseudo/estese |
| procedure MIPS jal jr ra stack | [[05_method_cards/asm/procedure_stack]], [[03_notes/asm/05_procedure_stack_jal_jr]], [[04_exercises/asm/05_procedure]] | salvare `$ra` |

## Lezione4-ASM-2025.pdf

Argomenti:

- programmazione assembly
- linguaggio macchina
- linguaggio assembler
- linguaggi alto livello
- vantaggi linguaggi alto livello
- vantaggi e svantaggi assembly
- compilatore
- assembler
- linker
- loader
- catena programmativa
- file sorgente
- file oggetto
- file eseguibile
- tabella dei simboli
- assemblatore a due passi
- riferimenti in avanti
- riferimenti esterni
- etichette globali/locali
- convenzioni registri MIPS
- direttive assembler
- `.data`
- `.text`
- `.byte`
- `.word`
- `.globl`
- layout memoria MIPS
- text segment
- data segment
- stack segment
- `lui`
- `ori`
- `li`
- `move`
- pseudoistruzioni
- programma memorizzato
- esercizio if-then-else ASM

File generati/aggiornati:

- [[03_notes/asm/06_linguaggi_e_assembly]]
- [[03_notes/asm/07_vantaggi_svantaggi_assembly]]
- [[03_notes/asm/08_toolchain_compiler_assembler_linker_loader]]
- [[03_notes/asm/09_assembler_due_passi_tabella_simboli]]
- [[03_notes/asm/01_registri_mips_simbolici]]
- [[03_notes/asm/02_data_text_labels]]
- [[03_notes/asm/10_layout_memoria_mips]]
- [[03_notes/asm/11_istruzioni_asm_base]]
- [[03_notes/asm/12_costanti_lui_ori_pseudo_li]]
- [[03_notes/asm/04_if_then_else_mips]]
- [[05_method_cards/asm/toolchain]]
- [[05_method_cards/asm/symbol_table_two_pass]]
- [[05_method_cards/asm/load_32bit_constant]]
- [[04_exercises/asm/06_costanti_pseudoistruzioni]]
- [[04_exercises/asm/11_catena_programmativa]]

| Query | File da aprire | Note |
|---|---|---|
| compiler assembler linker loader | [[05_method_cards/asm/toolchain]], [[03_notes/asm/08_toolchain_compiler_assembler_linker_loader]], [[04_exercises/asm/11_catena_programmativa]] | toolchain |
| assembler due passi tabella simboli | [[05_method_cards/asm/symbol_table_two_pass]], [[03_notes/asm/09_assembler_due_passi_tabella_simboli]], [[04_exercises/asm/11_catena_programmativa]] | riferimenti in avanti |
| direttive data text word globl | [[03_notes/asm/02_data_text_labels]], [[03_notes/asm/10_layout_memoria_mips]] | segmenti |
| pseudoistruzione li move | [[05_method_cards/isa/native_vs_pseudo]], [[03_notes/asm/12_costanti_lui_ori_pseudo_li]] | traduzione assembler |
| costante 32 bit lui ori | [[05_method_cards/asm/load_32bit_constant]], [[04_exercises/asm/06_costanti_pseudoistruzioni]] | 4000000 |

## Lezione5-Procedure-2025.pdf

Argomenti:

- procedure MIPS
- flusso di controllo
- chiamante
- procedura chiamata
- call
- return
- `jal`
- jump and link
- `jr`
- jump register
- `$ra`
- return address
- `$a0-$a3`
- `$v0-$v1`
- passaggio parametri
- parametro per valore
- parametro per indirizzo
- `lw`
- `la`
- sei passi di una procedura
- procedura somma
- procedure annidate
- stack
- syscall
- sistema operativo
- print_int
- print_string
- read_int
- read_string
- exit
- exit2
- stringhe
- `.asciiz`
- terminatore `\0`
- `lb`
- lunghezza stringa

File generati/aggiornati:

- [[03_notes/asm/05_procedure_stack_jal_jr]]
- [[03_notes/asm/13_passaggio_parametri_procedure]]
- [[03_notes/asm/14_syscall_mips]]
- [[03_notes/asm/15_stringhe_asm]]
- [[04_exercises/asm/07_procedura_somma]]
- [[04_exercises/asm/08_syscall_print]]
- [[04_exercises/asm/09_lunghezza_stringa]]
- [[05_method_cards/asm/procedure_call_conventions]]
- [[05_method_cards/asm/syscall]]
- [[05_method_cards/asm/string_length]]

| Query | File da aprire | Note |
|---|---|---|
| procedura jal jr ra parametri | [[05_method_cards/asm/procedure_call_conventions]], [[03_notes/asm/05_procedure_stack_jal_jr]], [[04_exercises/asm/07_procedura_somma]] | call/return |
| passaggio parametri valore indirizzo | [[03_notes/asm/13_passaggio_parametri_procedure]], [[05_method_cards/asm/procedure_call_conventions]] | `$a0-$a3`, `$v0-$v1` |
| syscall print_int print_string | [[05_method_cards/asm/syscall]], [[03_notes/asm/14_syscall_mips]], [[04_exercises/asm/08_syscall_print]] | valore vs indirizzo |
| lunghezza stringa asciiz lb | [[05_method_cards/asm/string_length]], [[03_notes/asm/15_stringhe_asm]], [[04_exercises/asm/09_lunghezza_stringa]] | byte e terminatore |

## Lezione6-ProcStack-2025.pdf

Argomenti:

- procedure MIPS
- convenzioni registri
- `$t` temporaries
- `$s` saved temporaries
- caller-saved
- callee-saved
- procedure foglia
- procedure non foglia
- procedure innestate
- `$ra`
- `jal`
- stack
- stack frame
- `$sp`
- `$fp`
- saved registers
- local variables
- parametri oltre i primi 4
- prologo procedura
- epilogo procedura
- `min_array`
- `min2numeri`
- frame da 24 byte
- frame da 40 byte
- `slt`
- `bltz`
- `move`
- syscall print_int

File generati/aggiornati:

- [[03_notes/asm/16_convenzioni_t_s_registers]]
- [[03_notes/asm/05_procedure_stack_jal_jr]]
- [[03_notes/asm/17_stack_frame_sp_fp]]
- [[03_notes/asm/18_prologo_epilogo_procedura]]
- [[04_exercises/asm/10_min_array_procedure_stack]]
- [[05_method_cards/asm/caller_callee_saved]]
- [[05_method_cards/asm/stack_frame]]
- [[05_method_cards/asm/non_leaf_procedure]]

| Query | File da aprire | Note |
|---|---|---|
| registri t s caller callee saved | [[05_method_cards/asm/caller_callee_saved]], [[03_notes/asm/16_convenzioni_t_s_registers]], [[03_notes/asm/01_registri_mips_simbolici]] | convenzioni |
| stack frame sp fp | [[05_method_cards/asm/stack_frame]], [[03_notes/asm/17_stack_frame_sp_fp]], [[03_notes/asm/18_prologo_epilogo_procedura]] | prologo/epilogo |
| procedura non foglia salvare ra | [[05_method_cards/asm/non_leaf_procedure]], [[03_notes/asm/05_procedure_stack_jal_jr]], [[04_exercises/asm/10_min_array_procedure_stack]] | `jal` sovrascrive |
| min_array min2numeri minimo array | [[04_exercises/asm/10_min_array_procedure_stack]], [[05_method_cards/asm/non_leaf_procedure]], [[05_method_cards/asm/stack_frame]] | frame 24/40 |

## 5 - Reti Combinatorie (1).pdf

Argomenti:

- circuiti digitali
- circuiti integrati
- SSI, MSI, LSI, VLSI
- segnale alto/basso
- rete combinatoria
- rete sequenziale
- porte logiche
- AND, OR, NOT
- NAND, NOR, XOR
- porte a N ingressi
- porte universali
- decoder
- multiplexer
- selettore
- mux 2-to-1
- mux 4-to-1
- logiche a due livelli
- somma di prodotti
- prodotto di somme
- PLA
- array di elementi logici
- bus
- mux a 32 bit

File generati:

- [[03_notes/circuiti/01_intro_circuiti_digitali]]
- [[03_notes/circuiti/02_combinatorie_vs_sequenziali]]
- [[03_notes/circuiti/03_porte_logiche]]
- [[03_notes/circuiti/04_porte_n_ingressi_universalita]]
- [[03_notes/circuiti/05_decoder]]
- [[03_notes/circuiti/06_multiplexer]]
- [[03_notes/circuiti/07_logiche_due_livelli_pla]]
- [[03_notes/circuiti/08_array_elementi_logici_bus]]
- [[04_exercises/circuiti/01_tabelle_porte_logiche]]
- [[04_exercises/circuiti/02_decoder]]
- [[04_exercises/circuiti/03_multiplexer_funzioni]]
- [[04_exercises/circuiti/04_somma_prodotti_pla]]
- [[05_method_cards/circuiti/combinatoria_vs_sequenziale]]
- [[05_method_cards/circuiti/porte_logiche]]
- [[05_method_cards/circuiti/decoder]]
- [[05_method_cards/circuiti/multiplexer]]
- [[05_method_cards/circuiti/somma_prodotti]]
- [[05_method_cards/circuiti/bus_array_logici]]

| Query | File da aprire | Note |
|---|---|---|
| rete combinatoria sequenziale | [[05_method_cards/circuiti/combinatoria_vs_sequenziale]], [[03_notes/circuiti/02_combinatorie_vs_sequenziali]] | memoria/stato |
| porte logiche AND OR NOT NAND NOR XOR | [[05_method_cards/circuiti/porte_logiche]], [[03_notes/circuiti/03_porte_logiche]], [[03_notes/circuiti/04_porte_n_ingressi_universalita]] | tabelle |
| decoder 2^n uscite out attiva | [[05_method_cards/circuiti/decoder]], [[03_notes/circuiti/05_decoder]], [[04_exercises/circuiti/02_decoder]] | one-hot |
| multiplexer mux selettore | [[05_method_cards/circuiti/multiplexer]], [[03_notes/circuiti/06_multiplexer]], [[04_exercises/circuiti/03_multiplexer_funzioni]] | 2-to-1, 4-to-1 |
| somma di prodotti PLA minterm | [[05_method_cards/circuiti/somma_prodotti]], [[03_notes/circuiti/07_logiche_due_livelli_pla]], [[04_exercises/circuiti/04_somma_prodotti_pla]] | metodo generale |
| bus array logici 32 bit mux | [[05_method_cards/circuiti/bus_array_logici]], [[03_notes/circuiti/08_array_elementi_logici_bus]] | array 1 bit |

## 6 - Reti Combinatorie (2).pdf

Argomenti:

- ALU
- Arithmetic Logic Unit
- circuiti combinatori
- operazioni aritmetico-logiche
- AND
- OR
- ADD
- SUB
- NOR
- SLT
- BEQ
- BNE
- ALU a 1 bit
- ALU a 32 bit
- full-adder
- CarryIn
- CarryOut
- Sum
- ripple carry
- sottrazione in complemento a 2
- Binvert
- Ainvert
- Bnegate
- Operation
- Less
- Set
- Zero
- overflow
- De Morgan
- `a - b = a + (b' + 1)`
- `CarryOut = a*b + a*CarryIn + b*CarryIn`

File generati/aggiornati:

- [[03_notes/circuiti/09_alu_intro]]
- [[03_notes/circuiti/10_blocchi_base_alu]]
- [[03_notes/circuiti/11_alu_1bit_logica]]
- [[03_notes/circuiti/12_full_adder]]
- [[03_notes/circuiti/13_alu_1bit_add_and_or]]
- [[03_notes/circuiti/14_sottrazione_ca2_alu]]
- [[03_notes/circuiti/15_nor_de_morgan_alu]]
- [[03_notes/circuiti/16_alu_32bit_ripple_carry]]
- [[03_notes/circuiti/17_slt_alu]]
- [[03_notes/circuiti/18_beq_zero_alu]]
- [[03_notes/circuiti/19_overflow_alu]]
- [[03_notes/circuiti/20_controllo_alu]]
- [[04_exercises/circuiti/05_full_adder]]
- [[04_exercises/circuiti/06_sottrazione_ca2_alu]]
- [[04_exercises/circuiti/07_slt_beq_alu]]
- [[04_exercises/circuiti/08_alu_control_table]]
- [[05_method_cards/circuiti/alu_overview]]
- [[05_method_cards/circuiti/full_adder]]
- [[05_method_cards/circuiti/subtraction_ca2_alu]]
- [[05_method_cards/circuiti/ripple_carry]]
- [[05_method_cards/circuiti/slt_beq]]
- [[05_method_cards/circuiti/alu_control]]

| Query | File da aprire | Note |
|---|---|---|
| ALU Arithmetic Logic Unit | [[05_method_cards/circuiti/alu_overview]], [[03_notes/circuiti/09_alu_intro]] | definizione |
| full adder CarryIn CarryOut Sum | [[05_method_cards/circuiti/full_adder]], [[03_notes/circuiti/12_full_adder]], [[04_exercises/circuiti/05_full_adder]] | formule |
| sottrazione CA2 ALU Bnegate | [[05_method_cards/circuiti/subtraction_ca2_alu]], [[03_notes/circuiti/14_sottrazione_ca2_alu]], [[04_exercises/circuiti/06_sottrazione_ca2_alu]] | inverti B + CarryIn |
| ripple carry ALU 32 bit | [[05_method_cards/circuiti/ripple_carry]], [[03_notes/circuiti/16_alu_32bit_ripple_carry]] | propagazione carry |
| SLT BEQ Zero Less ALU | [[05_method_cards/circuiti/slt_beq]], [[03_notes/circuiti/17_slt_alu]], [[03_notes/circuiti/18_beq_zero_alu]] | confronto |
| controllo ALU Operation Ainvert Binvert | [[05_method_cards/circuiti/alu_control]], [[03_notes/circuiti/20_controllo_alu]], [[04_exercises/circuiti/08_alu_control_table]] | segnali |

## 8 - Reti Sequenziali (all).pdf

Argomenti:

- circuiti sequenziali
- circuiti combinatori vs sequenziali
- stato
- elementi di memoria
- bistabili
- circuito combinatorio
- stato corrente
- stato successivo
- circuiti sequenziali asincroni
- circuiti sequenziali sincroni
- clock
- periodo di clock
- frequenza
- `F = 1/T`
- rising edge
- falling edge
- SR latch
- set
- reset
- porte NOR concatenate
- combinazione di riposo
- configurazione instabile
- reset hardware
- latch clockato
- D latch
- setup time
- hold time
- D flip-flop
- master latch
- slave latch
- falling triggered
- registro hardware
- register file
- D flip-flop nel register file
- decoder per scrittura
- multiplexer per lettura
- segnale Write
- datapath e register file

File generati/aggiornati:

- [[03_notes/circuiti/02_combinatorie_vs_sequenziali]]
- [[03_notes/circuiti/21_circuiti_sequenziali_famiglie]]
- [[03_notes/circuiti/22_clock]]
- [[03_notes/circuiti/23_sr_latch]]
- [[03_notes/circuiti/24_latch_clock_d_latch]]
- [[03_notes/circuiti/25_setup_hold_time]]
- [[03_notes/circuiti/26_d_flip_flop]]
- [[03_notes/circuiti/27_registri]]
- [[03_notes/circuiti/28_register_file]]
- [[04_exercises/circuiti/09_sr_latch_table]]
- [[04_exercises/circuiti/10_clock_period_setup_hold]]
- [[04_exercises/circuiti/11_d_latch_flip_flop]]
- [[04_exercises/circuiti/12_register_file]]
- [[05_method_cards/circuiti/sequential_vs_combinational]]
- [[05_method_cards/circuiti/clock]]
- [[05_method_cards/circuiti/sr_latch]]
- [[05_method_cards/circuiti/d_latch_flip_flop]]
- [[05_method_cards/circuiti/setup_hold]]
- [[05_method_cards/circuiti/register_file]]

| Query | File da aprire | Note |
|---|---|---|
| circuiti sequenziali stato memoria | [[05_method_cards/circuiti/sequential_vs_combinational]], [[03_notes/circuiti/02_combinatorie_vs_sequenziali]], [[03_notes/circuiti/21_circuiti_sequenziali_famiglie]] | stato |
| clock periodo frequenza edge | [[05_method_cards/circuiti/clock]], [[03_notes/circuiti/22_clock]] | F=1/T |
| SR latch set reset NOR | [[05_method_cards/circuiti/sr_latch]], [[03_notes/circuiti/23_sr_latch]], [[04_exercises/circuiti/09_sr_latch_table]] | tabella |
| D latch flip flop master slave | [[05_method_cards/circuiti/d_latch_flip_flop]], [[03_notes/circuiti/24_latch_clock_d_latch]], [[03_notes/circuiti/26_d_flip_flop]] | falling triggered nel PDF |
| setup hold time clock | [[05_method_cards/circuiti/setup_hold]], [[03_notes/circuiti/25_setup_hold_time]], [[04_exercises/circuiti/10_clock_period_setup_hold]] | stabilita |
| register file mux decoder Write | [[05_method_cards/circuiti/register_file]], [[03_notes/circuiti/28_register_file]], [[04_exercises/circuiti/12_register_file]] | datapath |

## Esercitazione5_RetiCombinatorie.pdf

Argomenti:

- esercizi reti combinatorie
- funzione logica da circuito
- output sequence da circuito
- tabella di verita
- somma di prodotti
- OR di AND
- minterm
- circuito da funzione booleana
- display a 7 segmenti
- segmenti orizzontali
- segmenti verticali
- universalita NAND
- NOT con NAND
- AND con NAND
- OR con NAND
- algebra booleana
- principio di dualita
- De Morgan
- errori libro B-10 B-11 B-12

File generati/aggiornati:

- [[03_notes/circuiti/03_porte_logiche]]
- [[03_notes/circuiti/07_logiche_due_livelli_pla]]
- [[03_notes/circuiti/29_algebra_booleana_nand]]
- [[03_notes/circuiti/30_errori_noti_libro_reti_combinatorie]]
- [[04_exercises/circuiti/13_riconoscere_funzione_da_circuito]]
- [[04_exercises/circuiti/14_sequenza_output_da_circuito]]
- [[04_exercises/circuiti/15_tabella_verita_somma_prodotti]]
- [[04_exercises/circuiti/16_display_7_segmenti]]
- [[04_exercises/circuiti/17_universalita_nand]]
- [[05_method_cards/circuiti/read_logic_circuit]]
- [[05_method_cards/circuiti/truth_table_to_sop]]
- [[05_method_cards/circuiti/output_sequence_from_circuit]]
- [[05_method_cards/circuiti/display_7_segmenti]]

| Query | File da aprire | Note |
|---|---|---|
| funzione logica da circuito | [[05_method_cards/circuiti/read_logic_circuit]], [[04_exercises/circuiti/13_riconoscere_funzione_da_circuito]], [[03_notes/circuiti/03_porte_logiche]] | nodi intermedi |
| sequenza output circuito | [[05_method_cards/circuiti/output_sequence_from_circuit]], [[04_exercises/circuiti/14_sequenza_output_da_circuito]] | ordine righe |
| tabella verita somma prodotti minterm | [[05_method_cards/circuiti/truth_table_to_sop]], [[04_exercises/circuiti/15_tabella_verita_somma_prodotti]], [[03_notes/circuiti/07_logiche_due_livelli_pla]] | SOP |
| display 7 segmenti input verticale orizzontale | [[05_method_cards/circuiti/display_7_segmenti]], [[04_exercises/circuiti/16_display_7_segmenti]] | segmenti |
| universalita NAND NOT AND OR | [[04_exercises/circuiti/17_universalita_nand]], [[03_notes/circuiti/29_algebra_booleana_nand]], [[05_method_cards/circuiti/porte_logiche]] | NAND |
| errori libro B-10 B-11 B-12 | [[03_notes/circuiti/30_errori_noti_libro_reti_combinatorie]], [[03_notes/circuiti/06_multiplexer]], [[03_notes/circuiti/07_logiche_due_livelli_pla]] | refusi libro |

## Esercitazione6_RAMRegfileFSM.pdf

Argomenti:

- RAM
- dimensione memoria
- altezza memoria
- bit indirizzo
- parola di memoria
- Kbit
- MB
- SRAM
- DRAM
- refresh DRAM
- tempo accesso SRAM
- sequenza indirizzi esadecimali
- register file
- Read register number 1
- Read register number 2
- Write register
- Write data
- Write
- Read data 1
- Read data 2
- clock
- onda quadra
- periodo
- frequenza
- Hertz
- MHz
- FSM
- Finite State Machine
- next-state function
- output function
- coin locker
- ascensore due piani
- cancello automatico
- motore elettrico
- cassaforte combinazione
- sequenza lampadine
- Moore FSM

File generati/aggiornati:

- [[03_notes/memoria/01_ram_dimensioni_indirizzi]]
- [[03_notes/memoria/02_capacita_memoria]]
- [[03_notes/memoria/03_sram_dram]]
- [[03_notes/memoria/04_sequenze_indirizzi_valori]]
- [[03_notes/circuiti/22_clock]]
- [[03_notes/circuiti/28_register_file]]
- [[03_notes/circuiti/31_fsm_intro_operativa]]
- [[04_exercises/memoria/01_ram_altezza_indirizzo]]
- [[04_exercises/memoria/02_capacita_da_indirizzi]]
- [[04_exercises/memoria/03_sram_dram_crocette]]
- [[04_exercises/memoria/04_sequenza_indirizzi_esadecimale]]
- [[04_exercises/circuiti/18_register_file_read_write]]
- [[04_exercises/circuiti/19_clock_frequency]]
- [[04_exercises/circuiti/20_fsm_coin_locker]]
- [[04_exercises/circuiti/21_fsm_ascensore_due_piani]]
- [[04_exercises/circuiti/22_fsm_cancello_automatico]]
- [[04_exercises/circuiti/23_fsm_motore_accendi_spegni]]
- [[04_exercises/circuiti/24_fsm_cassaforte_combinazione]]
- [[04_exercises/circuiti/25_fsm_lampadine_sequenza]]
- [[05_method_cards/memoria/memory_size_address_bits]]
- [[05_method_cards/memoria/sram_dram]]
- [[05_method_cards/circuiti/register_file_read_write]]
- [[05_method_cards/circuiti/clock_frequency]]
- [[05_method_cards/circuiti/fsm_from_description]]
- [[05_method_cards/circuiti/fsm_next_state_boolean]]

| Query | File da aprire | Note |
|---|---|---|
| altezza memoria bit indirizzo 4096 Kbit parola 4 byte | [[05_method_cards/memoria/memory_size_address_bits]], [[03_notes/memoria/01_ram_dimensioni_indirizzi]], [[04_exercises/memoria/01_ram_altezza_indirizzo]] | RAM |
| capacita memoria indirizzi 30 bit parola 64 bit MB | [[05_method_cards/memoria/memory_size_address_bits]], [[03_notes/memoria/02_capacita_memoria]], [[04_exercises/memoria/02_capacita_da_indirizzi]] | 8192 MB |
| SRAM DRAM refresh tempo accesso | [[05_method_cards/memoria/sram_dram]], [[03_notes/memoria/03_sram_dram]], [[04_exercises/memoria/03_sram_dram_crocette]] | crocette |
| register file Read Data WriteData Write 0 | [[05_method_cards/circuiti/register_file_read_write]], [[03_notes/circuiti/28_register_file]], [[04_exercises/circuiti/18_register_file_read_write]] | MIPS32 |
| clock frequenza periodo Hertz MHz | [[05_method_cards/circuiti/clock_frequency]], [[03_notes/circuiti/22_clock]], [[04_exercises/circuiti/19_clock_frequency]] | f=1/T |
| FSM next-state output function Moore | [[05_method_cards/circuiti/fsm_from_description]], [[05_method_cards/circuiti/fsm_next_state_boolean]], [[03_notes/circuiti/31_fsm_intro_operativa]] | metodo |

## SR-Latch.ppsx

Argomenti:

- S-R latch
- SR latch con NOR
- Set Reset latch
- stato interno
- Old_Q
- Q
- Qbar
- Q'
- retroazione
- stabilita
- configurazione di riposo
- hold
- reset
- set
- configurazione proibita
- S=0 R=0
- S=0 R=1
- S=1 R=0
- S=1 R=1
- complementarieta Q Qbar
- animazione propagazione latch

File generati/aggiornati:

- [[03_notes/circuiti/23_sr_latch]]
- [[03_notes/circuiti/32_sr_latch_dinamica_stabilizzazione]]
- [[03_notes/circuiti/24_latch_clock_d_latch]]
- [[04_exercises/circuiti/09_sr_latch_table]]
- [[04_exercises/circuiti/26_sr_latch_casi_animati]]
- [[05_method_cards/circuiti/sr_latch]]
- [[05_method_cards/circuiti/sr_latch_stability]]

| Query | File da aprire | Note |
|---|---|---|
| SR latch Old_Q tabella S R Q Qbar | [[05_method_cards/circuiti/sr_latch]], [[04_exercises/circuiti/09_sr_latch_table]], [[03_notes/circuiti/23_sr_latch]] | tabella |
| SR latch configurazione proibita S=1 R=1 | [[05_method_cards/circuiti/sr_latch_stability]], [[03_notes/circuiti/32_sr_latch_dinamica_stabilizzazione]], [[04_exercises/circuiti/26_sr_latch_casi_animati]] | forbidden |
| SR latch stabilita retroazione NOR concatenate | [[03_notes/circuiti/32_sr_latch_dinamica_stabilizzazione]], [[05_method_cards/circuiti/sr_latch_stability]], [[04_exercises/circuiti/26_sr_latch_casi_animati]] | dinamica |

## Cap5_Datapath.pdf

Argomenti:

- datapath
- control unit
- MIPS datapath
- processor implementation
- single-cycle datapath
- multicycle datapath
- instruction fetch
- PC
- PC+4
- instruction memory
- data memory
- register file
- ALU
- sign extend
- shift left 2
- branch target address
- branch taken
- branch not taken
- jump address
- mux
- RegDst
- ALUSrc
- MemtoReg
- RegWrite
- MemRead
- MemWrite
- Branch
- PCSrc
- ALUOp
- ALU control
- R-format
- lw
- sw
- beq
- j
- PCWrite
- PCWriteCond
- IorD
- IRWrite
- ALUSrcA
- ALUSrcB
- PCSource
- IR
- MDR
- A register
- B register
- ALUOut
- finite state control
- exceptions
- EPC
- Cause
- overflow

File generati/aggiornati:

- [[03_notes/datapath/01_intro_datapath_control]]
- [[03_notes/datapath/02_subset_mips_implementato]]
- [[03_notes/datapath/03_passi_comuni_istruzioni]]
- [[03_notes/datapath/04_combinational_vs_state_elements]]
- [[03_notes/datapath/05_instruction_fetch_pc]]
- [[03_notes/datapath/06_register_file_datapath]]
- [[03_notes/datapath/07_r_type_datapath]]
- [[03_notes/datapath/08_lw_sw_datapath]]
- [[03_notes/datapath/09_branch_beq_datapath]]
- [[03_notes/datapath/10_jump_datapath]]
- [[03_notes/datapath/11_mux_datapath]]
- [[03_notes/datapath/12_single_cycle_control_signals]]
- [[03_notes/datapath/13_alu_control]]
- [[03_notes/datapath/14_single_cycle_vs_multicycle]]
- [[03_notes/datapath/15_multicycle_datapath]]
- [[03_notes/datapath/16_multicycle_control_fsm]]
- [[03_notes/datapath/17_exceptions_datapath]]
- [[04_exercises/datapath/01_instruction_fetch]]
- [[04_exercises/datapath/02_r_type_flow]]
- [[04_exercises/datapath/03_lw_sw_flow]]
- [[04_exercises/datapath/04_beq_flow]]
- [[04_exercises/datapath/05_control_signals_table]]
- [[04_exercises/datapath/06_single_vs_multicycle]]
- [[04_exercises/datapath/07_multicycle_steps]]
- [[05_method_cards/datapath/instruction_flow]]
- [[05_method_cards/datapath/control_signals_single_cycle]]
- [[05_method_cards/datapath/branch_target]]
- [[05_method_cards/datapath/muxes]]
- [[05_method_cards/datapath/multicycle_overview]]

| Query | File da aprire | Note |
|---|---|---|
| datapath control unit processore MIPS | [[03_notes/datapath/01_intro_datapath_control]], [[03_notes/datapath/02_subset_mips_implementato]], [[05_method_cards/datapath/instruction_flow]] | overview |
| instruction fetch PC PC+4 | [[03_notes/datapath/05_instruction_fetch_pc]], [[04_exercises/datapath/01_instruction_fetch]] | fetch |
| R-type datapath RegDst ALUOp | [[03_notes/datapath/07_r_type_datapath]], [[04_exercises/datapath/02_r_type_flow]], [[05_method_cards/datapath/control_signals_single_cycle]] | R-format |
| lw sw datapath MemtoReg ALUSrc sign extend | [[03_notes/datapath/08_lw_sw_datapath]], [[04_exercises/datapath/03_lw_sw_flow]], [[05_method_cards/datapath/control_signals_single_cycle]] | memory |
| beq branch target Branch AND Zero PCSrc | [[03_notes/datapath/09_branch_beq_datapath]], [[05_method_cards/datapath/branch_target]], [[04_exercises/datapath/04_beq_flow]] | branch |
| single-cycle multicycle IR MDR ALUOut | [[03_notes/datapath/14_single_cycle_vs_multicycle]], [[03_notes/datapath/15_multicycle_datapath]], [[05_method_cards/datapath/multicycle_overview]] | confronto |

## Lezione4-Datapath-2025.pdf

Argomenti:

- datapath concetti base
- MIPS datapath
- add sub and or slt
- lw sw
- beq j
- register file
- ALU
- realizzare datapath
- metodologia clocking
- fetch
- decode
- execute
- Instruction Register
- Program Counter
- PC
- PC+4
- instruction memory
- adder
- opcode
- funct code
- R-Type execute
- load store execute
- data memory
- sign extend
- MemRead
- MemWrite
- beq execute
- branch target
- Shift left 2
- Zero
- vista astratta datapath
- multiplexer datapath
- ALUSrc
- MemtoReg
- PCSrc
- single-cycle
- multi-cycle
- spreco di tempo single-cycle

File generati/aggiornati:

- [[03_notes/datapath/01_intro_datapath_control]]
- [[03_notes/datapath/02_subset_mips_implementato]]
- [[03_notes/datapath/05_instruction_fetch_pc]]
- [[03_notes/datapath/06_register_file_datapath]]
- [[03_notes/datapath/07_r_type_datapath]]
- [[03_notes/datapath/08_lw_sw_datapath]]
- [[03_notes/datapath/09_branch_beq_datapath]]
- [[03_notes/datapath/11_mux_datapath]]
- [[03_notes/datapath/14_single_cycle_vs_multicycle]]
- [[03_notes/datapath/18_fetch_decode_execute]]
- [[03_notes/datapath/19_lezione4_mappa_visuale_datapath]]
- [[04_exercises/datapath/08_componenti_fetch_decode_execute]]
- [[05_method_cards/datapath/build_datapath_steps]]

| Query | File da aprire | Note |
|---|---|---|
| Lezione4 datapath concetti base fetch decode execute | [[03_notes/datapath/18_fetch_decode_execute]], [[05_method_cards/datapath/build_datapath_steps]], [[03_notes/datapath/19_lezione4_mappa_visuale_datapath]] | sintesi docente |
| componenti fetch instruction memory PC adder | [[03_notes/datapath/05_instruction_fetch_pc]], [[04_exercises/datapath/01_instruction_fetch]] | fetch |
| execute R-Type register file ALU | [[03_notes/datapath/07_r_type_datapath]], [[04_exercises/datapath/02_r_type_flow]] | R-type |
| execute load store data memory sign extend | [[03_notes/datapath/08_lw_sw_datapath]], [[04_exercises/datapath/03_lw_sw_flow]] | memory |
| execute beq Zero Shift left 2 branch target | [[03_notes/datapath/09_branch_beq_datapath]], [[04_exercises/datapath/04_beq_flow]], [[05_method_cards/datapath/branch_target]] | branch |

## Lezione5-Datapath-2025.pdf

Argomenti:

- datapath multi-cycle
- datapath multi-ciclo
- single-cycle vs multi-cycle
- ciclo clock piu' corto
- istruzioni in piu' cicli
- riuso unita funzionali
- meno replicazione
- registri aggiuntivi
- IR
- Instruction Register
- MDR
- Memory Data Register
- A register
- B register
- ALUOut
- fetch multi-ciclo
- decode register fetch
- instruction steps
- R-Type multi-cycle
- lw multi-cycle
- sw multi-cycle
- beq multi-cycle
- jump multi-cycle
- MemRead
- MemWrite
- IorD
- IRWrite
- PCWrite
- PCWriteCond
- ALUSrcA
- ALUSrcB
- ALUOp
- PCSource
- RegDst
- RegWrite
- MemtoReg
- FSM controllo
- state register
- PLA control
- next-state
- output function
- controllo a due livelli
- opcode
- funct code

File generati/aggiornati:

- [[03_notes/datapath/14_single_cycle_vs_multicycle]]
- [[03_notes/datapath/15_multicycle_datapath]]
- [[03_notes/datapath/16_multicycle_control_fsm]]
- [[03_notes/datapath/20_multicycle_passi_istruzioni]]
- [[03_notes/datapath/21_multicycle_fetch_decode]]
- [[03_notes/datapath/22_multicycle_steps_by_instruction]]
- [[03_notes/datapath/23_multicycle_control_signals_1bit]]
- [[03_notes/datapath/24_multicycle_control_signals_2bit]]
- [[03_notes/datapath/25_multicycle_jump]]
- [[04_exercises/datapath/09_multicycle_instruction_steps_by_type]]
- [[04_exercises/datapath/10_multicycle_control_signals]]
- [[04_exercises/datapath/11_multicycle_fsm_control]]
- [[04_exercises/datapath/17_esercitazione7_datapath]]
- [[05_method_cards/datapath/multicycle_steps]]
- [[05_method_cards/datapath/multicycle_control_signals]]
- [[05_method_cards/datapath/multicycle_fsm]]

| Query | File da aprire | Note |
|---|---|---|
| datapath multi-ciclo registri intermedi riuso unita | [[03_notes/datapath/15_multicycle_datapath]], [[03_notes/datapath/14_single_cycle_vs_multicycle]], [[05_method_cards/datapath/multicycle_overview]], [[04_exercises/datapath/17_esercitazione7_datapath]] | overview |
| passi multi-ciclo lw R-Type beq jump | [[05_method_cards/datapath/multicycle_steps]], [[03_notes/datapath/20_multicycle_passi_istruzioni]], [[04_exercises/datapath/09_multicycle_instruction_steps_by_type]], [[04_exercises/datapath/17_esercitazione7_datapath]] | passi |
| segnali controllo multi-ciclo IorD ALUSrcB PCSource | [[05_method_cards/datapath/multicycle_control_signals]], [[03_notes/datapath/23_multicycle_control_signals_1bit]], [[03_notes/datapath/24_multicycle_control_signals_2bit]], [[04_exercises/datapath/17_esercitazione7_datapath]] | segnali |
| FSM controllo state register PLA next-state output | [[05_method_cards/datapath/multicycle_fsm]], [[03_notes/datapath/16_multicycle_control_fsm]], [[04_exercises/datapath/11_multicycle_fsm_control]] | FSM |

## Lezione6-Eccezioni-2025.pdf

Argomenti:

- eccezioni;
- interruzioni;
- handler;
- indirizzo fisso;
- interruzioni vettorizzate;
- `Cause`;
- `EPC`;
- `BadVAddr`;
- `Status`;
- coprocessore 0;
- `mfc0`;
- `mtc0`;
- istruzione non valida;
- overflow aritmetico;
- `PCSource=11`;
- `EPCWrite`;
- `CauseWrite`;
- `IntCause`;
- handler `0x80000180`;
- `AdEL`;
- `Ov`;
- accesso memoria non allineato.

File generati/aggiornati:

- [[03_notes/datapath/26_eccezioni_interruzioni_intro]]
- [[03_notes/datapath/27_gestione_eccezioni_generale]]
- [[03_notes/datapath/28_indirizzo_fisso_vs_vettorizzate]]
- [[03_notes/datapath/29_eccezioni_mips]]
- [[03_notes/datapath/17_exceptions_datapath]]
- [[03_notes/datapath/30_coprocessore0_registri]]
- [[03_notes/datapath/31_registro_cause_status_badaddr]]
- [[03_notes/datapath/32_tabella_eccezioni_mips]]
- [[03_notes/datapath/33_esempio_overflow_eccezione]]
- [[03_notes/datapath/34_accesso_memoria_badaddr]]
- [[04_exercises/datapath/12_eccezioni_vs_interruzioni]]
- [[04_exercises/datapath/13_mips_exception_steps]]
- [[04_exercises/datapath/14_overflow_exception_example]]
- [[04_exercises/datapath/15_badaddr_memory_exception]]
- [[04_exercises/datapath/16_coprocessore0_registers]]
- [[04_exercises/datapath/18_esercitazione_eccezioni]]
- [[05_method_cards/datapath/exceptions_interrupts]]
- [[05_method_cards/datapath/mips_exception_handling]]
- [[05_method_cards/datapath/coprocessor0_registers]]
- [[05_method_cards/datapath/exception_register_values]]

| Query | File da aprire | Note |
|---|---|---|
| eccezione interruzione differenza sincrona asincrona | [[05_method_cards/datapath/exceptions_interrupts]], [[03_notes/datapath/26_eccezioni_interruzioni_intro]], [[04_exercises/datapath/12_eccezioni_vs_interruzioni]] | teoria |
| gestione eccezione MIPS EPC Cause PC 0x80000180 | [[05_method_cards/datapath/mips_exception_handling]], [[03_notes/datapath/29_eccezioni_mips]], [[04_exercises/datapath/13_mips_exception_steps]] | passi |
| datapath eccezioni EPCWrite CauseWrite IntCause PCSource=11 | [[03_notes/datapath/17_exceptions_datapath]], [[05_method_cards/datapath/mips_exception_handling]] | segnali |
| coprocessore 0 BadVAddr Status Cause EPC numeri | [[05_method_cards/datapath/coprocessor0_registers]], [[03_notes/datapath/30_coprocessore0_registri]], [[04_exercises/datapath/16_coprocessore0_registers]] | CP0 |
| registro Cause codici AdEL Ov RI syscall | [[03_notes/datapath/32_tabella_eccezioni_mips]], [[03_notes/datapath/31_registro_cause_status_badaddr]] | codici |
| overflow aritmetico EPC Cause 0x00000030 | [[03_notes/datapath/33_esempio_overflow_eccezione]], [[04_exercises/datapath/14_overflow_exception_example]], [[05_method_cards/datapath/exception_register_values]] | esempio |
| BadVAddr accesso non allineato lw 3 t0 | [[03_notes/datapath/34_accesso_memoria_badaddr]], [[04_exercises/datapath/15_badaddr_memory_exception]], [[05_method_cards/datapath/exception_register_values]] | esercizio |

## dispensaIO.pdf - Introduzione all'Input/Output

Fonte primaria: `dispensaIO.pdf`, A.A. 2022-2023 rev.CF. Affidabilita: alta per concetti generali I/O.

Argomenti:

- Input/Output;
- CPU e periferiche;
- canale di comunicazione;
- interfacce standard hardware/software;
- common bus;
- bus di sistema;
- Data Bus;
- Control Bus;
- Address Bus;
- bus condiviso;
- collo di bottiglia;
- protocollo di accesso;
- Memory Mapped I/O;
- registri mappati in memoria;
- registro stato periferica;
- registro dati periferica;
- busy;
- ready;
- QTSPIM Memory Mapped I/O;
- Programmed I/O;
- polling;
- busy waiting;
- Interrupt Driven I/O;
- interrupt;
- interrupt acknowledge;
- salvataggio contesto;
- gestore eccezioni;
- DMA;
- Direct Memory Access;
- controller DMA;
- registro indirizzo memoria;
- registro volume dati;
- interrupt completamento;
- banda passante;
- latenza;
- prestazioni I/O.

File generati/aggiornati:

- [[03_notes/io/01_intro_input_output]]
- [[03_notes/io/02_bus_sistema]]
- [[03_notes/io/03_memory_mapped_io]]
- [[03_notes/io/04_programmed_io_polling]]
- [[03_notes/io/05_interrupt_driven_io]]
- [[03_notes/io/06_dma]]
- [[03_notes/io/07_prestazioni_io]]
- [[04_exercises/io/01_memory_mapped_io]]
- [[04_exercises/io/02_confronto_tecniche_io]]
- [[04_exercises/io/03_polling_busy_waiting]]
- [[04_exercises/io/04_interrupt_sequence]]
- [[04_exercises/io/05_dma_sequence]]
- [[04_exercises/io/06_prestazioni_io]]
- [[05_method_cards/io/io_overview]]
- [[05_method_cards/io/bus_system]]
- [[05_method_cards/io/memory_mapped_io]]
- [[05_method_cards/io/programmed_io]]
- [[05_method_cards/io/interrupt_io]]
- [[05_method_cards/io/dma]]
- [[05_method_cards/io/io_performance]]
- [[06_exam_training/closed_questions/io_filtri]]
- [[06_exam_training/open_questions/io_open_questions]]

| Query | File da aprire | Note |
|---|---|---|
| Input Output CPU periferiche canale comunicazione | [[05_method_cards/io/io_overview]], [[03_notes/io/01_intro_input_output]] | overview |
| common bus data bus control bus address bus collo bottiglia | [[05_method_cards/io/bus_system]], [[03_notes/io/02_bus_sistema]] | bus |
| Memory Mapped I/O registri mappati busy ready QTSPIM | [[05_method_cards/io/memory_mapped_io]], [[03_notes/io/03_memory_mapped_io]], [[04_exercises/io/01_memory_mapped_io]] | MMIO |
| Programmed I/O polling busy waiting periferica passiva | [[05_method_cards/io/programmed_io]], [[03_notes/io/04_programmed_io_polling]], [[04_exercises/io/03_polling_busy_waiting]] | polling |
| Interrupt Driven I/O acknowledge salvataggio contesto handler | [[05_method_cards/io/interrupt_io]], [[03_notes/io/05_interrupt_driven_io]], [[04_exercises/io/04_interrupt_sequence]] | interrupt |
| DMA Direct Memory Access controller registro indirizzo volume QTSPIM | [[05_method_cards/io/dma]], [[03_notes/io/06_dma]], [[04_exercises/io/05_dma_sequence]] | DMA |
| banda passante latenza confronto programmed interrupt DMA | [[05_method_cards/io/io_performance]], [[03_notes/io/07_prestazioni_io]], [[04_exercises/io/06_prestazioni_io]] | prestazioni |

## Esercitazione9-GestioneIO.pdf

Fonte primaria: `Esercitazione9-GestioneIO.pdf`. Affidabilita: alta.

Argomenti:

- gestione Input Output;
- SPIM I/O;
- Enable Mapped I/O;
- terminal device;
- Receiver;
- Transmitter;
- Receiver Control;
- Receiver Data;
- Transmitter Control;
- Transmitter Data;
- `0xffff0000`;
- `0xffff0004`;
- `0xffff0008`;
- `0xffff000c`;
- ready bit;
- interrupt enable bit;
- memory-mapped registers;
- keyboard ready bit;
- received byte;
- transmitted byte;
- busy wait;
- polling;
- `andi 0x1`;
- `lb Receiver Data`;
- `sb`;
- interrupt;
- Coprocessore 0;
- Status register;
- Cause register;
- EPC;
- interrupt mask;
- exception level;
- pending interrupt bits;
- `mfc0`;
- `mtc0`;
- `0x800`;
- `0x0800`;
- `0xFF00`;
- `0xFFFD`;
- `0xF7FF`;
- CPU usage I/O;
- Programmed I/O usage;
- interrupt overhead;
- DMA overhead;
- uso CPU percentuale.

File generati/aggiornati:

- [[03_notes/io/03_memory_mapped_io]]
- [[03_notes/io/08_spim_terminal_device]]
- [[03_notes/io/09_spim_receiver_registers]]
- [[03_notes/io/10_spim_transmitter_registers]]
- [[03_notes/io/11_interrupt_spim_coprocessor0]]
- [[04_exercises/io/07_spim_busy_wait_keyboard]]
- [[04_exercises/io/08_spim_interrupt_keyboard_setup]]
- [[04_exercises/io/09_spim_interrupt_handler_receiver]]
- [[04_exercises/io/10_cpu_usage_programmed_io]]
- [[04_exercises/io/11_cpu_usage_interrupt_io]]
- [[04_exercises/io/12_cpu_usage_dma]]
- [[04_exercises/io/13_dma_vs_programmed_io_ratio]]
- [[04_exercises/io/14_programmed_io_floppy_hard_disk]]
- [[05_method_cards/io/spim_terminal_registers]]
- [[05_method_cards/io/spim_busy_wait]]
- [[05_method_cards/io/spim_interrupts]]
- [[05_method_cards/io/io_cpu_usage_calculations]]

| Query | File da aprire | Note |
|---|---|---|
| SPIM terminal device Receiver Transmitter Enable Mapped I/O | [[03_notes/io/08_spim_terminal_device]], [[05_method_cards/io/spim_terminal_registers]] | terminal |
| registri SPIM 0xffff0000 0xffff0004 0xffff0008 0xffff000c | [[05_method_cards/io/spim_terminal_registers]], [[03_notes/io/09_spim_receiver_registers]], [[03_notes/io/10_spim_transmitter_registers]] | registri |
| busy wait SPIM Receiver Control andi 0x1 beqz | [[05_method_cards/io/spim_busy_wait]], [[04_exercises/io/07_spim_busy_wait_keyboard]] | ASM |
| interrupt SPIM receiver mfc0 mtc0 Status Cause 0x800 | [[05_method_cards/io/spim_interrupts]], [[03_notes/io/11_interrupt_spim_coprocessor0]], [[04_exercises/io/08_spim_interrupt_keyboard_setup]], [[04_exercises/io/09_spim_interrupt_handler_receiver]] | interrupt |
| calcoli uso CPU I/O 50% 0,3% 10^-11 floppy hard disk | [[05_method_cards/io/io_cpu_usage_calculations]], [[04_exercises/io/10_cpu_usage_programmed_io]], [[04_exercises/io/11_cpu_usage_interrupt_io]], [[04_exercises/io/12_cpu_usage_dma]], [[04_exercises/io/13_dma_vs_programmed_io_ratio]], [[04_exercises/io/14_programmed_io_floppy_hard_disk]] | calcoli |

## IO_DMA.pdf

Fonte primaria: `IO_DMA.pdf`. Affidabilita: alta per il modello concettuale DMA; il PDF e' basato su immagini.

Argomenti:

- DMA;
- Direct Memory Access;
- I/O DMA;
- periferica autonoma;
- busy wait;
- interrupt;
- banda passante;
- latenza;
- periferiche critiche;
- trasferimenti veloci;
- grandi quantita di dati;
- registri DMA;
- registro controllo periferica;
- registro dati periferica;
- registro indirizzo memoria;
- registro quantita dati;
- predisposizione trasferimento;
- attivazione trasferimento;
- bit attivazione DMA;
- trasferimento elementare;
- accesso alla memoria;
- aggiornamento puntatore;
- aggiornamento contatore;
- `Cont = 0`;
- interruzione finale;
- interrupt finale DMA;
- arbitraggio bus;
- accesso contemporaneo CPU periferica;
- bus control lines;
- tempo accesso bus;
- rapporto DMA programmed I/O.

File generati/aggiornati:

- [[03_notes/io/06_dma]]
- [[03_notes/io/12_dma_registri_periferica]]
- [[03_notes/io/13_dma_passi_trasferimento]]
- [[03_notes/io/14_dma_bus_arbitration]]
- [[03_notes/io/07_prestazioni_io]]
- [[04_exercises/io/15_dma_steps]]
- [[04_exercises/io/16_dma_registers]]
- [[04_exercises/io/13_dma_vs_programmed_io_ratio]]
- [[05_method_cards/io/dma]]
- [[05_method_cards/io/dma_steps]]
- [[05_method_cards/io/dma_registers]]
- [[05_method_cards/io/dma_bus_arbitration]]

| Query | File da aprire | Note |
|---|---|---|
| DMA Direct Memory Access periferica autonoma busy wait banda | [[05_method_cards/io/dma]], [[03_notes/io/06_dma]] | overview |
| registri DMA indirizzo memoria quantita dati controllo dati | [[05_method_cards/io/dma_registers]], [[03_notes/io/12_dma_registri_periferica]], [[04_exercises/io/16_dma_registers]] | registri |
| passi DMA predisposizione attivazione trasferimento elementare interrupt finale | [[05_method_cards/io/dma_steps]], [[03_notes/io/13_dma_passi_trasferimento]], [[04_exercises/io/15_dma_steps]] | passi |
| DMA arbitraggio bus CPU periferica accesso memoria fetch lw sw | [[05_method_cards/io/dma_bus_arbitration]], [[03_notes/io/14_dma_bus_arbitration]] | bus |
| prestazioni DMA latenza minima banda massima rapporto 8 * 10^-12 | [[03_notes/io/07_prestazioni_io]], [[05_method_cards/io/io_performance]], [[04_exercises/io/13_dma_vs_programmed_io_ratio]] | prestazioni |

## IOinterruptSel.pdf

Fonte primaria: `IOinterruptSel.pdf`. Affidabilita: alta per il modello concettuale; il PDF e' basato su immagini.

Argomenti:

- I/O interrupt;
- interruzioni;
- liberare CPU dal busy wait;
- sincronizzazione mondo esterno CPU;
- linea richiesta interruzione;
- interrupt request line;
- gestione interrupt;
- routine gestione interrupt;
- kernel;
- save;
- restore;
- identificazione periferica interrompente;
- ritorno dall'interrupt;
- `rfe`;
- passaggio automatico controllo;
- codice in esecuzione;
- una sola linea interrupt;
- wired OR;
- bit stato periferica;
- registro stato periferica;
- identificazione periferica;
- vettorizzazione;
- codice periferica;
- vettore delle interruzioni;
- base vettore interrupt;
- gestori interrupt;
- MIPS32 unico gestore;
- Cause register;
- Status register;
- pending interrupt bits;
- mascheramento;
- mascheramento globale;
- RMI;
- bit 8-15 Status register;
- interruzioni non mascherabili;
- banda passante interrupt;
- latenza interrupt.

File generati/aggiornati:

- [[03_notes/io/05_interrupt_driven_io]]
- [[03_notes/io/15_interrupt_flow]]
- [[03_notes/io/16_interrupt_single_line_identification]]
- [[03_notes/io/17_interrupt_vectorization]]
- [[03_notes/io/18_interrupt_masking]]
- [[03_notes/io/11_interrupt_spim_coprocessor0]]
- [[03_notes/io/07_prestazioni_io]]
- [[04_exercises/io/17_interrupt_flow]]
- [[04_exercises/io/18_interrupt_single_line_identification]]
- [[04_exercises/io/19_interrupt_vectorization]]
- [[04_exercises/io/20_interrupt_masking]]
- [[04_exercises/io/21_non_maskable_interrupts]]
- [[05_method_cards/io/interrupt_flow]]
- [[05_method_cards/io/interrupt_identification]]
- [[05_method_cards/io/interrupt_vectorization]]
- [[05_method_cards/io/interrupt_masking]]
- [[05_method_cards/io/io_performance]]

| Query | File da aprire | Note |
|---|---|---|
| gestione interrupt routine save restore rfe kernel | [[05_method_cards/io/interrupt_flow]], [[03_notes/io/15_interrupt_flow]], [[04_exercises/io/17_interrupt_flow]] | flusso |
| identificazione periferica una sola linea wired OR registri stato | [[05_method_cards/io/interrupt_identification]], [[03_notes/io/16_interrupt_single_line_identification]], [[04_exercises/io/18_interrupt_single_line_identification]] | identificazione |
| vettorizzazione vettore interruzioni codice periferica base vettore | [[05_method_cards/io/interrupt_vectorization]], [[03_notes/io/17_interrupt_vectorization]], [[04_exercises/io/19_interrupt_vectorization]] | vettore |
| mascheramento interrupt RMI bit 8-15 Status non mascherabili | [[05_method_cards/io/interrupt_masking]], [[03_notes/io/18_interrupt_masking]], [[04_exercises/io/20_interrupt_masking]], [[04_exercises/io/21_non_maskable_interrupts]] | maschere |
| prestazioni interrupt minore banda maggiore latenza overhead | [[03_notes/io/07_prestazioni_io]], [[05_method_cards/io/io_performance]] | prestazioni |

## IOmemContrPr.pdf

Fonte primaria: `IOmemContrPr.pdf`. Affidabilita: alta per modello concettuale; il PDF e' basato su immagini.

Argomenti:

- Input Output;
- mappatura in memoria;
- controllo di programma;
- bus di sistema;
- unico bus;
- bus dati;
- bus controllo;
- bus indirizzi;
- Memory Mapped I/O;
- memoria programmi utente;
- `0x7FFFFFFC`;
- spazio riservato sistema;
- registri periferica mappati in memoria;
- selezione periferica;
- circuito di selezione;
- indirizzo periferica;
- parte elettronica periferica;
- parte elettromeccanica periferica;
- interfaccia periferica;
- registro stato;
- registro dati;
- esempio stampante;
- PCSPIM periferiche;
- tastiera utente;
- console alfanumerica;
- Receiver;
- Transmitter;
- echo carattere;
- Receiver Control;
- Receiver Data;
- Transmitter Control;
- Transmitter Data;
- `0xFFFF0000`;
- `0xFFFF0004`;
- `0xFFFF0008`;
- `0xFFFF000C`;
- Ready bit;
- Interrupt Enable bit;
- ASCII;
- polling;
- busy wait;
- READY?;
- trasferimento;
- banda passante;
- latenza;
- trasferimenti multipli;
- ciclo interno;
- ciclo esterno;
- puntatore;
- contatore;
- criticita periferiche.

File generati/aggiornati:

- [[03_notes/io/02_bus_sistema]]
- [[03_notes/io/03_memory_mapped_io]]
- [[03_notes/io/19_periferiche_interfaccia]]
- [[03_notes/io/20_registri_interfaccia_periferica]]
- [[03_notes/io/21_esempio_stampante_polling]]
- [[03_notes/io/08_spim_terminal_device]]
- [[03_notes/io/09_spim_receiver_registers]]
- [[03_notes/io/10_spim_transmitter_registers]]
- [[03_notes/io/22_controllo_di_programma_busy_wait]]
- [[03_notes/io/23_trasferimenti_multipli_controllo_programma]]
- [[03_notes/io/24_criticita_periferiche]]
- [[04_exercises/io/22_memory_mapped_concetto]]
- [[04_exercises/io/23_peripheral_selection]]
- [[04_exercises/io/24_printer_polling_example]]
- [[04_exercises/io/25_transmitter_ready_loss]]
- [[04_exercises/io/26_multiple_transfer_programmed_io]]
- [[04_exercises/io/27_programmed_io_performance]]
- [[05_method_cards/io/memory_mapped_io_intro]]
- [[05_method_cards/io/peripheral_interface]]
- [[05_method_cards/io/spim_terminal_registers]]
- [[05_method_cards/io/programmed_io]]
- [[05_method_cards/io/programmed_io_multiple_transfer]]

| Query | File da aprire | Note |
|---|---|---|
| memory mapped mappatura memoria 0x7FFFFFFC periferiche | [[05_method_cards/io/memory_mapped_io_intro]], [[03_notes/io/03_memory_mapped_io]], [[04_exercises/io/22_memory_mapped_concetto]] | MMIO |
| interfaccia periferica registro stato registro dati stampante | [[05_method_cards/io/peripheral_interface]], [[03_notes/io/20_registri_interfaccia_periferica]], [[03_notes/io/21_esempio_stampante_polling]], [[04_exercises/io/24_printer_polling_example]] | interfaccia |
| selezione periferica bus indirizzi combinazione bit | [[04_exercises/io/23_peripheral_selection]], [[03_notes/io/19_periferiche_interfaccia]] | selezione |
| SPIM Receiver Transmitter 0xFFFF0000 0xFFFF0004 0xFFFF0008 0xFFFF000C | [[05_method_cards/io/spim_terminal_registers]], [[03_notes/io/08_spim_terminal_device]], [[03_notes/io/09_spim_receiver_registers]], [[03_notes/io/10_spim_transmitter_registers]] | SPIM |
| controllo programma busy wait READY periferica pronta | [[05_method_cards/io/programmed_io]], [[03_notes/io/22_controllo_di_programma_busy_wait]], [[04_exercises/io/27_programmed_io_performance]] | polling |
| trasferimenti multipli ciclo interno ciclo esterno puntatore contatore | [[05_method_cards/io/programmed_io_multiple_transfer]], [[03_notes/io/23_trasferimenti_multipli_controllo_programma]], [[04_exercises/io/26_multiple_transfer_programmed_io]] | multipli |
| criticita periferiche stampante hard disk dati persi interrupt DMA | [[03_notes/io/24_criticita_periferiche]] | criticita |

## Esercitazione10-Cache.pdf

Argomenti:

- gerarchie di memoria
- cache
- cache direct-mapped
- mappaggio diretto
- blocchi cache
- word
- indirizzi alla word
- indirizzi al byte
- indice cache
- modulo
- `indirizzo % numero_blocchi`
- tag
- index
- offset
- valid bit
- hit
- miss
- miss di primo caricamento
- conflict miss
- blocchi da 1 word
- blocchi da 2 word
- blocchi da 4 word
- MIPS
- 32 bit address
- KiB
- Kbyte vs KiB
- bit di tag
- bit di indice
- bit di offset
- dimensione cache in bit
- fully-associative
- LRU
- miss penalty
- hit probability
- miss probability
- CPI medio
- istruzioni/sec
- AMAT convenzione esercitazione

File generati/aggiornati:

- [[03_notes/memoria/05_cache_intro]]
- [[03_notes/memoria/06_cache_direct_mapped]]
- [[03_notes/memoria/07_cache_tag_index_offset]]
- [[03_notes/memoria/08_cache_hit_miss_simulation]]
- [[03_notes/memoria/09_cache_capacity_bits]]
- [[03_notes/memoria/10_cache_fully_associative_lru]]
- [[03_notes/memoria/11_cache_performance]]
- [[04_exercises/memoria/cache/01_direct_mapping_modulo]]
- [[04_exercises/memoria/cache/02_indirizzo_mappato_blocco]]
- [[04_exercises/memoria/cache/03_simulazione_cache_8_blocchi]]
- [[04_exercises/memoria/cache/04_tag_blocchi_2_word]]
- [[04_exercises/memoria/cache/05_bit_tag_index_word]]
- [[04_exercises/memoria/cache/06_hit_miss_blocchi_4_word]]
- [[04_exercises/memoria/cache/07_ciclo_10_volte]]
- [[04_exercises/memoria/cache/08_mips_cache_64kib_tag_bits]]
- [[04_exercises/memoria/cache/09_cache_size_with_tags]]
- [[04_exercises/memoria/cache/10_miss_penalty_average_cycles]]
- [[04_exercises/memoria/cache/11_instruction_rate_cache_miss]]
- [[04_exercises/memoria/cache/12_direct_vs_fully_associative_lru]]
- [[05_method_cards/memoria/cache_direct_mapped_mapping]]
- [[05_method_cards/memoria/cache_tag_index_offset]]
- [[05_method_cards/memoria/cache_hit_miss_simulation]]
- [[05_method_cards/memoria/cache_fully_associative_lru]]
- [[05_method_cards/memoria/cache_size_bits]]
- [[05_method_cards/memoria/cache_performance]]

## GerarchieDiMemorieCache_1.pdf

Argomenti:

- gerarchie di memoria
- memoria interna CPU
- registri
- memoria centrale
- memoria secondaria
- cache
- principio di localita
- localita temporale
- localita spaziale
- blocco
- linea
- hit
- miss
- hit rate
- miss rate
- hit time
- miss time
- direct mapped
- fully associative
- set associative
- direct mapping
- tag
- index
- offset
- valid bit
- contenuto linea cache
- gestione hit miss
- 2-word direct mapped cache
- svantaggi set associative

File generati/aggiornati:

- [[03_notes/memoria/12_gerarchie_memoria]]
- [[03_notes/memoria/13_principio_localita]]
- [[03_notes/memoria/14_definizioni_cache_teoria]]
- [[03_notes/memoria/15_mapping_cache_teoria]]
- [[03_notes/memoria/16_linea_cache_valid_dirty]]
- [[03_notes/memoria/17_gestione_hit_miss_cache]]
- [[03_notes/memoria/21_dimensione_blocchi_miss_penalty]]
- [[05_method_cards/memoria/cache_overview]]
- [[05_method_cards/memoria/cache_tag_index_offset]]
- [[05_method_cards/memoria/cache_direct_mapped_mapping]]

## GerarchieDiMemorieCache_2.pdf

Argomenti:

- gestione della cache
- 4 decisioni cache
- tecnica indirizzamento
- algoritmo sostituzione
- strategia aggiornamento
- conflict miss
- capacity miss
- Random
- LRU
- FIFO
- LFU
- MRU
- timestamp
- contatore globale
- contatore locale
- set associative LRU
- gestione miss lettura
- stallo CPU
- accesso scrittura cache
- incoerenza
- write-through
- write-back
- write buffer
- dirty bit
- write miss
- write allocate
- no-write allocate
- miss penalty
- dimensione blocco

File generati/aggiornati:

- [[03_notes/memoria/18_politiche_sostituzione_cache]]
- [[03_notes/memoria/19_lru_fifo_lfu_mru]]
- [[03_notes/memoria/20_accesso_scrittura_cache]]
- [[03_notes/memoria/21_dimensione_blocchi_miss_penalty]]
- [[04_exercises/memoria/cache/15_politiche_sostituzione]]
- [[04_exercises/memoria/cache/16_lru_trace]]
- [[04_exercises/memoria/cache/17_write_policies]]
- [[04_exercises/memoria/cache/18_miss_penalty_block_size]]
- [[05_method_cards/memoria/cache_replacement_policies]]
- [[05_method_cards/memoria/cache_lru]]
- [[05_method_cards/memoria/cache_write_policies]]
- [[05_method_cards/memoria/cache_block_size_miss_penalty]]

## Lezione7-IO-Interrupt-2025.pdf

Argomenti:

- Input Output
- I/O
- periferiche
- interrupt
- DMA
- tecniche gestione ingresso uscita
- bus di sistema
- bus comune
- bus dati
- bus controllo
- bus indirizzi
- dispositivi eterogenei
- velocita trasferimento
- latenze
- sincronizzazione
- modalita interazione
- interfacce standardizzate
- controllore periferica
- driver
- registri dati
- buffer
- registri stato
- periferiche mappate in memoria
- memory mapped I/O
- identificatore unico periferica
- indirizzo unico periferica
- programmi utente sistema operativo
- `lw`
- `sw`
- passi I/O
- Programmed I/O
- controllo di programma
- periferica passiva
- ready bit
- busy waiting
- Interrupt Driven I/O
- evento asincrono
- interrupt request
- interrupt acknowledge
- salvataggio contesto
- procedura risposta interrupt
- Direct Memory Access
- periferica autonoma accesso memoria
- registro indirizzo memoria
- registro quantita dati
- interrupt completamento DMA
- banda passante
- latenza
- prestazioni Programmed I/O
- prestazioni Interrupt I/O
- prestazioni DMA
- SPIM

File generati/aggiornati:

- [[03_notes/io/01_intro_input_output]]
- [[03_notes/io/02_bus_sistema]]
- [[03_notes/io/03_memory_mapped_io]]
- [[03_notes/io/05_interrupt_driven_io]]
- [[03_notes/io/06_dma]]
- [[03_notes/io/07_prestazioni_io]]
- [[03_notes/io/19_periferiche_interfaccia]]
- [[03_notes/io/20_registri_interfaccia_periferica]]
- [[03_notes/io/22_controllo_di_programma_busy_wait]]
- [[03_notes/io/25_passi_io_semplificati]]
- [[04_exercises/io/28_io_overview_2025]]
- [[04_exercises/io/29_bus_system_2025]]
- [[04_exercises/io/30_programmed_interrupt_dma_comparison]]
- [[04_exercises/io/31_performance_comparison_2025]]
- [[05_method_cards/io/io_techniques_summary]]
- [[05_method_cards/io/io_performance]]
- [[05_method_cards/io/dma]]
- [[05_method_cards/io/interrupt_io]]

## Mega question bank - immagini e PDF

Argomenti:

- domande note Mega
- foto esami
- trascrizioni immagini
- codifica istruzioni MIPS
- decodifica binario MIPS
- decodifica esadecimale MIPS
- R-type
- I-type
- `sub`
- `ori`
- `sw`
- opzioni a scelta multipla
- evidenze domanda fonte
- frequenze domande PDF

File generati/aggiornati:

- [[06_exam_training/mega_question_bank/mega_asset_inventory_detailed]]
- [[06_exam_training/mega_question_bank/mega_question_evidence_map]]
- [[06_exam_training/mega_question_bank/mega_image_transcriptions]]
- [[06_exam_training/flashcards/mega_real_confirmed]]
- [[05_method_cards/isa/encode_decode_i_type]]
- [[05_method_cards/isa/encode_decode_r_type]]
- [[03_notes/isa/04_load_store]]
