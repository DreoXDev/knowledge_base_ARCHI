# Ingestion report - Reti Combinatorie

## Fonte

- File: `01_sources/official_lectures/05_reti_combinatorie.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta
- Argomenti principali: circuiti digitali, reti combinatorie, porte logiche, decoder, multiplexer, PLA, bus

## Concetti estratti

- Circuiti integrati su chip di silicio.
- Gradi di integrazione SSI, MSI, LSI, VLSI.
- Segnali digitali alto/basso.
- Reti combinatorie e reti sequenziali.
- Porte logiche fondamentali: AND, OR, NOT.
- Porte derivate: NAND, NOR, XOR.
- Porte a piu' ingressi.
- Universalita di NAND e NOR.
- Decoder: `n` ingressi e `2^n` uscite.
- Multiplexer: `2^n` ingressi, `n` selettori, 1 uscita.
- Logiche a due livelli.
- Somma di prodotti e prodotto di somme.
- PLA.
- Array di elementi logici e bus.

## Figure e tabelle importanti

- Tabelle di verita delle porte logiche.
- Decoder con una sola uscita attiva.
- Mux 2-to-1.
- Mux 4-to-1.
- Schema generale PLA.
- Mux su bus a 32 bit come array di 32 mux a 1 bit.

## Circuiti notevoli

- Decoder.
- Multiplexer.
- PLA.
- Array di elementi logici.

## Esercizi / esempi presenti

- Riconoscimento di funzioni logiche da mux.
- Costruzione di somma di prodotti da tabella di verita.
- Costruzione di PLA corrispondente a una tabella.

## Regole operative salvate nella KB

- Rete combinatoria: uscita dipende solo dagli ingressi attuali.
- Rete sequenziale: uscita dipende anche da memoria/stato precedente.
- NAND e NOR sono universali.
- Decoder: interpreta input come unsigned e attiva solo `Out_i`.
- Mux 2-to-1: `C = A*S' + B*S`.
- Variante slide: `Y = A*P + B*P'`.
- Mux 4-to-1: somma di quattro termini pesati dai selettori.
- Somma di prodotti: OR di termini AND.
- Bus 32 bit: collezione di 32 linee.

## Possibili domande chiuse

Sono state aggiunte domande su:

- differenza combinatoria/sequenziale;
- porte fondamentali e derivate;
- XOR;
- universalita di NAND/NOR;
- decoder;
- multiplexer;
- somma di prodotti.

## Possibili domande aperte

Sono state aggiunte tracce su:

- combinatoria vs sequenziale;
- porte logiche;
- NAND/NOR universali;
- decoder;
- multiplexer;
- somma di prodotti e PLA;
- bus e array di elementi logici.

## Ambiguita / punti da verificare

- Le slide 21-22 del multiplexer hanno passaggi testuali/OCR confusi; la KB usa la funzione coerente `Y = A*P + B*P'`.
- Le figure finali PLA non sono ricostruibili in modo completo dal testo estratto: e' stato salvato il metodo generale con TODO di verifica manuale.
- La ROM e' citata come argomento da studiare autonomamente sul libro; non sono stati inventati contenuti ROM.

## Collegamenti con lezioni precedenti e successive

- Collegamento futuro con ALU, datapath e register file.
- Collegamento con ISA/ASM: mux e decoder sono componenti hardware usati nel processore.

## Checklist

- [x] PDF salvato in `01_sources/official_lectures/`.
- [x] Creato ingestion report.
- [x] Creata nota introduzione circuiti digitali.
- [x] Creata nota combinatorie vs sequenziali.
- [x] Creata nota porte logiche.
- [x] Creata nota porte a N ingressi e universalita.
- [x] Creata nota decoder.
- [x] Creata nota multiplexer.
- [x] Creata nota logiche a due livelli e PLA.
- [x] Creata nota array di elementi logici e bus.
- [x] Creata scheda esercizi porte.
- [x] Creata scheda esercizi decoder.
- [x] Creata scheda esercizi multiplexer.
- [x] Creata scheda esercizi somma di prodotti/PLA.
- [x] Create method card circuiti.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornati RAG_RETRIEVAL_INDEX e RAG_PATTERN_MAP.

