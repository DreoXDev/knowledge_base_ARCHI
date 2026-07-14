# Completeness audit KB ARCHI

Data audit: 2026-07-11. Aggiornamento chiusura ingestion e manutenzione: 2026-07-14.

## Struttura operativa

La struttura piu' consolidata della KB e':

- `01_sources/`: copie curate delle fonti ufficiali usate nella KB.
- `02_ingestion_reports/`: report di ingestion per lezioni, esercitazioni e dispense ufficiali.
- `03_notes/`: note atomiche per argomento.
- `04_exercises/`: esercizi guidati e svolti.
- `05_method_cards/`: schede procedurali operative.
- `06_exam_training/`: domande chiuse e aperte per allenamento esame.
- `10_rag/`: indici di recupero e mappe query -> file.

Sono presenti anche cartelle storiche o parallele (`02_notes/`, `02_teoria/`, `03_method_cards/`, `10_method_cards/`, `04_domande_chiuse/`, `05_domande_aperte/`). Vanno trattate come materiale valido ma da ricondurre gradualmente alla struttura consolidata quando si fa manutenzione.

## Copertura forte gia' presente

Argomenti con note, esercizi, method card e training gia' molto sviluppati:

- sistemi numerici, numeri con segno, reali, IEEE 754 e codifica testo;
- ISA MIPS: R/I/J type, load/store, branch/jump, addressing modes;
- assembly MIPS: registri, cicli, procedure, stack, syscall, stringhe;
- circuiti combinatori, ALU, sequenziali, FSM, latch, flip-flop, register file;
- datapath single-cycle e multi-cycle, segnali di controllo, eccezioni MIPS;
- I/O, programmed I/O, interrupt, DMA, SPIM, prestazioni;
- memoria, RAM, cache direct-mapped, fully-associative, LRU, write policies, AMAT.

## Fonti ufficiali con ingestion esplicita

Le fonti principali in `01_sources/` hanno quasi tutte report o riferimenti negli indici:

- rappresentazione informazione: sistemi numerici, numeri con segno, numeri decimali/caratteri, esercitazione 1;
- ISA: lezioni 1-3 ed esercitazione 2;
- assembly: esercitazione 3, esercitazione 4 catena programmativa, lezioni 4-6;
- circuiti: reti combinatorie, ALU, reti sequenziali, esercitazioni 5-6, SR-Latch;
- datapath: Cap5, Lezione4, Lezione5, esercitazione 7;
- eccezioni: Lezione6, esercitazione eccezioni;
- I/O: dispensa, esercitazione 9, DMA, interrupt selection, memory mapped/control program, Lezione7;
- memoria/cache: esercitazione 10, GerarchieDiMemorieCache 1 e 2.

## Fonti ufficiali chiuse il 2026-07-14

Le tre fonti ufficiali che risultavano mancanti sono state portate nel flusso canonico:

| Fonte grezza | Copia canonica | Report | Pagina esercizi |
|---|---|---|---|
| `3 - Assembly/Esercitazione4_CatenaProgrammativa.pdf` | `01_sources/official_exercises/Esercitazione4_CatenaProgrammativa.pdf` | [[02_ingestion_reports/official_exercises/04_esercitazione_catena_programmativa]] | [[04_exercises/asm/11_catena_programmativa]] |
| `5 - Datapath/Esercitazione7-Datapath.pdf` | `01_sources/official_exercises/Esercitazione7-Datapath.pdf` | [[02_ingestion_reports/official_exercises/07_esercitazione_datapath]] | [[04_exercises/datapath/17_esercitazione7_datapath]] |
| `6 - Eccezioni/Esercitazione-Eccezioni.pdf` | `01_sources/official_exercises/Esercitazione-Eccezioni.pdf` | [[02_ingestion_reports/official_exercises/08_esercitazione_eccezioni]] | [[04_exercises/datapath/18_esercitazione_eccezioni]] |

## Fonti da portare esplicitamente in KB

Non risultano altre fonti ufficiali principali in `raw_assets/Lezioni Corso/` prive di copia canonica e report dedicato. Restano fuori dal flusso ufficiale sistematico le fonti a media affidabilita' (`raw_assets/Mega/` e `raw_assets/Bibbia di Archi.pdf`), da usare solo dopo verifica contro le slide ufficiali.

## Verifiche manuali aperte

Le verifiche reali individuate riguardano soprattutto materiale visuale o animato:

- `03_notes/circuiti/07_logiche_due_livelli_pla.md`: verificare manualmente figure PLA slide 30-32.
- `04_exercises/circuiti/04_somma_prodotti_pla.md`: completare/validare esercizio PLA da figure.
- `03_notes/circuiti/18_beq_zero_alu.md`: verificare figura del circuito BEQ/Zero.
- `03_notes/circuiti/19_overflow_alu.md`: verificare figura/formula di overflow ALU.
- `03_notes/circuiti/32_sr_latch_dinamica_stabilizzazione.md`: verificare passaggi animati SR-Latch.
- `04_exercises/circuiti/25_fsm_lampadine_sequenza.md`: controllare diagramma FSM completo.

## Prossimi passi consigliati

1. Chiusura verifiche visuali su circuiti/ALU/FSM/SR-Latch, usando rendering diretto delle slide dove possibile.
2. Usare [[00_index/PIANO_STUDIO_ESAME_2026-07-22]] come guida fino all'esame del 22 luglio 2026.
3. Consolidamento cartelle storiche: quando un argomento viene toccato, preferire `03_notes`, `04_exercises`, `05_method_cards`, `06_exam_training` e ridurre duplicazioni con cartelle legacy.
4. Secondo giro su fonti Mega/Bibbia: usarle solo dopo la copertura ufficiale, per estrarre pattern d'esame verificati contro slide ufficiali.

## Regola di lavoro

Per ogni nuova fonte ufficiale:

1. copiarla o registrarla in `01_sources/`;
2. creare un report in `02_ingestion_reports/`;
3. generare o aggiornare note atomiche in `03_notes/`;
4. aggiungere esercizi svolti in `04_exercises/`;
5. creare method card solo se c'e' una procedura ripetibile;
6. aggiornare domande in `06_exam_training/`;
7. aggiornare `00_index/INDEX.md` e `10_rag/RAG_RETRIEVAL_INDEX.md`.
