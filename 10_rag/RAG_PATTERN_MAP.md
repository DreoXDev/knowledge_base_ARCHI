# RAG pattern map

## Sistemi numerici

### Pattern: definizione rapida

Usa:

- [[02_notes/sistemi_numerici/01_bit_configurazioni]]
- [[02_notes/sistemi_numerici/02_sistemi_posizionali]]
- [[02_notes/sistemi_numerici/03_basi_dec_bin_oct_hex]]

Query tipiche:

- "perche i computer usano il binario"
- "cosa e' un sistema posizionale"
- "differenza valore rappresentazione"
- "MSB LSB"
- "word halfword doubleword"

### Pattern: esercizio di conversione

Usa:

- [[02_notes/sistemi_numerici/04_conversioni_tra_basi]]
- [[05_method_cards/conversione_base_r_a_decimale]]
- [[05_method_cards/conversione_decimale_a_base_r]]
- [[05_method_cards/conversione_bin_hex_oct]]

Query tipiche:

- "conversione base 10 a base 2"
- "conversione base r a decimale"
- "conversione binario esadecimale"
- "conversione ottale binario"
- "conversione ottale esadecimale"

### Pattern: limiti di rappresentazione

Usa:

- [[02_notes/sistemi_numerici/05_overflow_rappresentabilita]]
- [[02_notes/sistemi_numerici/06_prefissi_binari_kilo_mega_giga]]
- [[05_method_cards/rappresentabilita_overflow]]

Query tipiche:

- "numero configurazioni k bit"
- "overflow rappresentabilita"
- "massimo unsigned n bit"
- "kilo mega giga binario"

### Pattern: preparazione esame

Usa:

- [[03_closed_questions/filters/filtro_sistemi_numerici]]
- [[04_open_questions/sistemi_numerici_open_questions]]

Query tipiche:

- "quiz sistemi numerici"
- "domande aperte sistemi numerici"
- "risposta breve overflow"

## Numeri con segno

### Pattern: scelta della rappresentazione

Usa:

- [[02_notes/02_sistemi_numerici/03_numeri_con_segno]]
- [[02_notes/02_sistemi_numerici/04_modulo_e_segno]]
- [[02_notes/02_sistemi_numerici/05_complemento_a_1]]
- [[02_notes/02_sistemi_numerici/06_complemento_a_2]]
- [[02_notes/02_sistemi_numerici/09_eccesso_128]]

Query tipiche:

- "rappresentare numero negativo"
- "modulo e segno"
- "complemento a 1"
- "complemento a 2"
- "eccesso 128"

### Pattern: esercizio CA2

Usa:

- [[10_method_cards/sistemi_numerici/MC_rappresentare_numero_in_CA2]]
- [[10_method_cards/sistemi_numerici/MC_convertire_CA2_a_decimale]]
- [[10_method_cards/sistemi_numerici/MC_overflow_CA2]]
- [[10_method_cards/sistemi_numerici/MC_estensione_del_segno]]

Query tipiche:

- "CA2 a decimale"
- "rappresentare -7 in CA2"
- "overflow CA2"
- "carry finale CA2"
- "estensione del segno"

### Pattern: operazioni e shift

Usa:

- [[02_notes/02_sistemi_numerici/02_operazioni_binarie]]
- [[02_notes/02_sistemi_numerici/07_overflow_e_rappresentabilita]]
- [[02_notes/02_sistemi_numerici/08_shift]]
- [[10_method_cards/sistemi_numerici/MC_somma_binaria]]
- [[10_method_cards/sistemi_numerici/MC_sottrazione_binaria]]

Query tipiche:

- "somma binaria"
- "sottrazione binaria"
- "shift aritmetico"
- "left shift moltiplicazione per 2"
- "right shift divisione per 2"

## Numeri reali e caratteri

| Pattern domanda | File da consultare | Note |
|---|---|---|
| "virgola fissa" | [[02_teoria/virgola_fissa]] | teoria + trade-off |
| "converti numero frazionario" | [[03_method_cards/MC_virgola_fissa_conversioni]] | base 10 <-> base 2 |
| "virgola mobile" | [[02_teoria/virgola_mobile]] | mantissa, esponente, segno |
| "IEEE 754" | [[02_teoria/ieee_754]], [[03_method_cards/MC_virgola_mobile_ieee754_decode]] | single precision |
| "mantissa esponente segno" | [[02_teoria/virgola_mobile]] | definizioni |
| "bit nascosto" | [[02_teoria/ieee_754#Bit nascosto]] | normalizzazione |
| "eccesso 127" | [[02_teoria/ieee_754#Esponente in eccesso 127]] | esponente IEEE |
| "perdita precisione" | [[02_teoria/ieee_754#Perdita di precisione]] | interi oltre 2^24 |
| "ASCII Unicode" | [[02_teoria/codifica_caratteri]], [[03_method_cards/MC_ascii_unicode]] | rappresentazione caratteri |
| "UTF-8" | [[02_teoria/codifica_caratteri#utf-8]] | codifica Unicode compatta |

## Esercitazione 1 - codifica numeri e testo

| Pattern domanda | File da consultare |
|---|---|
| "convertire da base X a base Y" | [[10_rag/method_cards/conversioni_basi]] |
| "somma esadecimale" | [[10_rag/method_cards/conversioni_basi]] |
| "modulo e segno" | [[03_notes/02_numeri_con_segno/modulo_segno]] |
| "complemento a 2" | [[10_rag/method_cards/complemento_a_2]] |
| "confronto MS CA2" | [[03_notes/02_numeri_con_segno/confronto_ms_ca2]] |
| "overflow" | [[10_rag/method_cards/overflow_ca2]] |
| "eccesso 128" | [[10_rag/method_cards/eccesso_128]] |
| "ASCII", "codifica caratteri", "stringa" | [[10_rag/method_cards/ascii]] |
| "virgola fissa" | [[10_rag/method_cards/virgola_fissa]] |
| "IEEE 754", "floating point", "singola precisione" | [[10_rag/method_cards/ieee754_32bit]] |

## Pattern: codifica istruzione R-type

Quando la domanda chiede di tradurre una istruzione assembly MIPS come `add`, `sub`, `slt` in binario/esadecimale:

1. usare [[03_method_cards/isa/encode_r_type_instruction]];
2. ricavare `op`, `funct`, `rs`, `rt`, `rd`, `shamt`;
3. ricordare che assembly usa ordine `rd, rs, rt`, mentre il binario usa `rs, rt, rd`;
4. convertire i 32 bit in esadecimale a gruppi di 4.

## Pattern: decodifica istruzione R-type

Quando la domanda fornisce un codice hex tipo `0x0232502A`:

1. convertire ogni cifra hex in 4 bit;
2. spezzare secondo `op rs rt rd shamt funct`;
3. usare `funct` per identificare l'operazione;
4. scrivere l'assembly.

File principale: [[03_method_cards/isa/decode_r_type_instruction]]

## Pattern: teoria ISA

| Pattern domanda | File da consultare |
|---|---|
| "RISC CISC" | [[02_notes/isa/03_risc_cisc_mips]] |
| "registri MIPS" | [[03_method_cards/isa/mips_registers_quick_reference]] |
| "assembly machine code" | [[02_notes/isa/06_assembly_vs_machine_code]] |
| "CPU registri memoria ALU" | [[02_notes/isa/02_cpu_registri_memoria]] |
| "formato R-type" | [[02_notes/isa/05_r_type_encoding]] |

## Pattern: codifica istruzione I-type

Trigger:

- "codifica addi"
- "codifica lw"
- "codifica sw"
- "traduci in binario"
- "traduci in esadecimale"
- "I-type"

Aprire:

1. [[05_method_cards/isa/encode_decode_i_type]]
2. [[03_notes/isa/02_istruzioni_i_type]]
3. [[04_exercises/isa/02_i_type_load_store]]

## Pattern: esercizio load/store con offset

Trigger:

- "lw"
- "sw"
- "offset"
- "registro base"
- "3 word piu avanti"
- "variabili consecutive"

Aprire:

1. [[03_notes/isa/04_load_store]]
2. [[03_notes/isa/03_memoria_indirizzamento]]
3. [[04_exercises/isa/02_i_type_load_store]]

## Pattern: calcolo offset branch

Trigger:

- "branch offset"
- "bne"
- "beq"
- "PC-relative"
- "calcola offset"
- "if else MIPS"
- "label Exit"
- "label ELSE"

Aprire:

1. [[05_method_cards/isa/branch_offset]]
2. [[03_notes/isa/06_branch_pc_relative]]
3. [[04_exercises/isa/03_jump_branch_if_else]]

## Pattern: calcolo indirizzo jump J-type

Trigger:

- "J-type"
- "jump"
- "j EXIT"
- "pseudodirect"
- "jump word address"
- "campo address"

Aprire:

1. [[05_method_cards/isa/jump_address]]
2. [[03_notes/isa/05_j_type_jump]]
3. [[04_exercises/isa/03_jump_branch_if_else]]

## Pattern: modalita di indirizzamento

Trigger:

- "addressing modes"
- "modalita di indirizzamento"
- "immediate addressing"
- "register addressing"
- "base addressing"
- "PC-relative"
- "pseudodirect"

Aprire:

1. [[05_method_cards/isa/addressing_modes]]
2. [[03_notes/isa/07_addressing_modes]]

## Pattern: decodifica istruzione macchina MIPS

Trigger:

- "data la sequenza binaria"
- "codice esadecimale"
- "a quale istruzione corrisponde"
- "decodifica MIPS"
- "opcode"
- "funct"

Aprire:

1. [[05_method_cards/isa/decode_machine_instruction]]
2. [[04_exercises/isa/04_codifica_decodifica_istruzioni]]
3. [[05_method_cards/isa/encode_decode_r_type]]
4. [[05_method_cards/isa/encode_decode_i_type]]

## Pattern: istruzioni native senza pseudoistruzioni

Trigger:

- "istruzione nativa"
- "non usare move"
- "non usare li"
- "azzerare registro"
- "copiare registro"
- "pseudoistruzione"

Aprire:

1. [[05_method_cards/isa/native_vs_pseudo]]
2. [[04_exercises/isa/06_load_store_native_loop]]

## Pattern: jump piu lontano / campo target

Trigger:

- "campo target"
- "jump"
- "salto incondizionato"
- "piu lontana cella"
- "J-type"

Aprire:

1. [[05_method_cards/isa/jump_address]]
2. [[04_exercises/isa/05_jump_branch_esercizi]]

## Pattern: branch piu lontano / beq / bne

Trigger:

- "beq"
- "bne"
- "salta 12 istruzioni"
- "offset branch"
- "piu lontana cella con branch"

Aprire:

1. [[05_method_cards/isa/branch_offset]]
2. [[04_exercises/isa/05_jump_branch_esercizi]]

## Pattern: traccia registri MIPS

Trigger:

- "valore dei registri"
- "dopo l'esecuzione"
- "add sub registri"
- "traccia il codice"

Aprire:

1. [[05_method_cards/asm/trace_register_values]]
2. [[04_exercises/asm/01_registri_operazioni_r_type]]
3. [[03_notes/asm/01_registri_mips_simbolici]]

## Pattern: lw la label

Trigger:

- "lw label"
- "la label"
- "indirizzo label"
- "contenuto label"
- "data segment"
- "numeri .word"

Aprire:

1. [[05_method_cards/asm/lw_la_labels]]
2. [[03_notes/asm/02_data_text_labels]]
3. [[04_exercises/asm/02_labels_lw_la]]

## Pattern: ciclo su array word

Trigger:

- "ciclo array"
- "raddoppiare valori"
- "somma array"
- "word successive"
- "incrementare puntatore"
- "offset 4"

Aprire:

1. [[05_method_cards/asm/array_loop]]
2. [[03_notes/asm/03_cicli_array_mips]]
3. [[04_exercises/asm/03_cicli_array]]

## Pattern: if then else assembly

Trigger:

- "if then else"
- "primo valore positivo negativo zero"
- "then else fine"
- "bgt blt"
- "salvare risultato"

Aprire:

1. [[03_notes/asm/04_if_then_else_mips]]
2. [[04_exercises/asm/04_if_then_else]]

## Pattern: procedure MIPS stack

Trigger:

- "procedura foglia"
- "procedure annidate"
- "jal"
- "jr $ra"
- "$ra"
- "$sp"
- "stack"
- "salvare return address"

Aprire:

1. [[05_method_cards/asm/procedure_stack]]
2. [[03_notes/asm/05_procedure_stack_jal_jr]]
3. [[04_exercises/asm/05_procedure]]

## Pattern: catena programmativa

Trigger:

- "compiler assembler linker loader"
- "catena programmativa"
- "compilatore assemblatore linker loader"
- "file oggetto"
- "file eseguibile"
- "loader"

Aprire:

1. [[05_method_cards/asm/toolchain]]
2. [[03_notes/asm/08_toolchain_compiler_assembler_linker_loader]]
3. [[04_exercises/asm/11_catena_programmativa]]

## Pattern: assembler due passi tabella simboli

Trigger:

- "assembler a due passi"
- "tabella dei simboli"
- "riferimenti in avanti"
- "etichette"
- "riferimenti esterni"
- "global local label"

Aprire:

1. [[05_method_cards/asm/symbol_table_two_pass]]
2. [[03_notes/asm/09_assembler_due_passi_tabella_simboli]]

## Pattern: pseudoistruzioni

Trigger:

- "pseudoistruzione"
- "li"
- "move"
- "istruzione non nativa"
- "tradotta dall'assembler"
- "lui ori"

Aprire:

1. [[05_method_cards/isa/native_vs_pseudo]]
2. [[03_notes/asm/12_costanti_lui_ori_pseudo_li]]
3. [[05_method_cards/asm/load_32bit_constant]]

## Pattern: costante 32 bit

Trigger:

- "caricare costante 32 bit"
- "lui"
- "ori"
- "load upper immediate"
- "4000000"
- "0x003D0900"

Aprire:

1. [[05_method_cards/asm/load_32bit_constant]]
2. [[03_notes/asm/12_costanti_lui_ori_pseudo_li]]

## Pattern: direttive assembler

Trigger:

- ".data"
- ".text"
- ".word"
- ".byte"
- ".globl"
- "direttive assembler"
- "segmento dati"
- "segmento text"

Aprire:

1. [[03_notes/asm/02_data_text_labels]]
2. [[03_notes/asm/10_layout_memoria_mips]]

## Pattern: procedura MIPS base

Trigger:

- "procedura"
- "jal"
- "jr $ra"
- "return address"
- "$ra"
- "passaggio parametri"
- "$a0"
- "$v0"

Aprire:

1. [[05_method_cards/asm/procedure_call_conventions]]
2. [[03_notes/asm/05_procedure_stack_jal_jr]]
3. [[03_notes/asm/13_passaggio_parametri_procedure]]
4. [[04_exercises/asm/07_procedura_somma]]

## Pattern: syscall MIPS

Trigger:

- "syscall"
- "print_int"
- "print_string"
- "read_int"
- "read_string"
- "exit"
- "codice syscall"
- "$v0 codice"
- "$a0 parametro"

Aprire:

1. [[05_method_cards/asm/syscall]]
2. [[03_notes/asm/14_syscall_mips]]
3. [[04_exercises/asm/08_syscall_print]]

## Pattern: lunghezza stringa ASM

Trigger:

- "lunghezza stringa"
- "stringa termina con \\0"
- ".asciiz"
- "lb"
- "scorrere stringa"
- "calcola_dim_stringa"

Aprire:

1. [[05_method_cards/asm/string_length]]
2. [[03_notes/asm/15_stringhe_asm]]
3. [[04_exercises/asm/09_lunghezza_stringa]]

## Pattern: registri t s caller callee saved

Trigger:

- "$t"
- "$s"
- "caller saved"
- "callee saved"
- "registri salvati"
- "saved temporaries"
- "temporary registers"

Aprire:

1. [[05_method_cards/asm/caller_callee_saved]]
2. [[03_notes/asm/16_convenzioni_t_s_registers]]
3. [[03_notes/asm/01_registri_mips_simbolici]]

## Pattern: stack frame procedure

Trigger:

- "stack frame"
- "$sp"
- "$fp"
- "frame pointer"
- "allocare stack"
- "liberare stack"
- "saved registers"
- "variabili locali"

Aprire:

1. [[05_method_cards/asm/stack_frame]]
2. [[03_notes/asm/17_stack_frame_sp_fp]]
3. [[03_notes/asm/18_prologo_epilogo_procedura]]

## Pattern: procedura non foglia

Trigger:

- "procedura non foglia"
- "procedure innestate"
- "procedura chiama procedura"
- "salvare $ra"
- "jal sovrascrive $ra"

Aprire:

1. [[05_method_cards/asm/non_leaf_procedure]]
2. [[03_notes/asm/05_procedure_stack_jal_jr]]
3. [[04_exercises/asm/10_min_array_procedure_stack]]

## Pattern: esercizio min array procedure

Trigger:

- "min_array"
- "min2numeri"
- "minimo array"
- "procedura minimo"
- "array minimo stack"
- "frame 24 byte"
- "frame 40 byte"

Aprire:

1. [[04_exercises/asm/10_min_array_procedure_stack]]
2. [[05_method_cards/asm/non_leaf_procedure]]
3. [[05_method_cards/asm/stack_frame]]

## Pattern: rete combinatoria vs sequenziale

Trigger:

- "rete combinatoria"
- "rete sequenziale"
- "dipende dagli ingressi"
- "memoria"
- "stato precedente"

Aprire:

1. [[05_method_cards/circuiti/combinatoria_vs_sequenziale]]
2. [[03_notes/circuiti/02_combinatorie_vs_sequenziali]]

## Pattern: porte logiche

Trigger:

- "AND"
- "OR"
- "NOT"
- "NAND"
- "NOR"
- "XOR"
- "porta universale"
- "tabella di verita"

Aprire:

1. [[05_method_cards/circuiti/porte_logiche]]
2. [[03_notes/circuiti/03_porte_logiche]]
3. [[03_notes/circuiti/04_porte_n_ingressi_universalita]]

## Pattern: decoder

Trigger:

- "decoder"
- "2^n uscite"
- "uscita attiva"
- "one hot"
- "Out_"

Aprire:

1. [[05_method_cards/circuiti/decoder]]
2. [[03_notes/circuiti/05_decoder]]
3. [[04_exercises/circuiti/02_decoder]]

## Pattern: multiplexer

Trigger:

- "multiplexer"
- "mux"
- "selettore"
- "2-to-1"
- "4-to-1"
- "quale funzione implementa"

Aprire:

1. [[05_method_cards/circuiti/multiplexer]]
2. [[03_notes/circuiti/06_multiplexer]]
3. [[04_exercises/circuiti/03_multiplexer_funzioni]]

## Pattern: somma di prodotti PLA

Trigger:

- "somma di prodotti"
- "prodotto di somme"
- "PLA"
- "minterm"
- "tabella di verita"

Aprire:

1. [[05_method_cards/circuiti/somma_prodotti]]
2. [[03_notes/circuiti/07_logiche_due_livelli_pla]]
3. [[04_exercises/circuiti/04_somma_prodotti_pla]]

## Pattern: bus array elementi logici

Trigger:

- "bus"
- "array di elementi logici"
- "32 bit"
- "mux a 32 bit"

Aprire:

1. [[05_method_cards/circuiti/bus_array_logici]]
2. [[03_notes/circuiti/08_array_elementi_logici_bus]]

## Pattern: ALU definizione generale

Trigger:

- "ALU"
- "Arithmetic Logic Unit"
- "operazioni aritmetico logiche"
- "parte del processore"
- "circuiti combinatori"

Aprire:

1. [[05_method_cards/circuiti/alu_overview]]
2. [[03_notes/circuiti/09_alu_intro]]

## Pattern: full-adder

Trigger:

- "full adder"
- "CarryIn"
- "CarryOut"
- "Sum"
- "R-in"
- "R-out"
- "formula carry"

Aprire:

1. [[05_method_cards/circuiti/full_adder]]
2. [[03_notes/circuiti/12_full_adder]]
3. [[04_exercises/circuiti/05_full_adder]]

## Pattern: sottrazione CA2 ALU

Trigger:

- "sottrazione ALU"
- "a-b"
- "b negato"
- "Binvert"
- "Bnegate"
- "CarryIn = 1"
- "CA2"

Aprire:

1. [[05_method_cards/circuiti/subtraction_ca2_alu]]
2. [[03_notes/circuiti/14_sottrazione_ca2_alu]]
3. [[04_exercises/circuiti/06_sottrazione_ca2_alu]]

## Pattern: ripple carry

Trigger:

- "ripple carry"
- "ALU 32 bit"
- "CarryOut bit successivo"
- "connessione ALU a 1 bit"

Aprire:

1. [[05_method_cards/circuiti/ripple_carry]]
2. [[03_notes/circuiti/16_alu_32bit_ripple_carry]]

## Pattern: NOR ALU De Morgan

Trigger:

- "NOR ALU"
- "De Morgan"
- "Ainvert"
- "Binvert"
- "NOT a AND NOT b"

Aprire:

1. [[03_notes/circuiti/15_nor_de_morgan_alu]]
2. [[05_method_cards/circuiti/alu_control]]

## Pattern: SLT BEQ ALU

Trigger:

- "SLT"
- "set on less than"
- "BEQ"
- "BNE"
- "Zero"
- "Less"
- "a-b minore di zero"

Aprire:

1. [[05_method_cards/circuiti/slt_beq]]
2. [[03_notes/circuiti/17_slt_alu]]
3. [[03_notes/circuiti/18_beq_zero_alu]]
4. [[04_exercises/circuiti/07_slt_beq_alu]]

## Pattern: controllo ALU

Trigger:

- "Operation"
- "Ainvert"
- "Binvert"
- "Bnegate"
- "Less"
- "controllo ALU"
- "segnali ALU"

Aprire:

1. [[05_method_cards/circuiti/alu_control]]
2. [[03_notes/circuiti/20_controllo_alu]]
3. [[04_exercises/circuiti/08_alu_control_table]]

## Pattern: circuiti sequenziali

Trigger:

- "circuiti sequenziali"
- "stato"
- "elementi di memoria"
- "stato corrente"
- "stato successivo"
- "combinatori vs sequenziali"

Aprire:

1. [[05_method_cards/circuiti/sequential_vs_combinational]]
2. [[03_notes/circuiti/02_combinatorie_vs_sequenziali]]
3. [[03_notes/circuiti/21_circuiti_sequenziali_famiglie]]

## Pattern: clock

Trigger:

- "clock"
- "periodo"
- "frequenza"
- "F = 1/T"
- "rising edge"
- "falling edge"
- "fronte di salita"
- "fronte di discesa"

Aprire:

1. [[05_method_cards/circuiti/clock]]
2. [[03_notes/circuiti/22_clock]]

## Pattern: SR latch

Trigger:

- "SR latch"
- "S-R latch"
- "Set Reset"
- "combinazione di riposo"
- "S=R=0"
- "S=1 R=1"
- "Q Qbar"
- "NOR concatenate"

Aprire:

1. [[05_method_cards/circuiti/sr_latch]]
2. [[03_notes/circuiti/23_sr_latch]]
3. [[04_exercises/circuiti/09_sr_latch_table]]

## Pattern: D latch flip flop

Trigger:

- "D latch"
- "D flip-flop"
- "master slave"
- "falling triggered"
- "edge triggered"
- "clock asserted"
- "clock deasserted"

Aprire:

1. [[05_method_cards/circuiti/d_latch_flip_flop]]
2. [[03_notes/circuiti/24_latch_clock_d_latch]]
3. [[03_notes/circuiti/26_d_flip_flop]]
4. [[04_exercises/circuiti/11_d_latch_flip_flop]]

## Pattern: setup hold time

Trigger:

- "setup time"
- "hold time"
- "periodo del ciclo di clock"
- "stabile prima"
- "stabile dopo"
- "ritardo circuito combinatorio"

Aprire:

1. [[05_method_cards/circuiti/setup_hold]]
2. [[03_notes/circuiti/25_setup_hold_time]]
3. [[04_exercises/circuiti/10_clock_period_setup_hold]]

## Pattern: register file

Trigger:

- "register file"
- "registri CPU"
- "D flip-flop"
- "decoder scrittura"
- "mux lettura"
- "Write"
- "RegWrite"
- "datapath"

Aprire:

1. [[05_method_cards/circuiti/register_file]]
2. [[03_notes/circuiti/28_register_file]]
3. [[03_notes/circuiti/27_registri]]
4. [[04_exercises/circuiti/12_register_file]]

## Pattern: funzione logica da circuito

Trigger:

- "quale funzione logica e' implementata"
- "funzione da circuito"
- "riconoscere circuito"
- "porte logiche circuito"

Aprire:

1. [[05_method_cards/circuiti/read_logic_circuit]]
2. [[04_exercises/circuiti/13_riconoscere_funzione_da_circuito]]
3. [[03_notes/circuiti/03_porte_logiche]]

## Pattern: sequenza output circuito

Trigger:

- "sequenza di valori in uscita"
- "tabella di input circuito"
- "calcolare output circuito"
- "M = ["

Aprire:

1. [[05_method_cards/circuiti/output_sequence_from_circuit]]
2. [[04_exercises/circuiti/14_sequenza_output_da_circuito]]

## Pattern: tabella di verita somma prodotti

Trigger:

- "tabella di verita"
- "somma di prodotti"
- "OR di AND"
- "minterm"
- "funzione corrispondente all'uscita"

Aprire:

1. [[05_method_cards/circuiti/truth_table_to_sop]]
2. [[04_exercises/circuiti/15_tabella_verita_somma_prodotti]]
3. [[03_notes/circuiti/07_logiche_due_livelli_pla]]

## Pattern: display 7 segmenti

Trigger:

- "display a 7 segmenti"
- "segmenti verticali"
- "segmenti orizzontali"
- "a d g not input"
- "b c e f input"

Aprire:

1. [[05_method_cards/circuiti/display_7_segmenti]]
2. [[04_exercises/circuiti/16_display_7_segmenti]]

## Pattern: universalita NAND

Trigger:

- "universalita NAND"
- "NOT con NAND"
- "AND con NAND"
- "OR con NAND"
- "solo porte NAND"
- "NAND(x,x)"

Aprire:

1. [[04_exercises/circuiti/17_universalita_nand]]
2. [[03_notes/circuiti/29_algebra_booleana_nand]]
3. [[05_method_cards/circuiti/porte_logiche]]

## Pattern: errori libro reti combinatorie

Trigger:

- "errore libro"
- "B-10"
- "B-11"
- "B-12"
- "formula multiplexer"
- "De Morgan libro"
- "D deve essere somma di prodotti"

Aprire:

1. [[03_notes/circuiti/30_errori_noti_libro_reti_combinatorie]]
2. [[03_notes/circuiti/06_multiplexer]]
3. [[03_notes/circuiti/07_logiche_due_livelli_pla]]

## Pattern: dimensione memoria indirizzi

Trigger:

- "altezza memoria"
- "bit indirizzo"
- "4096 Kbit"
- "parola 4 byte"
- "capacita memoria"
- "indirizzi di parola"

Aprire:

1. [[05_method_cards/memoria/memory_size_address_bits]]
2. [[03_notes/memoria/01_ram_dimensioni_indirizzi]]
3. [[03_notes/memoria/02_capacita_memoria]]
4. [[04_exercises/memoria/01_ram_altezza_indirizzo]]
5. [[04_exercises/memoria/02_capacita_da_indirizzi]]

## Pattern: SRAM DRAM

Trigger:

- "SRAM"
- "DRAM"
- "refresh"
- "tempo d'accesso"
- "5-10 volte"
- "1%-2%"

Aprire:

1. [[05_method_cards/memoria/sram_dram]]
2. [[03_notes/memoria/03_sram_dram]]
3. [[04_exercises/memoria/03_sram_dram_crocette]]

## Pattern: register file read write

Trigger:

- "register file"
- "Read Register number"
- "Read Data 1"
- "Read Data 2"
- "WriteData"
- "Write = 0"
- "Write = 1"

Aprire:

1. [[05_method_cards/circuiti/register_file_read_write]]
2. [[03_notes/circuiti/28_register_file]]
3. [[04_exercises/circuiti/18_register_file_read_write]]

## Pattern: clock frequenza periodo

Trigger:

- "clock"
- "frequenza"
- "periodo"
- "Hertz"
- "MHz"
- "0,02 microsecondi"
- "10 nsec"
- "f = 1/T"

Aprire:

1. [[05_method_cards/circuiti/clock_frequency]]
2. [[03_notes/circuiti/22_clock]]
3. [[04_exercises/circuiti/19_clock_frequency]]

## Pattern: FSM metodo generale

Trigger:

- "FSM"
- "macchina a stati finiti"
- "next-state"
- "output function"
- "stati input output"
- "costruire FSM"

Aprire:

1. [[05_method_cards/circuiti/fsm_from_description]]
2. [[05_method_cards/circuiti/fsm_next_state_boolean]]
3. [[03_notes/circuiti/31_fsm_intro_operativa]]

## Pattern: FSM coin locker

Trigger:

- "coin locker"
- "armadietto a moneta"
- "Locked"
- "Unlocked"
- "Coin"
- "Push"

Aprire:

1. [[04_exercises/circuiti/20_fsm_coin_locker]]
2. [[05_method_cards/circuiti/fsm_from_description]]

## Pattern: FSM ascensore

Trigger:

- "ascensore"
- "piano 0"
- "piano 1"
- "chiamata piano"
- "p*not(ch0)"
- "not(p)*ch1"

Aprire:

1. [[04_exercises/circuiti/21_fsm_ascensore_due_piani]]
2. [[05_method_cards/circuiti/fsm_next_state_boolean]]

## Pattern: FSM motore

Trigger:

- "motore elettrico"
- "A accendi"
- "S spegni"
- "S prevale"
- "next(state,A,S)"

Aprire:

1. [[04_exercises/circuiti/23_fsm_motore_accendi_spegni]]
2. [[05_method_cards/circuiti/fsm_next_state_boolean]]

## Pattern: FSM cassaforte

Trigger:

- "cassaforte"
- "combinazione"
- "2 6 5"
- "q0 q1 q2 q3"

Aprire:

1. [[04_exercises/circuiti/24_fsm_cassaforte_combinazione]]
2. [[05_method_cards/circuiti/fsm_from_description]]

## Pattern: FSM lampadine

Trigger:

- "lampadine"
- "LampS"
- "LampC"
- "LampD"
- "100 010 001"
- "110 011 101"
- "6 stati ammissibili"

Aprire:

1. [[04_exercises/circuiti/25_fsm_lampadine_sequenza]]
2. [[05_method_cards/circuiti/fsm_from_description]]

## Pattern: SR latch tabella casi

Trigger:

- "SR latch"
- "S-R latch"
- "Old_Q"
- "Qbar"
- "Q'"
- "S=0 R=0"
- "S=0 R=1"
- "S=1 R=0"
- "S=1 R=1"

Aprire:

1. [[05_method_cards/circuiti/sr_latch]]
2. [[04_exercises/circuiti/09_sr_latch_table]]
3. [[03_notes/circuiti/23_sr_latch]]

## Pattern: SR latch configurazione proibita

Trigger:

- "configurazione proibita"
- "configurazione non valida"
- "S=1 R=1"
- "Q=0 Qbar=0"
- "Q=0 Q'=0"
- "complementarieta"
- "violando l'assunzione di complementarieta"

Aprire:

1. [[05_method_cards/circuiti/sr_latch_stability]]
2. [[03_notes/circuiti/32_sr_latch_dinamica_stabilizzazione]]
3. [[04_exercises/circuiti/26_sr_latch_casi_animati]]

## Pattern: SR latch dinamica stabilita

Trigger:

- "stabile"
- "retroazione"
- "sequenza animazione"
- "propagazione"
- "il circuito continuerebbe a produrre lo stesso output"
- "NOR concatenate"

Aprire:

1. [[03_notes/circuiti/32_sr_latch_dinamica_stabilizzazione]]
2. [[05_method_cards/circuiti/sr_latch_stability]]
3. [[04_exercises/circuiti/26_sr_latch_casi_animati]]

## Pattern: datapath generale

Trigger:

- "datapath"
- "control unit"
- "processore MIPS"
- "functional units"
- "datapath and control"

Aprire:

1. [[03_notes/datapath/01_intro_datapath_control]]
2. [[03_notes/datapath/02_subset_mips_implementato]]
3. [[05_method_cards/datapath/instruction_flow]]

## Pattern: instruction fetch PC

Trigger:

- "instruction fetch"
- "PC"
- "PC+4"
- "instruction memory"
- "program counter"
- "prossima istruzione"

Aprire:

1. [[03_notes/datapath/05_instruction_fetch_pc]]
2. [[04_exercises/datapath/01_instruction_fetch]]

## Pattern: R-type datapath

Trigger:

- "R-type"
- "R-format"
- "add sub and or slt datapath"
- "RegDst=1"
- "ALUOp=10"

Aprire:

1. [[03_notes/datapath/07_r_type_datapath]]
2. [[04_exercises/datapath/02_r_type_flow]]
3. [[05_method_cards/datapath/control_signals_single_cycle]]

## Pattern: lw sw datapath

Trigger:

- "lw datapath"
- "sw datapath"
- "load word"
- "store word"
- "MemtoReg"
- "ALUSrc=1"
- "sign extend offset"

Aprire:

1. [[03_notes/datapath/08_lw_sw_datapath]]
2. [[04_exercises/datapath/03_lw_sw_flow]]
3. [[05_method_cards/datapath/control_signals_single_cycle]]

## Pattern: beq branch datapath

Trigger:

- "beq"
- "branch target"
- "Branch AND Zero"
- "PCSrc"
- "shift left 2"
- "branch taken"
- "branch not taken"

Aprire:

1. [[03_notes/datapath/09_branch_beq_datapath]]
2. [[05_method_cards/datapath/branch_target]]
3. [[04_exercises/datapath/04_beq_flow]]

## Pattern: jump datapath

Trigger:

- "jump"
- "j instruction"
- "jump address"
- "instruction[25:0]"
- "PC+4[31:28]"
- "concatenate 00"

Aprire:

1. [[03_notes/datapath/10_jump_datapath]]

## Pattern: mux datapath

Trigger:

- "RegDst"
- "ALUSrc"
- "MemtoReg"
- "PCSrc"
- "multiplexer datapath"
- "mux"

Aprire:

1. [[05_method_cards/datapath/muxes]]
2. [[03_notes/datapath/11_mux_datapath]]

## Pattern: control signals single cycle

Trigger:

- "segnali controllo"
- "control signals"
- "RegWrite"
- "MemRead"
- "MemWrite"
- "ALUOp"
- "tabella controllo"
- "single-cycle control"

Aprire:

1. [[05_method_cards/datapath/control_signals_single_cycle]]
2. [[03_notes/datapath/12_single_cycle_control_signals]]
3. [[04_exercises/datapath/05_control_signals_table]]

## Pattern: single cycle vs multicycle

Trigger:

- "single-cycle"
- "single clock cycle"
- "multicycle"
- "CPI"
- "clock cycle lungo"
- "riuso risorse"

Aprire:

1. [[03_notes/datapath/14_single_cycle_vs_multicycle]]
2. [[04_exercises/datapath/06_single_vs_multicycle]]
3. [[05_method_cards/datapath/multicycle_overview]]

## Pattern: multicycle datapath

Trigger:

- "IR"
- "MDR"
- "ALUOut"
- "PCWrite"
- "PCWriteCond"
- "IorD"
- "IRWrite"
- "PCSource"
- "FSM controllo"

Aprire:

1. [[03_notes/datapath/15_multicycle_datapath]]
2. [[03_notes/datapath/16_multicycle_control_fsm]]
3. [[04_exercises/datapath/07_multicycle_steps]]
4. [[05_method_cards/datapath/multicycle_overview]]

## Pattern: lezione 4 datapath base

Trigger:

- "Lezione4 Datapath"
- "datapath concetti base"
- "realizzare un datapath"
- "fetch decode execute"
- "set di istruzioni da implementare"

Aprire:

1. [[03_notes/datapath/18_fetch_decode_execute]]
2. [[05_method_cards/datapath/build_datapath_steps]]
3. [[03_notes/datapath/19_lezione4_mappa_visuale_datapath]]

## Pattern: fetch decode execute

Trigger:

- "fetch"
- "decode"
- "execute"
- "Instruction Register"
- "opcode"
- "funct code"
- "PC incrementato di 4"

Aprire:

1. [[03_notes/datapath/18_fetch_decode_execute]]
2. [[04_exercises/datapath/08_componenti_fetch_decode_execute]]
3. [[03_notes/datapath/05_instruction_fetch_pc]]

## Pattern: componenti fetch

Trigger:

- "cosa serve per implementare il fetch"
- "instruction memory PC adder"
- "calcolo PC+4"
- "Program Counter"

Aprire:

1. [[03_notes/datapath/05_instruction_fetch_pc]]
2. [[04_exercises/datapath/01_instruction_fetch]]

## Pattern: execute R type lezione 4

Trigger:

- "Execute R-Type"
- "register file ALU"
- "RegWrite"
- "ALU operation"
- "R-Type datapath"

Aprire:

1. [[03_notes/datapath/07_r_type_datapath]]
2. [[04_exercises/datapath/02_r_type_flow]]

## Pattern: execute load store lezione 4

Trigger:

- "Execute load store"
- "data memory sign extend"
- "MemRead MemWrite"
- "lw sw datapath"

Aprire:

1. [[03_notes/datapath/08_lw_sw_datapath]]
2. [[04_exercises/datapath/03_lw_sw_flow]]

## Pattern: execute beq lezione 4

Trigger:

- "Execute beq"
- "branch target"
- "Shift left 2"
- "Zero"
- "PC+4 from instruction datapath"

Aprire:

1. [[03_notes/datapath/09_branch_beq_datapath]]
2. [[04_exercises/datapath/04_beq_flow]]
3. [[05_method_cards/datapath/branch_target]]

## Pattern: single cycle multi ciclo lezione 4

Trigger:

- "singolo ciclo"
- "multi-ciclo"
- "spreco di tempo"
- "istruzione piu' lunga"
- "numero di cicli diverso"

Aprire:

1. [[03_notes/datapath/14_single_cycle_vs_multicycle]]
2. [[05_method_cards/datapath/multicycle_overview]]

## Pattern: datapath multi-ciclo overview

Trigger:

- "datapath multi-ciclo"
- "multi-cycle datapath"
- "registri aggiuntivi"
- "riuso unita funzionali"
- "meno replicazione"
- "ciclo piu' corto"

Aprire:

1. [[03_notes/datapath/15_multicycle_datapath]]
2. [[03_notes/datapath/14_single_cycle_vs_multicycle]]
3. [[05_method_cards/datapath/multicycle_overview]]

## Pattern: registri intermedi multi-ciclo

Trigger:

- "IR"
- "Instruction Register"
- "MDR"
- "Memory Data Register"
- "A B ALUOut"
- "registri intermedi"

Aprire:

1. [[03_notes/datapath/15_multicycle_datapath]]
2. [[05_method_cards/datapath/multicycle_overview]]

## Pattern: passi istruzioni multi-ciclo

Trigger:

- "passi multi-ciclo"
- "IR <- M[PC]"
- "PC <- PC+4"
- "ALUOut <- A op B"
- "Reg[IR[20:16]] <- MDR"
- "quanti passi lw"

Aprire:

1. [[05_method_cards/datapath/multicycle_steps]]
2. [[03_notes/datapath/20_multicycle_passi_istruzioni]]
3. [[04_exercises/datapath/09_multicycle_instruction_steps_by_type]]

## Pattern: fetch decode multi-ciclo

Trigger:

- "fetch multi-ciclo"
- "decode register fetch"
- "ALUOut <- PC +"
- "branch target precomputato"
- "IRWrite"

Aprire:

1. [[03_notes/datapath/21_multicycle_fetch_decode]]
2. [[05_method_cards/datapath/multicycle_steps]]

## Pattern: segnali controllo multi-ciclo

Trigger:

- "segnali controllo multi-ciclo"
- "IorD"
- "IRWrite"
- "PCWrite"
- "PCWriteCond"
- "ALUSrcA"
- "ALUSrcB"
- "PCSource"

Aprire:

1. [[05_method_cards/datapath/multicycle_control_signals]]
2. [[03_notes/datapath/23_multicycle_control_signals_1bit]]
3. [[03_notes/datapath/24_multicycle_control_signals_2bit]]
4. [[04_exercises/datapath/10_multicycle_control_signals]]

## Pattern: FSM controllo multi-ciclo

Trigger:

- "FSM controllo"
- "control unit FSM"
- "state register"
- "PLA"
- "next-state"
- "output"
- "controllo a due livelli"

Aprire:

1. [[05_method_cards/datapath/multicycle_fsm]]
2. [[03_notes/datapath/16_multicycle_control_fsm]]
3. [[04_exercises/datapath/11_multicycle_fsm_control]]

## Pattern: jump multi-ciclo

Trigger:

- "jump multi-ciclo"
- "PCSource=10"
- "PC <- {PC[31:28]"
- "IR[25:0] << 2"

Aprire:

1. [[03_notes/datapath/25_multicycle_jump]]
2. [[05_method_cards/datapath/multicycle_steps]]

## Pattern: eccezioni vs interruzioni

Trigger:

- "eccezione"
- "interruzione"
- "sincrona"
- "asincrona"
- "evento interno"
- "evento esterno"
- "I/O"

Aprire:

1. [[05_method_cards/datapath/exceptions_interrupts]]
2. [[03_notes/datapath/26_eccezioni_interruzioni_intro]]
3. [[04_exercises/datapath/12_eccezioni_vs_interruzioni]]

## Pattern: gestione eccezione MIPS

Trigger:

- "EPC"
- "Cause"
- "handler"
- "0x80000180"
- "EPC <- PC - 4"
- "gestione eccezione MIPS"

Aprire:

1. [[05_method_cards/datapath/mips_exception_handling]]
2. [[03_notes/datapath/29_eccezioni_mips]]
3. [[03_notes/datapath/17_exceptions_datapath]]
4. [[04_exercises/datapath/13_mips_exception_steps]]

## Pattern: datapath eccezioni

Trigger:

- "EPCWrite"
- "CauseWrite"
- "IntCause"
- "PCSource=11"
- "istruzione non valida"
- "overflow datapath"

Aprire:

1. [[03_notes/datapath/17_exceptions_datapath]]
2. [[05_method_cards/datapath/mips_exception_handling]]

## Pattern: coprocessore 0 eccezioni

Trigger:

- "coprocessore 0"
- "CP0"
- "mfc0"
- "mtc0"
- "BadVAddr"
- "Status"
- "registro Cause"
- "registro EPC"

Aprire:

1. [[05_method_cards/datapath/coprocessor0_registers]]
2. [[03_notes/datapath/30_coprocessore0_registri]]
3. [[03_notes/datapath/31_registro_cause_status_badaddr]]
4. [[04_exercises/datapath/16_coprocessore0_registers]]

## Pattern: codici Cause MIPS

Trigger:

- "AdEL"
- "AdES"
- "RI"
- "Ov"
- "exception code"
- "Cause 0x00000030"

Aprire:

1. [[03_notes/datapath/32_tabella_eccezioni_mips]]
2. [[05_method_cards/datapath/exception_register_values]]

## Pattern: esercizio overflow eccezione

Trigger:

- "0x7fffffff"
- "Arithmetic overflow"
- "EPC 0x00400030"
- "Cause 0x00000030"
- "PC 0x80000180"

Aprire:

1. [[03_notes/datapath/33_esempio_overflow_eccezione]]
2. [[04_exercises/datapath/14_overflow_exception_example]]
3. [[05_method_cards/datapath/exception_register_values]]

## Pattern: BadVAddr accesso non allineato

Trigger:

- "BadVAddr"
- "lw $t2, 3($t0)"
- "0x10010003"
- "accesso non allineato"
- "AdEL"

Aprire:

1. [[03_notes/datapath/34_accesso_memoria_badaddr]]
2. [[04_exercises/datapath/15_badaddr_memory_exception]]
3. [[05_method_cards/datapath/exception_register_values]]

## Pattern: Input Output generale

Trigger:

- "Input Output"
- "I/O"
- "periferiche"
- "canale di comunicazione"
- "CPU periferiche"

Aprire:

1. [[05_method_cards/io/io_overview]]
2. [[03_notes/io/01_intro_input_output]]

## Pattern: bus di sistema I/O

Trigger:

- "common bus"
- "bus di sistema"
- "data bus"
- "control bus"
- "address bus"
- "collo di bottiglia bus"

Aprire:

1. [[05_method_cards/io/bus_system]]
2. [[03_notes/io/02_bus_sistema]]

## Pattern: Memory Mapped I/O

Trigger:

- "Memory Mapped I/O"
- "I/O mappato in memoria"
- "registri mappati"
- "registro di stato"
- "registro dati"
- "busy ready"
- "QTSPIM I/O"
- "lw sw periferica"

Aprire:

1. [[05_method_cards/io/memory_mapped_io]]
2. [[03_notes/io/03_memory_mapped_io]]
3. [[04_exercises/io/01_memory_mapped_io]]

## Pattern: Programmed I/O polling

Trigger:

- "Programmed I/O"
- "I/O gestito da programma"
- "polling"
- "busy waiting"
- "CPU interroga registro stato"
- "periferica passiva"

Aprire:

1. [[05_method_cards/io/programmed_io]]
2. [[03_notes/io/04_programmed_io_polling]]
3. [[04_exercises/io/03_polling_busy_waiting]]

## Pattern: Interrupt Driven I/O

Trigger:

- "Interrupt Driven I/O"
- "I/O ad interrupt"
- "interrupt acknowledge"
- "salvataggio contesto"
- "gestore eccezioni"
- "handler interrupt"

Aprire:

1. [[05_method_cards/io/interrupt_io]]
2. [[03_notes/io/05_interrupt_driven_io]]
3. [[04_exercises/io/04_interrupt_sequence]]

## Pattern: DMA

Trigger:

- "DMA"
- "Direct Memory Access"
- "controller DMA"
- "trasferimento diretto memoria"
- "registro indirizzo memoria"
- "volume dati"
- "interrupt completamento"
- "QTSPIM non supporta DMA"

Aprire:

1. [[05_method_cards/io/dma]]
2. [[03_notes/io/06_dma]]
3. [[04_exercises/io/05_dma_sequence]]

## Pattern: prestazioni I/O

Trigger:

- "banda passante"
- "latenza I/O"
- "confronto programmed interrupt DMA"
- "prestazioni input output"
- "massima banda"
- "busy waiting latenza"

Aprire:

1. [[05_method_cards/io/io_performance]]
2. [[03_notes/io/07_prestazioni_io]]
3. [[04_exercises/io/06_prestazioni_io]]

## Pattern: SPIM terminal device

Trigger:

- "SPIM terminal device"
- "Receiver"
- "Transmitter"
- "Enable Mapped I/O"
- "terminal device"
- "eco carattere"

Aprire:

1. [[03_notes/io/08_spim_terminal_device]]
2. [[05_method_cards/io/spim_terminal_registers]]

## Pattern: registri memory mapped SPIM

Trigger:

- "0xffff0000"
- "0xffff0004"
- "0xffff0008"
- "0xffff000c"
- "Receiver Control"
- "Receiver Data"
- "Transmitter Control"
- "Transmitter Data"

Aprire:

1. [[05_method_cards/io/spim_terminal_registers]]
2. [[03_notes/io/09_spim_receiver_registers]]
3. [[03_notes/io/10_spim_transmitter_registers]]

## Pattern: busy wait tastiera SPIM

Trigger:

- "BusyWaitRead"
- "busy wait SPIM"
- "Receiver Control"
- "andi 0x1"
- "beqz"
- "lb 0xffff0004"
- "leggere carattere tastiera"

Aprire:

1. [[05_method_cards/io/spim_busy_wait]]
2. [[04_exercises/io/07_spim_busy_wait_keyboard]]

## Pattern: interrupt SPIM receiver

Trigger:

- "interrupt da tastiera"
- "interrupt receiver"
- "mfc0"
- "mtc0"
- "Status register"
- "Cause register"
- "0x800"
- "0x0800"
- "Receiver interrupt enable"

Aprire:

1. [[05_method_cards/io/spim_interrupts]]
2. [[03_notes/io/11_interrupt_spim_coprocessor0]]
3. [[04_exercises/io/08_spim_interrupt_keyboard_setup]]
4. [[04_exercises/io/09_spim_interrupt_handler_receiver]]

## Pattern: calcoli uso CPU I/O

Trigger:

- "percentuale CPU I/O"
- "frazione processore"
- "cicli per byte"
- "cicli per interrupt"
- "DMA al secondo"
- "rapporto DMA programmed"
- "50%"
- "0,3%"
- "10^-11"

Aprire:

1. [[05_method_cards/io/io_cpu_usage_calculations]]
2. [[04_exercises/io/10_cpu_usage_programmed_io]]
3. [[04_exercises/io/11_cpu_usage_interrupt_io]]
4. [[04_exercises/io/12_cpu_usage_dma]]
5. [[04_exercises/io/13_dma_vs_programmed_io_ratio]]
6. [[04_exercises/io/14_programmed_io_floppy_hard_disk]]

## Pattern: DMA generale

Trigger:

- "DMA"
- "Direct Memory Access"
- "periferica autonoma"
- "trasferimento diretto memoria"
- "evitare busy wait"
- "banda passante massima"

Aprire:

1. [[05_method_cards/io/dma]]
2. [[03_notes/io/06_dma]]

## Pattern: registri DMA

Trigger:

- "registri DMA"
- "registro indirizzo memoria"
- "registro quantita dati"
- "registro controllo periferica"
- "registro dati periferica"
- "mappati in memoria"

Aprire:

1. [[05_method_cards/io/dma_registers]]
2. [[03_notes/io/12_dma_registri_periferica]]
3. [[04_exercises/io/16_dma_registers]]

## Pattern: passi DMA

Trigger:

- "passi DMA"
- "predisposizione"
- "attivazione"
- "trasferimento elementare"
- "interruzione finale"
- "Cont = 0"
- "puntatore memoria"
- "contatore dati"

Aprire:

1. [[05_method_cards/io/dma_steps]]
2. [[03_notes/io/13_dma_passi_trasferimento]]
3. [[04_exercises/io/15_dma_steps]]

## Pattern: DMA arbitraggio bus

Trigger:

- "arbitraggio bus"
- "DMA accesso memoria"
- "CPU e periferica accesso memoria"
- "fetch istruzione DMA"
- "lw DMA"
- "ottenere accesso al bus"

Aprire:

1. [[05_method_cards/io/dma_bus_arbitration]]
2. [[03_notes/io/14_dma_bus_arbitration]]

## Pattern: prestazioni DMA

Trigger:

- "latenza minima DMA"
- "banda passante massima DMA"
- "tempo accesso bus"
- "DMA vs interrupt"
- "DMA vs busy wait"
- "rapporto DMA programmed"
- "8 * 10^-12"

Aprire:

1. [[03_notes/io/07_prestazioni_io]]
2. [[05_method_cards/io/io_performance]]

## Pattern: cache direct mapped modulo

Trigger:

- "cache direct-mapped"
- "mappaggio diretto"
- "indirizzo %"
- "blocco 13"
- "32 blocchi"
- "indirizzi mappati"

Aprire:

1. [[05_method_cards/memoria/cache_direct_mapped_mapping]]
2. [[03_notes/memoria/06_cache_direct_mapped]]
3. [[04_exercises/memoria/cache/01_direct_mapping_modulo]]
4. [[04_exercises/memoria/cache/02_indirizzo_mappato_blocco]]

## Pattern: cache tag index offset

Trigger:

- "TAG"
- "INDEX"
- "OFFSET"
- "bit tag"
- "bit indice"
- "bit offset"
- "indirizzi al byte"
- "blocchi da 4 word"
- "MIPS cache"

Aprire:

1. [[05_method_cards/memoria/cache_tag_index_offset]]
2. [[03_notes/memoria/07_cache_tag_index_offset]]
3. [[04_exercises/memoria/cache/04_tag_blocchi_2_word]]
4. [[04_exercises/memoria/cache/05_bit_tag_index_word]]
5. [[04_exercises/memoria/cache/08_mips_cache_64kib_tag_bits]]

## Pattern: cache hit miss simulation

Trigger:

- "sequenza hit miss"
- "cache inizialmente vuota"
- "valid bit"
- "come cambia contenuto cache"
- "M H M"
- "22 26 22 26"
- "miss e hit"

Aprire:

1. [[05_method_cards/memoria/cache_hit_miss_simulation]]
2. [[03_notes/memoria/08_cache_hit_miss_simulation]]
3. [[04_exercises/memoria/cache/03_simulazione_cache_8_blocchi]]
4. [[04_exercises/memoria/cache/06_hit_miss_blocchi_4_word]]
5. [[04_exercises/memoria/cache/07_ciclo_10_volte]]

## Pattern: cache dimensione bit

Trigger:

- "dimensione cache"
- "quanti bit necessari"
- "tag valid bit"
- "147 Kibit"
- "16 KiB"
- "validita"

Aprire:

1. [[05_method_cards/memoria/cache_size_bits]]
2. [[03_notes/memoria/09_cache_capacity_bits]]
3. [[04_exercises/memoria/cache/09_cache_size_with_tags]]

## Pattern: fully associative LRU

Trigger:

- "fully associative"
- "fully-associative"
- "LRU"
- "direct mapped vs fully associative"
- "Least Recently Used"
- "508 1016 510"

Aprire:

1. [[05_method_cards/memoria/cache_fully_associative_lru]]
2. [[03_notes/memoria/10_cache_fully_associative_lru]]
3. [[04_exercises/memoria/cache/12_direct_vs_fully_associative_lru]]

## Pattern: cache performance

Trigger:

- "hit probability"
- "miss probability"
- "miss penalty"
- "cicli medi"
- "CPI medio"
- "istruzioni/sec"
- "7,5 cicli"
- "200 milioni istr/sec"

Aprire:

1. [[05_method_cards/memoria/cache_performance]]
2. [[03_notes/memoria/11_cache_performance]]
3. [[04_exercises/memoria/cache/10_miss_penalty_average_cycles]]
4. [[04_exercises/memoria/cache/11_instruction_rate_cache_miss]]

## Pattern: gerarchie memoria

Trigger:

- "gerarchia memoria"
- "livelli memoria"
- "registri cache memoria centrale secondaria"
- "costo velocita capacita memoria"

Aprire:

1. [[03_notes/memoria/12_gerarchie_memoria]]
2. [[05_method_cards/memoria/cache_overview]]

## Pattern: principio localita

Trigger:

- "localita temporale"
- "localita spaziale"
- "principio di localita"
- "perche funziona la cache"

Aprire:

1. [[03_notes/memoria/13_principio_localita]]
2. [[03_notes/memoria/05_cache_intro]]

## Pattern: definizioni cache teoria

Trigger:

- "hit"
- "miss"
- "hit rate"
- "miss rate"
- "hit time"
- "miss time"
- "blocco linea"

Aprire:

1. [[03_notes/memoria/14_definizioni_cache_teoria]]
2. [[05_method_cards/memoria/cache_overview]]

## Pattern: associative cache

Trigger:

- "fully associative"
- "set associative"
- "N-way"
- "comparatori"
- "multiplexer"
- "svantaggi set associative"

Aprire:

1. [[03_notes/memoria/15_mapping_cache_teoria]]
2. [[03_notes/memoria/18_politiche_sostituzione_cache]]

## Pattern: replacement policy

Trigger:

- "politiche sostituzione"
- "Random"
- "LRU"
- "FIFO"
- "LFU"
- "MRU"
- "capacity miss"
- "conflict miss"

Aprire:

1. [[05_method_cards/memoria/cache_replacement_policies]]
2. [[03_notes/memoria/18_politiche_sostituzione_cache]]
3. [[03_notes/memoria/19_lru_fifo_lfu_mru]]

## Pattern: LRU teoria

Trigger:

- "Least Recently Used"
- "LRU"
- "timestamp"
- "contatore globale"
- "contatore locale"
- "meno recentemente usato"

Aprire:

1. [[05_method_cards/memoria/cache_lru]]
2. [[03_notes/memoria/19_lru_fifo_lfu_mru]]
3. [[04_exercises/memoria/cache/16_lru_trace]]

## Pattern: scrittura cache

Trigger:

- "write-through"
- "write-back"
- "write buffer"
- "dirty bit"
- "write miss"
- "write allocate"
- "no-write allocate"
- "strategia aggiornamento"

Aprire:

1. [[05_method_cards/memoria/cache_write_policies]]
2. [[03_notes/memoria/20_accesso_scrittura_cache]]
3. [[04_exercises/memoria/cache/17_write_policies]]

## Pattern: block size miss penalty

Trigger:

- "dimensione blocco"
- "miss penalty"
- "prima parola"
- "trasferimento resto blocco"
- "blocchi grandi cache"
- "localita spaziale miss penalty"

Aprire:

1. [[03_notes/memoria/21_dimensione_blocchi_miss_penalty]]
2. [[05_method_cards/memoria/cache_block_size_miss_penalty]]
3. [[04_exercises/memoria/cache/18_miss_penalty_block_size]]

## Pattern: I/O overview 2025

Trigger:

- "Lezione7 I/O"
- "Input Output 2025"
- "tecniche gestione ingresso uscita"
- "periferiche interrupt DMA"
- "dispositivi eterogenei"

Aprire:

1. [[03_notes/io/01_intro_input_output]]
2. [[04_exercises/io/28_io_overview_2025]]
3. [[05_method_cards/io/io_techniques_summary]]

## Pattern: bus sistema I/O 2025

Trigger:

- "bus comune"
- "bus di sistema"
- "bus dati"
- "bus controllo"
- "bus indirizzi"
- "canale condiviso"
- "vantaggi bus sistema"

Aprire:

1. [[03_notes/io/02_bus_sistema]]
2. [[04_exercises/io/29_bus_system_2025]]

## Pattern: periferiche mappate in memoria 2025

Trigger:

- "periferiche mappate in memoria"
- "registri mappati in memoria"
- "identificatore unico"
- "indirizzo unico periferica"
- "programma utente SO"
- "lw sw periferica"

Aprire:

1. [[03_notes/io/03_memory_mapped_io]]
2. [[04_exercises/io/22_memory_mapped_concetto]]

## Pattern: confronto tecniche I/O

Trigger:

- "Programmed I/O Interrupt DMA"
- "confronta tecniche I/O"
- "I/O gestito da programma"
- "I/O guidato da interrupt"
- "Direct Memory Access"
- "periferica passiva autonoma"

Aprire:

1. [[04_exercises/io/30_programmed_interrupt_dma_comparison]]
2. [[05_method_cards/io/io_techniques_summary]]
3. [[03_notes/io/22_controllo_di_programma_busy_wait]]
4. [[03_notes/io/05_interrupt_driven_io]]
5. [[03_notes/io/06_dma]]

## Pattern: prestazioni I/O ufficiale

Trigger:

- "banda passante"
- "latenza"
- "Programmed I/O banda alta latenza minima"
- "Interrupt I/O banda minore latenza maggiore"
- "DMA banda massima latenza minima"

Aprire:

1. [[03_notes/io/07_prestazioni_io]]
2. [[04_exercises/io/31_performance_comparison_2025]]
3. [[05_method_cards/io/io_performance]]

## Pattern: Memory Mapped I/O base

Trigger:

- "memory mapped"
- "mappatura in memoria"
- "registri periferica in memoria"
- "0x7FFFFFFC"
- "spazio riservato sistema"
- "periferiche mappate"

Aprire:

1. [[05_method_cards/io/memory_mapped_io_intro]]
2. [[03_notes/io/03_memory_mapped_io]]
3. [[04_exercises/io/22_memory_mapped_concetto]]

## Pattern: interfaccia periferica

Trigger:

- "registro di stato"
- "registro dati"
- "interfaccia periferica"
- "periferica pronta"
- "stampante registro stato"

Aprire:

1. [[05_method_cards/io/peripheral_interface]]
2. [[03_notes/io/20_registri_interfaccia_periferica]]
3. [[03_notes/io/21_esempio_stampante_polling]]

## Pattern: selezione periferica

Trigger:

- "selezione periferica"
- "bus indirizzi"
- "indirizzo periferica"
- "combinazione di bit"
- "selezione = 1"

Aprire:

1. [[04_exercises/io/23_peripheral_selection]]
2. [[03_notes/io/19_periferiche_interfaccia]]

## Pattern: SPIM registri terminal device

Trigger:

- "Receiver Control"
- "Receiver Data"
- "Transmitter Control"
- "Transmitter Data"
- "0xFFFF0000"
- "0xFFFF0004"
- "0xFFFF0008"
- "0xFFFF000C"
- "Mapped I/O"

Aprire:

1. [[05_method_cards/io/spim_terminal_registers]]
2. [[03_notes/io/08_spim_terminal_device]]
3. [[03_notes/io/09_spim_receiver_registers]]
4. [[03_notes/io/10_spim_transmitter_registers]]

## Pattern: controllo di programma busy wait

Trigger:

- "controllo di programma"
- "polling"
- "busy wait"
- "READY?"
- "periferica pronta"
- "ciclo ready"
- "trasferimento"

Aprire:

1. [[05_method_cards/io/programmed_io]]
2. [[03_notes/io/22_controllo_di_programma_busy_wait]]
3. [[04_exercises/io/27_programmed_io_performance]]

## Pattern: trasferimenti multipli programmed I/O

Trigger:

- "trasferimenti multipli"
- "molti dati"
- "ciclo interno"
- "ciclo esterno"
- "contatore"
- "puntatore"
- "1 KB"

Aprire:

1. [[05_method_cards/io/programmed_io_multiple_transfer]]
2. [[03_notes/io/23_trasferimenti_multipli_controllo_programma]]
3. [[04_exercises/io/26_multiple_transfer_programmed_io]]

## Pattern: criticita periferiche

Trigger:

- "criticita periferiche"
- "periferica critica"
- "stampante non critica"
- "hard disk dati persi"
- "sovrascritti"
- "urgenza trasferimento"

Aprire:

1. [[03_notes/io/24_criticita_periferiche]]
3. [[04_exercises/io/13_dma_vs_programmed_io_ratio]]

## Pattern: interrupt flusso gestione

Trigger:

- "gestione interrupt"
- "routine di gestione interrupt"
- "save restore"
- "ritorno dall'interrupt"
- "rfe"
- "kernel"
- "passaggio automatico"

Aprire:

1. [[05_method_cards/io/interrupt_flow]]
2. [[03_notes/io/15_interrupt_flow]]
3. [[04_exercises/io/17_interrupt_flow]]

## Pattern: identificazione periferica interrupt

Trigger:

- "identificazione periferica"
- "periferica interrompente"
- "una sola linea interrupt"
- "wired OR"
- "bit di stato periferica"
- "registro di stato di ogni periferica"

Aprire:

1. [[05_method_cards/io/interrupt_identification]]
2. [[03_notes/io/16_interrupt_single_line_identification]]
3. [[04_exercises/io/18_interrupt_single_line_identification]]

## Pattern: interrupt vettorizzazione

Trigger:

- "vettorizzazione"
- "vettore delle interruzioni"
- "codice periferica"
- "base del vettore"
- "base_vettore + codice_periferica"
- "gestori interrupt"

Aprire:

1. [[05_method_cards/io/interrupt_vectorization]]
2. [[03_notes/io/17_interrupt_vectorization]]
3. [[04_exercises/io/19_interrupt_vectorization]]

## Pattern: interrupt mascheramento

Trigger:

- "mascheramento"
- "interrupt mascherabili"
- "interrupt non mascherabili"
- "RMI"
- "bit 8 15 Status"
- "Cause register OR"
- "mascheramento globale"

Aprire:

1. [[05_method_cards/io/interrupt_masking]]
2. [[03_notes/io/18_interrupt_masking]]
3. [[04_exercises/io/20_interrupt_masking]]
4. [[04_exercises/io/21_non_maskable_interrupts]]

## Pattern: prestazioni interrupt

Trigger:

- "banda passante interrupt"
- "latenza interrupt"
- "overhead interrupt"
- "minore banda passante"
- "maggiore latenza"
- "quanto codice attraversare"

Aprire:

1. [[03_notes/io/07_prestazioni_io]]
2. [[05_method_cards/io/io_performance]]

## Pattern: foto Mega codifica/decodifica MIPS

Trigger:

- "convertire istruzione dal formato mnemonico al formato binario"
- "convertire istruzione dal formato binario al formato mnemonico"
- "convertire istruzione dal formato esadecimale"
- "ARCHI-Q-2021"
- "domande note MIPS"
- "0xACC90018"
- "sub $s0,$s4,$s1"
- "0011 0101 1010 1111"

Aprire:

1. [[06_exam_training/mega_question_bank/mega_image_transcriptions]]
2. [[06_exam_training/flashcards/mega_real_confirmed]]
3. [[05_method_cards/isa/encode_decode_i_type]]
4. [[05_method_cards/isa/encode_decode_r_type]]
5. [[03_notes/isa/04_load_store]]
