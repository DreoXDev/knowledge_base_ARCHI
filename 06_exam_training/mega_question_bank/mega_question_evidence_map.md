# Mega question evidence map

Fonte: `06_exam_training/mega_question_bank/mega_questions_raw.json` + inventario dettagliato Mega. Questa mappa raggruppa le domande PDF per normalizzazione testuale; le immagini verranno aggiunte progressivamente durante la trascrizione visuale.

## Coverage PDF

- Domande candidate PDF: 464
- Gruppi/domande canoniche iniziali: 408
- Gruppi high priority: 8
- Gruppi medium priority: 36
- Gruppi low priority: 364

## Categorie

- `cache_memoria`: 115
- `non_classificato`: 101
- `isa_mips`: 57
- `io_dma_interrupt`: 35
- `numeri_codifica`: 32
- `assembly_catena`: 22
- `circuiti`: 19
- `pipelining`: 13
- `datapath`: 7
- `eccezioni`: 7

## Top recurring questions

| Question ID | Freq | Tipo | Categoria | Priorita | Domanda canonica | Occorrenze |
|---|---:|---|---|---|---|---|
| MEGA-QG-001 | 5 | esercizio | datapath | high | Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede la lista di tutte l... | ARCHI-RA-1920_DomandeQuiz#66; ARCHI-RA-1920_DomandeQuiz#67; ARCHI-RA-1920_DomandeQuiz#68; ARCHI-RA-1920_DomandeQuiz#69; ARCHI-RAC-2223_DomandeQuiz#20 |
| MEGA-QG-002 | 4 | aperta | cache_memoria | high | Si descrivano gli approcci chiamati write-through e write-back per la gestione delle scritture in memoria, chiarendo i vantaggi che ciascun approccio fornisce. | ARCHI-RA-1920_DomandeQuiz#33; ARCHI-RA-1920_DomandeQuiz#39; ARCHI-RAC-2223_DomandeQuiz#20; ARCHI-RAC-2223_DomandeQuiz#23 |
| MEGA-QG-003 | 4 | esercizio | pipelining | high | Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodit� in figura, e alla relativa logica di controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede quali siano le istru... | ARCHI-RA-1920_DomandeQuiz#72; ARCHI-RA-1920_DomandeQuiz#73; ARCHI-RA-1920_DomandeQuiz#74; ARCHI-RA-1920_DomandeQuiz#75 |
| MEGA-QG-004 | 3 | aperta | cache_memoria | high | Si descrivano i vantaggi e gli svantaggi di avere una cache di primo livello molto grande, ad esempio di alcuni megabyte. | ARCHI-RA-1920_DomandeQuiz#30; ARCHI-RA-1920_DomandeQuiz#61; ARCHI-RAC-2223_DomandeQuiz#19 |
| MEGA-QG-005 | 3 | esercizio | cache_memoria | high | Si motivi la scelta, comune in molti processori, di selezionare il blocco di cache da sostituire in modo casuale. | ARCHI-RA-1920_DomandeQuiz#34; ARCHI-RA-1920_DomandeQuiz#40; ARCHI-RAC-2223_DomandeQuiz#21 |
| MEGA-QG-006 | 3 | esercizio | isa_mips | high | Considerando il seguente spezzone di codice si specifichi qual � il valore (in esadecimale) specificato nei 26 bit dell'istruzione j (ipotizzando che l'istruzione beq venga memorizzata all'indirizzo 0x00400000): beq $9, $8, L1 add $18, $... | ARCHI-RA-1920_DomandeQuiz#148; ARCHI-RA-1920_DomandeQuiz#150; ARCHI-RA-1920_DomandeQuiz#152 |
| MEGA-QG-007 | 3 | esercizio | pipelining | high | Si chiarisca se una lunga sequenza di istruzioni, priva di salti condizionati, dia luogo ad una migliore o peggiore performance in una cpu con pipelining. | ARCHI-RA-1920_DomandeQuiz#26; ARCHI-RA-1920_DomandeQuiz#53; ARCHI-RAC-2223_DomandeQuiz#7 |
| MEGA-QG-008 | 3 | aperta | pipelining | high | Si descrivano degli esempi di "data hazards" e si accenni a come questi si potrebbero affrontare, potendo intervenire sull'hardware della cpu. | ARCHI-RA-1920_DomandeQuiz#27; ARCHI-RA-1920_DomandeQuiz#54; ARCHI-RAC-2223_DomandeQuiz#8 |
| MEGA-QG-009 | 2 | esercizio | assembly_catena | medium | Nell'assembler MIPS/SPIM le etichette: si riferiscono a locazioni di memoria e sono quindi gestite dall'assemblatore sono istruzioni simboliche e sono quindi gestite dall'assemblatore sono pseudo-istruzioni e sono quindi gestite dall'ass... | ARCHI-RA-1920_DomandeQuiz#166; ARCHI-RAC-2223_DomandeQuiz#26 |
| MEGA-QG-010 | 2 | aperta | assembly_catena | medium | Si descriva il funzionamento del componente "linker" della catena programmativa, chiarendo quali siano gli ingressi di questo componente e quali le uscite prodotte. Si richiede anche di specificare da chi vengano predisposti gli ingressi... | ARCHI-RA-1920_DomandeQuiz#3; ARCHI-RA-1920_DomandeQuiz#16 |
| MEGA-QG-011 | 2 | aperta | assembly_catena | medium | Si spieghi la differenza tra istruzioni macchina e pseudoistruzioni. | ARCHI-RA-1920_DomandeQuiz#49; ARCHI-RAC-2223_DomandeQuiz#15 |
| MEGA-QG-012 | 2 | esercizio | cache_memoria | medium | Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 2 word. Se la cache parte vuota e si esegue 6 volte un loop che utilizza le locazioni di memoria 7, 5, 6, 4, 7 (indirizzamento alla word, non al byte), quanti miss ci sa... | ARCHI-RA-1920_DomandeQuiz#217; ARCHI-RAC-2223_DomandeQuiz#18 |
| MEGA-QG-013 | 2 | aperta | circuiti | medium | Si descriva la differenza tra macchine sequenziali e combinatorie. | ARCHI-RA-1920_DomandeQuiz#9; ARCHI-RAC-2223_DomandeQuiz#6 |
| MEGA-QG-014 | 2 | aperta | circuiti | medium | Si descrivano gli ingressi e le uscite di full-adder. | ARCHI-RA-1920_DomandeQuiz#8; ARCHI-RAC-2223_DomandeQuiz#5 |
| MEGA-QG-015 | 2 | esercizio | datapath | medium | Quali sono i principali tipi di segnali che si scambiano datapath e unit� di controllo e a che cosa servono ? | ARCHI-RA-1920_DomandeQuiz#28; ARCHI-RAC-2223_DomandeQuiz#4 |
| MEGA-QG-016 | 2 | aperta | datapath | medium | Si spieghi la funzione svolta dal registro CPU chiamato Instruction Register. | ARCHI-RA-1920_DomandeQuiz#12; ARCHI-RAC-2223_DomandeQuiz#3 |
| MEGA-QG-017 | 2 | aperta | datapath | medium | Si spieghi la funzione svolta dal registro CPU chiamato Program Counter. | ARCHI-RA-1920_DomandeQuiz#11; ARCHI-RAC-2223_DomandeQuiz#2 |
| MEGA-QG-018 | 2 | aperta | datapath | medium | Si spieghi perch� il circuito "register file" fornisce in uscita il contenuto di due suoi registri contemporaneamente. | ARCHI-RA-1920_DomandeQuiz#7; ARCHI-RAC-2223_DomandeQuiz#1 |
| MEGA-QG-019 | 2 | esercizio | eccezioni | medium | Descrivere quali operazioni effettua l'hardware nella attivazione di un gestore di eccezioni. | ARCHI-RA-1920_DomandeQuiz#24; ARCHI-RAC-2223_DomandeQuiz#17 |
| MEGA-QG-020 | 2 | esercizio | io_dma_interrupt | medium | Con riferimento ai principi di funzionamento dell'I/O visti a lezione, rispetto all'I/O a controllo di programma e su Interruzione, la modalita' di I/O in DMA e', tra le altre cose: un'alternativa del tutto comparabile in termini di effi... | ARCHI-RA-1920_DomandeQuiz#167; ARCHI-RAC-2223_DomandeQuiz#1 |
| MEGA-QG-021 | 2 | esercizio | io_dma_interrupt | medium | Con riferimento ai principi di funzionamento dell'I/O, il DMA richiede l'utilizzo di: piu' tempo di CPU per poter completare il trasferimento dei dati un set di istruzioni apposite per essere eseguito meno registri periferica rispetto al... | ARCHI-RA-1920_DomandeQuiz#171; ARCHI-RAC-2223_DomandeQuiz#5 |
| MEGA-QG-022 | 2 | esercizio | io_dma_interrupt | medium | Con riferimento ai principi di funzionamento dell'I/O, il DMA richiede una circuiteria apposita, con capacita' di accesso al bus e alle periferiche e per questo e' tipicamente realizzata da: un circuito dedicato all'interno della CPU un ... | ARCHI-RA-1920_DomandeQuiz#169; ARCHI-RAC-2223_DomandeQuiz#3 |
| MEGA-QG-023 | 2 | esercizio | io_dma_interrupt | medium | Con riferimento ai principi di funzionamento dell'I/O, il processore dopo aver avviato il DMA: e' libero di proseguire l'esecuzione di programmi e' costretto a fare polling sulla periferica per verificare se e' pronta, e di conseguenza a... | ARCHI-RA-1920_DomandeQuiz#170; ARCHI-RAC-2223_DomandeQuiz#4 |
| MEGA-QG-024 | 2 | esercizio | io_dma_interrupt | medium | Con riferimento ai principi di funzionamento dell'I/O, nel caso di I/O Memory Mapped, la CPU puo' fare I/O: solo con istruzioni del processore riservate all'I/O solo nel gestore eccezioni solo con il DMA accedendo ai registi dati e contr... | ARCHI-RA-1920_DomandeQuiz#173; ARCHI-RAC-2223_DomandeQuiz#7 |
| MEGA-QG-025 | 2 | aperta | io_dma_interrupt | medium | Con riferimento ai principi di funzionamento dell'I/O, qual e' il vantaggio principale dell'I/O Memory Mapped? Il set di istruzioni della CPU non deve essere esteso con istruzioni specifiche per accedere ai dispositivi di I/O Semplifica ... | ARCHI-RA-1920_DomandeQuiz#174; ARCHI-RAC-2223_DomandeQuiz#8 |
| MEGA-QG-026 | 2 | esercizio | io_dma_interrupt | medium | Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di controllo, si supponga di affrontare in modo diverso da quanto visto a lezione il problema di salvare il PC in EPC per ... | ARCHI-RA-1920_DomandeQuiz#70; ARCHI-RAC-2223_DomandeQuiz#21 |
| MEGA-QG-027 | 2 | esercizio | io_dma_interrupt | medium | Ha senso ipotizzare una architettura di I/O che utilizzi esclusivamente il DMA e non preveda la possibilit� di interrupt? | ARCHI-RA-1920_DomandeQuiz#22; ARCHI-RAC-2223_DomandeQuiz#15 |
| MEGA-QG-028 | 2 | esercizio | isa_mips | medium | A ciascuna pseudo-istruzione MIPS32 corrisponde: una o pi� istruzioni macchina esattamente due istruzioni macchina non rispondo nessuna istruzione macchina esattamente una istruzione macchina | ARCHI-RA-1920_DomandeQuiz#131; ARCHI-RAC-2223_DomandeQuiz#10 |
| MEGA-QG-029 | 2 | esercizio | isa_mips | medium | Dato il seguente frammento di codice: .text main: li $16, 0 li $8, 2 li $17, 6 ciclo: # istruzione mancante add $16, $8, $16 addi $8, $8, 2 j ciclofine: jr $31 Se al termine del programma i registri hanno i seguenti valori: $8=6, $16=6, ... | ARCHI-RA-1920_DomandeQuiz#163; ARCHI-RA-1920_DomandeQuiz#164 |
| MEGA-QG-030 | 2 | esercizio | isa_mips | medium | In generale, una pseudo-istruzione non rispondo � sempre pi� veloce di una istruzione macchina nativa richiede sempre pi� memoria di una istruzione macchina nativa impiega le stesse risorse delle istruzioni in cui viene tradotta � sempre... | ARCHI-RA-1920_DomandeQuiz#133; ARCHI-RAC-2223_DomandeQuiz#12 |
| MEGA-QG-031 | 2 | esercizio | isa_mips | medium | Indicare quali sono le relazioni fra i formati R e J delle istruzioni MIPS ed i seguenti aspetti chiave dell'architettura: numero di registri accessibili al programmatore e dimensioni della finestra di salto raggiungibile con una istruzi... | ARCHI-RA-1920_DomandeQuiz#14; ARCHI-RAC-2223_DomandeQuiz#9 |
| MEGA-QG-032 | 2 | aperta | isa_mips | medium | Si spieghi la differenza, nell'architettura MIPS32, tra i salti incondizionato "j" e quelli "jr". | ARCHI-RA-1920_DomandeQuiz#46; ARCHI-RAC-2223_DomandeQuiz#11 |
| MEGA-QG-033 | 2 | aperta | isa_mips | medium | Si spieghi la funzione del sottoinsieme dei bit di una istruzione macchina chiamato "codice operativo". | ARCHI-RA-1920_DomandeQuiz#13; ARCHI-RAC-2223_DomandeQuiz#8 |
| MEGA-QG-034 | 2 | aperta | non_classificato | medium | Si commenti la correttezza della seguente affermazione: "Il pipeling consente ad un maggiore numero di istruzioni di raggiungere il completamento, per unit� di tempo, ma non diminuisce il tempo perch� una istruzione venga completata". | ARCHI-RA-1920_DomandeQuiz#25; ARCHI-RA-1920_DomandeQuiz#52 |
| MEGA-QG-035 | 2 | aperta | non_classificato | medium | Si descriva la necessit� di avere due modi di funzionamento del processore (ad esempio chiamati user e kernel in molti processori) per garantire la coesistenza di spazi di indirizzamento diversi. | ARCHI-RA-1920_DomandeQuiz#35; ARCHI-RA-1920_DomandeQuiz#41 |
| MEGA-QG-036 | 2 | aperta | non_classificato | medium | Si descrivano i vantaggi e gli svantaggi di avere una memoria fisica pi� grande dello spazio di indirizzamento virtuale. | ARCHI-RA-1920_DomandeQuiz#55; ARCHI-RA-1920_DomandeQuiz#59 |
| MEGA-QG-037 | 2 | aperta | non_classificato | medium | Si descrivano i vantaggi e gli svantaggi di avere uno stack separato dedicato al kernel. | ARCHI-RA-1920_DomandeQuiz#18; ARCHI-RA-1920_DomandeQuiz#58 |
| MEGA-QG-038 | 2 | aperta | non_classificato | medium | Si spieghi la differenza tra salti assoluti e relativi. | ARCHI-RA-1920_DomandeQuiz#45; ARCHI-RAC-2223_DomandeQuiz#12 |
| MEGA-QG-039 | 2 | aperta | non_classificato | medium | Si spieghi perch� la page table � parte dello stato di un processo. | ARCHI-RA-1920_DomandeQuiz#36; ARCHI-RA-1920_DomandeQuiz#43 |
| MEGA-QG-040 | 2 | esercizio | non_classificato | medium | istruzione = 5 cicli di clock | ARCHI-RAC-1920_Mirra_DomandeQuiz#1; ARCHI-RAC-1920_Mirra_DomandeQuiz#1 |

## File macchina

- CSV completo: `06_exam_training/mega_question_bank/mega_question_evidence_map.csv`
