# Ingestion report - Esercitazione RAM, register file, FSM

## Fonte

- File: `Esercitazione6_RAMRegfileFSM.pdf`
- Copia KB: `01_sources/official_exercises/Esercitazione6_RAMRegfileFSM.pdf`
- Tipo fonte: esercitazione ufficiale / materiale docente
- Affidabilita: alta, con formule e unita normalizzate
- Argomenti principali: RAM, SRAM/DRAM, register file, clock, FSM

## Esercizi presenti

- Esercizi 1-2: dimensione RAM, altezza, bit di indirizzo, capacita in MB.
- Esercizi 3-4: tempo di accesso SRAM e proprieta SRAM/DRAM.
- Esercizio 5: sequenze esadecimali di indirizzi e valori.
- Esercizi 6-7: ingressi/uscite del register file e lettura/scrittura MIPS32.
- Esercizi 8-10: clock, Hertz, conversione periodo-frequenza.
- Esercizi 11-16: FSM coin locker, ascensore, cancello, motore, cassaforte, lampadine.

## Pattern di esercizio estratti

- capacita memoria e bit di indirizzo;
- SRAM vs DRAM;
- sequenze di indirizzi esadecimali;
- register file read/write;
- conversione periodo -> frequenza;
- costruzione FSM da descrizione;
- next-state function;
- output function Moore.

## Formule / risultati importanti

```text
2^22 / (4*8) = 2^17 parole
17 bit di indirizzo
2^36 bit = 2^13 MB = 8192 MB
0xFFFF0100 -> 0xFFFFFFF7
0,02 us -> 50 MHz
10 ns -> 100 MHz
Next_state(p,ch0,ch1) = p*not(ch0) + not(p)*ch1
next = not(S) * (A + state)
```

## Tabelle importanti

- SRAM/DRAM: tutte le affermazioni dell'esercizio 4 sono corrette.
- Register file: `Write=0` non aggiorna `$9`; `Write=1` aggiorna `$9` a `0x00000032`.
- Motore: `S` prevale su `A`.

## Figure/FSM importanti

- Coin locker: `Locked` / `Unlocked`.
- Ascensore a 2 piani.
- Cancello automatico con stati `Chiuso`, `Apertura`, `Aperto`, `Chiusura`.
- Motore elettrico con priorita spegnimento.
- Cassaforte con combinazione `2 -> 6 -> 5`.
- Lampadine con sequenze `100 -> 010 -> 001` e `110 -> 011 -> 101`.

## Note da verificare

- La formula RAM e' stata scritta come `2^22 / (4*8)`, non nella forma ambigua della slide.
- Per MB e' stata mantenuta la convenzione del corso: `1 MB = 2^20 byte`.
- I "5 ingressi" del register file sono ingressi logici principali, spesso bus.
- La slide finale delle lampadine non viene estratta dal testo OCR: lasciato TODO di verifica manuale.

## File della KB creati/aggiornati

- `03_notes/memoria/01_ram_dimensioni_indirizzi.md`
- `03_notes/memoria/02_capacita_memoria.md`
- `03_notes/memoria/03_sram_dram.md`
- `03_notes/memoria/04_sequenze_indirizzi_valori.md`
- `03_notes/circuiti/22_clock.md`
- `03_notes/circuiti/28_register_file.md`
- `03_notes/circuiti/31_fsm_intro_operativa.md`
- `04_exercises/memoria/01_ram_altezza_indirizzo.md`
- `04_exercises/memoria/02_capacita_da_indirizzi.md`
- `04_exercises/memoria/03_sram_dram_crocette.md`
- `04_exercises/memoria/04_sequenza_indirizzi_esadecimale.md`
- `04_exercises/circuiti/18_register_file_read_write.md`
- `04_exercises/circuiti/19_clock_frequency.md`
- `04_exercises/circuiti/20_fsm_coin_locker.md`
- `04_exercises/circuiti/21_fsm_ascensore_due_piani.md`
- `04_exercises/circuiti/22_fsm_cancello_automatico.md`
- `04_exercises/circuiti/23_fsm_motore_accendi_spegni.md`
- `04_exercises/circuiti/24_fsm_cassaforte_combinazione.md`
- `04_exercises/circuiti/25_fsm_lampadine_sequenza.md`
- `05_method_cards/memoria/memory_size_address_bits.md`
- `05_method_cards/memoria/sram_dram.md`
- `05_method_cards/circuiti/register_file_read_write.md`
- `05_method_cards/circuiti/clock_frequency.md`
- `05_method_cards/circuiti/fsm_from_description.md`
- `05_method_cards/circuiti/fsm_next_state_boolean.md`
