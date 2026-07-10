# Ingestion report - Lezione4 ASM1

## Fonte

- File: `01_sources/official_lectures/Lezione4-ASM-2025.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta
- Argomenti principali: programmazione assembly, catena programmativa, assembler, linker, loader, direttive, pseudoistruzioni, memoria, registri

## Concetti estratti

- Linguaggio macchina come linguaggio direttamente comprensibile dal calcolatore.
- Assembly come rappresentazione simbolica del linguaggio macchina.
- Linguaggi ad alto livello come linguaggi piu' espressivi, portabili e produttivi.
- Vantaggi e svantaggi dell'assembly.
- Ruoli di compilatore, assembler, linker e loader.
- Processo di assemblaggio a due passi.
- Tabella dei simboli.
- Etichette locali/globali e riferimenti esterni.
- Convenzioni sui registri MIPS.
- Direttive `.data`, `.byte`, `.word`, `.text`, `.globl`.
- Layout della memoria MIPS.
- Istruzioni `add`, `addi`, `and`, `or`, `ori`, `sll`, `lui`.
- Costanti a 32 bit con `lui` + `ori`.
- Pseudoistruzioni `li` e `move`.
- Concetto di programma memorizzato.
- Esercizio finale if/then/else su tre valori in memoria.

## Diagrammi e figure importanti

- Catena programmativa: sorgente, oggetto, eseguibile, programma in memoria.
- Layout memoria MIPS: text, static data, dynamic data, stack.
- Schema `lui` + `ori` per comporre una costante di 32 bit.

## Istruzioni / direttive / pseudoistruzioni citate

- Istruzioni: `add`, `addi`, `and`, `or`, `ori`, `sll`, `lui`, `lw`, `sw`, `bgt`, `blt`, `j`, `mul`.
- Direttive: `.data`, `.byte`, `.word`, `.text`, `.globl`.
- Pseudoistruzioni: `li`, `move`; possibili pseudo/estese nel simulatore didattico: `la`, `bgt`, `blt`, `mul`.

## Regole operative salvate nella KB

- Una direttiva non e' una istruzione macchina.
- L'assembler gestisce label, pseudoistruzioni, basi numeriche e tabella dei simboli.
- L'assembler lavora in due passi per gestire riferimenti in avanti.
- Una label di variabile produce una coppia `<label, indirizzo>`.
- Una pseudoistruzione viene tradotta dall'assembler in istruzioni native.
- Per caricare una costante a 32 bit si usano `lui` per la parte alta e `ori` per la parte bassa.

## Domande chiuse aggiunte

Sono state aggiunte domande su:

- linguaggio macchina;
- assembler, linker e loader;
- assembler a due passi;
- pseudoistruzioni;
- registri `$zero`, `$sp`, `$ra`;
- direttive `.data`, `.word`;
- `lui`;
- traduzione di `li` e `move`.

## Domande aperte aggiunte

Sono state aggiunte tracce su:

- catena programmativa;
- ruolo dell'assembler;
- ruolo del linker;
- ruolo del loader;
- direttive dell'assemblatore;
- pseudoistruzioni;
- caricamento di costanti a 32 bit.

## Ambiguita / refusi da verificare

- Nella slide 18 compare `addi rd, rs, imm`; nella KB e' usata la forma MIPS standard `addi rt, rs, imm`.
- Nella soluzione finale compare la label `than`, usata come ramo `then`.
- La soluzione finale usa `la`, `bgt`, `blt`, `mul`, da segnare come possibili pseudoistruzioni o istruzioni estese.
- La slide 20 traduce `move $t0, $t1` in `add $t0, $zero, $t1`; e' valida per commutativita' dell'addizione, ma e' utile conoscere anche `add $t0, $t1, $zero`.

## Verifiche numeriche

- `4000000 = 0x003D0900`
- `0x003d << 16 = 0x003D0000`
- `0x003D0000 | 0x0900 = 0x003D0900`

## Collegamenti con esercitazioni precedenti

- Esercitazione 3 ASM: `lw`, `la`, `.data`, `.text`, cicli, if/then/else, procedure.
- Esercitazione 2 ISA: pseudoistruzioni e istruzioni native.
- Lezione ISA2: `lw`, `sw`, offset, I-type.
- Lezione ISA3: branch e jump.

## Checklist

- [x] PDF salvato in `01_sources/official_lectures/`.
- [x] Creato ingestion report.
- [x] Creata nota linguaggi/macchina/assembly/alto livello.
- [x] Creata nota vantaggi/svantaggi assembly.
- [x] Creata nota toolchain.
- [x] Creata nota assembler a due passi/tabella simboli.
- [x] Aggiornata nota registri simbolici con tabella completa.
- [x] Aggiornata nota direttive `.data`, `.text`, `.byte`, `.word`, `.globl`.
- [x] Creata nota layout memoria.
- [x] Creata nota istruzioni ASM base.
- [x] Creata nota costanti `lui`/`ori`/`li`.
- [x] Aggiornata nota if-then-else con esercizio finale.
- [x] Creata method card toolchain.
- [x] Creata method card assembler due passi.
- [x] Aggiornata method card `lw`/`la`.
- [x] Aggiornata method card pseudoistruzioni.
- [x] Creata method card costanti 32 bit.
- [x] Creata scheda esercizi su costanti/pseudoistruzioni.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornati RAG_RETRIEVAL_INDEX e RAG_PATTERN_MAP.

