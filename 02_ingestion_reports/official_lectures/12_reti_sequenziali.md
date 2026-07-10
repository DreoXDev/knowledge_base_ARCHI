# Ingestion report - Reti Sequenziali

## Fonte

- File: `01_sources/official_lectures/08_reti_sequenziali.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta
- Argomenti principali: circuiti sequenziali, stato, clock, latch, SR latch, D latch, D flip-flop, setup time, hold time, register file, datapath

## Concetti estratti

- Differenza tra circuiti combinatori e sequenziali.
- Stato come informazione memorizzata in elementi interni.
- Struttura generale: reti combinatorie + elementi di memoria.
- Famiglie asincrone e sincrone.
- Clock, periodo, frequenza, rising/falling edge.
- SR latch con NOR concatenate.
- Stato iniziale indeterminato senza reset.
- Latch clockato e D latch.
- Setup time e hold time.
- D flip-flop master/slave, nel materiale trattato come falling triggered.
- Registri hardware.
- Register file, lettura tramite mux e scrittura tramite decoder/Write.

## Figure e circuiti importanti

- Struttura generale dei circuiti sequenziali.
- SR latch con due NOR concatenate.
- Tabella SR latch.
- D latch con clock.
- Diagrammi setup/hold time.
- D flip-flop master/slave.
- Register file e datapath.

## Tabelle importanti

- Tabella SR latch con `S`, `R`, `Old Q`, `Q`, `Q'`.
- Relazione clock: `F = 1/T`.
- Register file MIPS: `32 registri * 32 bit = 1024 flip-flop`.

## Regole operative salvate nella KB

- Combinatorio: dipende solo dagli input correnti.
- Sequenziale: dipende anche dallo stato.
- Asincrono: non usa clock; esempio SR latch.
- Sincrono: usa clock; esempio flip-flop.
- SR latch: `00` mantiene, `01` reset, `10` set, `11` proibito.
- `S=1,R=1` non e' reset: e' configurazione proibita/instabile.
- D latch evita `S=R=1`.
- Setup time: dato stabile prima del fronte attivo.
- Hold time: dato stabile dopo il fronte attivo.
- D flip-flop: due D latch master/slave, edge-triggered.
- Register file: D flip-flop + mux + decoder + controlli + clock.

## Possibili domande chiuse

Sono state aggiunte domande su:

- combinatorio vs sequenziale;
- famiglie asincrone/sincrone;
- clock e `F = 1/T`;
- SR latch;
- D latch e D flip-flop;
- register file.

## Possibili domande aperte

Sono state aggiunte tracce su:

- differenza combinatorio/sequenziale;
- clock;
- SR latch;
- necessita' del clock;
- D latch e D flip-flop;
- setup/hold time;
- register file.

## Ambiguita / punti verificati

- Il PDF contiene slide duplicate/importate: la KB consolida i concetti senza duplicazioni.
- Il refuso `sequanziali` e' normalizzato in `sequenziali`.
- Alcune figure del D latch hanno S/R e Q/Q' graficamente invertiti: la KB usa una convenzione coerente e lo segnala.
- Il D flip-flop viene trattato in questo materiale come falling triggered; la KB non generalizza oltre.
- Le slide finali su RAM/gerarchie/FSM sono presenti ma non approfondite in questa ingestion, per restare nel perimetro del piano.

## Collegamenti con lezioni precedenti e successive

- Reti combinatorie: blocco combinatorio nei sequenziali.
- ALU: esempio di rete combinatoria usata nel datapath.
- Register file: collegamento diretto con datapath, ISA e registri MIPS.
- FSM: introdotte nel PDF come applicazione successiva dei circuiti sequenziali.

## Checklist

- [x] PDF salvato in `01_sources/official_lectures/`.
- [x] Creato ingestion report.
- [x] Aggiornata nota combinatorie vs sequenziali.
- [x] Creata nota famiglie sequenziali asincrone/sincrone.
- [x] Creata nota clock.
- [x] Creata nota SR latch.
- [x] Creata nota latch clockato / D latch.
- [x] Creata nota setup/hold time.
- [x] Creata nota D flip-flop.
- [x] Creata nota registri hardware.
- [x] Creata nota register file.
- [x] Creata scheda esercizi SR latch.
- [x] Creata scheda esercizi clock/setup/hold.
- [x] Creata scheda esercizi D latch / D flip-flop.
- [x] Creata scheda esercizi register file.
- [x] Create method card sequenziali.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornati RAG_RETRIEVAL_INDEX e RAG_PATTERN_MAP.

