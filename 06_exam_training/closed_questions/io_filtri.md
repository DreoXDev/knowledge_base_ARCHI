# Domande chiuse - Input/Output

Fonte: `dispensaIO.pdf`. Affidabilita: alta.

## Concetti base

### Domanda
Nel contesto dei sistemi informatici, l'Input/Output riguarda:

- [x] l'interazione tra CPU e periferiche esterne
- [ ] solo la comunicazione tra registri
- [ ] solo l'esecuzione di istruzioni aritmetiche
- [ ] solo la cache

Fonte: `dispensaIO.pdf`

---

### Domanda
Il common bus collega:

- [x] processore, memoria e periferiche
- [ ] solo ALU e registri
- [ ] solo CPU e clock
- [ ] solo memoria e cache

Fonte: `dispensaIO.pdf`

---

### Domanda
Quale bus trasporta gli indirizzi?

- [ ] Data Bus
- [x] Address Bus
- [ ] Control Bus
- [ ] Status Bus

Fonte: `dispensaIO.pdf`

---

### Domanda
Quale bus trasporta segnali di controllo e sincronizzazione?

- [ ] Data Bus
- [ ] Address Bus
- [x] Control Bus
- [ ] Register Bus

Fonte: `dispensaIO.pdf`

---

### Domanda
Il principale svantaggio del common bus e' che:

- [x] e' condiviso e puo' diventare collo di bottiglia
- [ ] non permette periferiche diverse
- [ ] non trasporta dati
- [ ] non richiede protocolli

Fonte: `dispensaIO.pdf`

---

## Memory Mapped I/O

### Domanda
Nel Memory Mapped I/O alcuni indirizzi rappresentano:

- [x] registri di periferiche
- [ ] sempre celle RAM
- [ ] solo istruzioni
- [ ] solo immediati

Fonte: `dispensaIO.pdf`

---

### Domanda
Nel Memory Mapped I/O la CPU puo' usare:

- [x] istruzioni load/store
- [ ] solo jump
- [ ] solo add/sub
- [ ] nessuna istruzione

Fonte: `dispensaIO.pdf`

---

### Domanda
Il registro di stato indica tipicamente:

- [x] busy/ready della periferica
- [ ] il Program Counter
- [ ] la frequenza del clock
- [ ] il risultato della ALU

Fonte: `dispensaIO.pdf`

---

### Domanda
In QTSPIM, la separazione tra indirizzi accessibili solo al sistema operativo e programmi utente:

- [ ] e' implementata completamente
- [x] non e' implementata
- [ ] vale solo per la ALU
- [ ] riguarda solo il registro `$zero`

Fonte: `dispensaIO.pdf`

---

## Programmed I/O

### Domanda
Nel Programmed I/O, chi controlla il trasferimento?

- [x] la CPU
- [ ] la periferica autonomamente
- [ ] il DMA
- [ ] il linker

Fonte: `dispensaIO.pdf`

---

### Domanda
Il polling e':

- [x] interrogazione ripetuta del registro di stato
- [ ] salvataggio del contesto
- [ ] trasferimento diretto memoria-periferica
- [ ] una tecnica di cache

Fonte: `dispensaIO.pdf`

---

### Domanda
Il principale svantaggio del busy waiting e':

- [x] la CPU resta occupata e non puo' fare altro
- [ ] la periferica comunica troppo velocemente
- [ ] richiede DMA
- [ ] impedisce l'uso del bus

Fonte: `dispensaIO.pdf`

---

## Interrupt

### Domanda
Un interrupt e':

- [x] un evento asincrono che interrompe il normale flusso della CPU
- [ ] una istruzione aritmetica
- [ ] un registro dati
- [ ] un tipo di bus

Fonte: `dispensaIO.pdf`

---

### Domanda
Nell'I/O ad interrupt, la periferica:

- [x] invia un interrupt alla CPU
- [ ] aspetta polling continuo
- [ ] scrive sempre direttamente in RAM
- [ ] modifica il clock

Fonte: `dispensaIO.pdf`

---

### Domanda
Prima di gestire un interrupt, il sistema deve:

- [x] salvare il contesto del programma corrente
- [ ] cancellare tutti i registri
- [ ] spegnere la periferica
- [ ] azzerare il bus dati

Fonte: `dispensaIO.pdf`

---

### Domanda
Secondo la dispensa, rispetto al Programmed I/O la risposta a interrupt puo' avere:

- [ ] latenza sempre nulla
- [x] latenza maggiore perche' la gestione e' piu' complessa
- [ ] nessun overhead
- [ ] assenza di handler

Fonte: `dispensaIO.pdf`

---

## DMA

### Domanda
DMA significa:

- [x] Direct Memory Access
- [ ] Direct MIPS Addressing
- [ ] Data Memory Arithmetic
- [ ] Device Manual Access

Fonte: `dispensaIO.pdf`

---

### Domanda
Con DMA il trasferimento effettivo e' gestito:

- [x] dalla periferica/controller DMA
- [ ] sempre dalla CPU istruzione per istruzione
- [ ] dal compilatore
- [ ] dal Program Counter

Fonte: `dispensaIO.pdf`

---

### Domanda
Alla fine di un trasferimento DMA, la periferica segnala il completamento tramite:

- [x] interrupt
- [ ] polling
- [ ] istruzione add
- [ ] reset obbligatorio

Fonte: `dispensaIO.pdf`

---

### Domanda
QTSPIM supporta DMA?

- [ ] si'
- [x] no, perche' non simula l'hardware necessario
- [ ] solo per tastiera
- [ ] solo per cache

Fonte: `dispensaIO.pdf`

---

## Prestazioni

### Domanda
La banda passante misura:

- [x] dati trasferiti per unita di tempo
- [ ] tempo tra periferica pronta e trasferimento
- [ ] numero di registri
- [ ] durata del clock

Fonte: `dispensaIO.pdf`

---

### Domanda
La latenza misura:

- [ ] dati per unita di tempo
- [x] tempo tra periferica pronta e trasferimento
- [ ] numero di bit del bus
- [ ] dimensione registro dati

Fonte: `dispensaIO.pdf`

---

### Domanda
Secondo la dispensa, quale tecnica ha latenza minima ma spreca CPU?

- [x] Programmed I/O
- [ ] Interrupt I/O
- [ ] DMA
- [ ] Cache I/O

Fonte: `dispensaIO.pdf`

---

### Domanda
Secondo la dispensa, quale tecnica ha banda passante massima?

- [ ] Programmed I/O
- [ ] Interrupt I/O
- [x] DMA
- [ ] Polling

Fonte: `dispensaIO.pdf`

---

## SPIM I/O

### Domanda
Quali tecniche di gestione I/O sono realizzabili in SPIM secondo l'esercitazione?

- [x] Busy wait e interrupt
- [ ] Busy wait, interrupt e DMA
- [ ] Solo DMA
- [ ] Solo interrupt

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Per usare il terminal device SPIM bisogna abilitare:

- [x] Enable Mapped I/O
- [ ] Bare Machine
- [ ] Delayed Branches
- [ ] Floating Point Mode

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Il Receiver del terminal device SPIM:

- [x] legge caratteri ASCII dalla tastiera
- [ ] stampa caratteri sulla console
- [ ] esegue DMA
- [ ] gestisce la ALU

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Il Transmitter del terminal device SPIM:

- [ ] legge caratteri dalla tastiera
- [x] visualizza caratteri ASCII sulla console
- [ ] calcola indirizzi
- [ ] abilita il clock

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Qual e' l'indirizzo del Receiver Control register?

- [x] `0xffff0000`
- [ ] `0xffff0004`
- [ ] `0xffff0008`
- [ ] `0xffff000c`

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Qual e' l'indirizzo del Receiver Data register?

- [ ] `0xffff0000`
- [x] `0xffff0004`
- [ ] `0xffff0008`
- [ ] `0xffff000c`

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Qual e' l'indirizzo del Transmitter Control register?

- [ ] `0xffff0000`
- [ ] `0xffff0004`
- [x] `0xffff0008`
- [ ] `0xffff000c`

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Qual e' l'indirizzo del Transmitter Data register?

- [ ] `0xffff0000`
- [ ] `0xffff0004`
- [ ] `0xffff0008`
- [x] `0xffff000c`

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Nel Receiver Control, il bit 0 indica:

- [x] keyboard ready bit
- [ ] interrupt enable bit
- [ ] codice ASCII
- [ ] exception level

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Nel Receiver Control, il bit 1 indica:

- [ ] ready bit
- [x] keyboard interrupt enable bit
- [ ] byte ricevuto
- [ ] Program Counter

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
La lettura del Receiver Data register:

- [x] riporta a 0 il ready bit del Receiver Control
- [ ] abilita automaticamente DMA
- [ ] scrive sulla console
- [ ] imposta il ready bit del Transmitter a 0

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Se il ready bit del Transmitter Control e' 0 e si scrive nel Transmitter Data:

- [x] i dati scritti vengono ignorati
- [ ] il carattere viene comunque stampato
- [ ] viene generato DMA
- [ ] viene azzerato il Cause register

Fonte: `Esercitazione9-GestioneIO.pdf`

---

## Coprocessore 0 in SPIM I/O

### Domanda
Quale registro del Coprocessore 0 contiene interrupt mask e interrupt enable?

- [x] Status
- [ ] Cause
- [ ] EPC
- [ ] Config

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Quale registro del Coprocessore 0 contiene exception type e pending interrupt bits?

- [ ] Status
- [x] Cause
- [ ] EPC
- [ ] Count

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Nel Status register, il bit 0 indica:

- [x] interrupt enable globale
- [ ] receiver ready
- [ ] codice ASCII
- [ ] indirizzo Transmitter Data

Fonte: `Esercitazione9-GestioneIO.pdf`

---

### Domanda
Nel caso di interrupt, i bit dell'exception code nel Cause register sono impostati a:

- [x] 0
- [ ] 1
- [ ] 8
- [ ] `0xffff0000`

Fonte: `Esercitazione9-GestioneIO.pdf`

---

## DMA - IO_DMA.pdf

### Domanda
DMA significa:

- [x] Direct Memory Access
- [ ] Direct MIPS Access
- [ ] Data Memory Allocation
- [ ] Device Mapped Addressing

Fonte: `IO_DMA.pdf`

---

### Domanda
Il DMA permette principalmente di:

- [x] rendere la periferica autonoma nell'accesso alla memoria
- [ ] eliminare completamente la memoria
- [ ] eseguire solo busy wait
- [ ] sostituire il clock della CPU

Fonte: `IO_DMA.pdf`

---

### Domanda
Il DMA e' particolarmente utile quando bisogna:

- [x] trasferire velocemente grosse quantita di dati
- [ ] trasferire un solo bit ogni tanto
- [ ] evitare qualunque accesso alla memoria
- [ ] eseguire istruzioni aritmetiche

Fonte: `IO_DMA.pdf`

---

### Domanda
Per usare DMA, oltre ai registri stato e dati, servono registri per:

- [x] indirizzo di memoria e quantita dati
- [ ] opcode e funct
- [ ] PC e IR
- [ ] solo ready e interrupt enable

Fonte: `IO_DMA.pdf`

---

### Domanda
Nel passo di predisposizione DMA, la CPU imposta:

- [x] luogo in memoria e quantita di dati
- [ ] solo il registro ALU
- [ ] solo il Program Counter
- [ ] solo il ready bit del clock

Fonte: `IO_DMA.pdf`

---

### Domanda
Nel passo di attivazione DMA, la CPU:

- [x] fa partire il trasferimento con un bit nel registro di stato/controllo
- [ ] trasferisce tutti i dati manualmente
- [ ] resta obbligatoriamente in busy wait
- [ ] cancella il registro dati

Fonte: `IO_DMA.pdf`

---

### Domanda
Durante un trasferimento elementare DMA, la periferica:

- [x] accede alla memoria e aggiorna puntatore/contatore
- [ ] chiede alla CPU di eseguire ogni istruzione
- [ ] ignora il contatore
- [ ] usa solo il registro PC

Fonte: `IO_DMA.pdf`

---

### Domanda
Nel DMA, quando `Cont = 0`:

- [x] il trasferimento e' finito
- [ ] parte sempre un nuovo trasferimento elementare
- [ ] la CPU entra in busy wait
- [ ] il registro dati viene ignorato

Fonte: `IO_DMA.pdf`

---

### Domanda
Il modo piu' efficace per notificare alla CPU la fine di un trasferimento DMA e':

- [x] generare un interrupt finale
- [ ] busy wait continuo
- [ ] cancellare la memoria
- [ ] disabilitare il bus dati

Fonte: `IO_DMA.pdf`

---

### Domanda
Con DMA, secondo il materiale, la banda passante e':

- [x] massima
- [ ] minima
- [ ] nulla
- [ ] indipendente dal bus

Fonte: `IO_DMA.pdf`

---

### Domanda
Con DMA, la latenza residua e' dovuta principalmente:

- [x] al tempo per ottenere accesso al bus
- [ ] all'esecuzione di una istruzione CPU per ogni dato
- [ ] al busy wait
- [ ] alla mancanza del registro dati

Fonte: `IO_DMA.pdf`

---

### Domanda
Nel corso vengono trattati nel dettaglio i meccanismi di arbitraggio bus del DMA?

- [ ] si', completamente
- [x] no, viene solo indicato che richiedono controllo e complessita aggiuntiva
- [ ] si', ma solo in MIPS assembly
- [ ] no, perche' non servono mai

Fonte: `IO_DMA.pdf`

---

## Interrupt - IOinterruptSel.pdf

### Domanda
Gli interrupt servono principalmente a:

- [x] liberare la CPU dal busy wait
- [ ] obbligare la CPU a interrogare sempre la periferica
- [ ] eliminare il bus
- [ ] sostituire la memoria

Fonte: `IOinterruptSel.pdf`

---

### Domanda
La linea di richiesta interrupt serve a:

- [x] trasmettere alla CPU l'informazione di pronto/richiesta della periferica
- [ ] trasferire direttamente istruzioni MIPS
- [ ] contenere il dato ASCII
- [ ] sostituire il registro dati

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Quando una periferica genera interrupt, la CPU esegue una routine situata:

- [x] in una locazione nota nello spazio riservato al kernel
- [ ] in un registro ALU
- [ ] sempre nello stack utente
- [ ] nel registro dati della periferica

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Quale operazione avviene all'inizio della gestione interrupt?

- [x] salvataggio dello stato della computazione
- [ ] cancellazione della memoria
- [ ] reset obbligatorio della CPU
- [ ] esecuzione di una somma

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Dopo la gestione dell'interrupt, il programma riprende:

- [x] dall'istruzione immediatamente successiva all'ultima eseguita prima dell'interrupt
- [ ] sempre dall'inizio del programma
- [ ] da un indirizzo casuale
- [ ] dal registro dati della periferica

Fonte: `IOinterruptSel.pdf`

---

### Domanda
In un sistema con una sola linea di interrupt, il primo problema e':

- [x] identificare quale periferica ha generato l'interrupt
- [ ] calcolare la somma dei registri
- [ ] modificare il clock
- [ ] disabilitare la memoria

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Con una sola linea di interrupt condivisa, per identificare la periferica la CPU deve:

- [x] controllare i bit di stato nei registri di stato delle periferiche
- [ ] usare sempre DMA
- [ ] leggere il Program Counter
- [ ] ignorare tutte le periferiche

Fonte: `IOinterruptSel.pdf`

---

### Domanda
La vettorizzazione serve a:

- [x] accelerare l'identificazione della periferica che ha generato l'interrupt
- [ ] rallentare la gestione interrupt
- [ ] eliminare il Cause register
- [ ] impedire l'uso del kernel

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Nel meccanismo vettorizzato, la periferica invia:

- [x] un codice identificativo
- [ ] il Program Counter
- [ ] sempre il dato 0
- [ ] il clock della CPU

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Il vettore delle interruzioni contiene:

- [x] gli indirizzi di inizio dei diversi gestori
- [ ] solo dati utente
- [ ] le istruzioni aritmetiche della ALU
- [ ] il registro dati della periferica

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Secondo le slide, MIPS32 ha:

- [x] un unico gestore e usa i bit del Cause register
- [ ] un gestore separato per ogni periferica tramite vettore
- [ ] nessun Cause register
- [ ] solo interrupt non mascherabili

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Il mascheramento permette di:

- [x] disabilitare temporaneamente gli interrupt
- [ ] generare sempre interrupt
- [ ] eliminare il Cause register
- [ ] aumentare il clock

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Senza mascheramento, i bit del Cause register vengono:

- [x] messi in OR
- [ ] sempre ignorati
- [ ] messi in XOR con il PC
- [ ] cancellati

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Nel mascheramento globale, se il bit globale vale 0:

- [x] l'interrupt non viene generato
- [ ] l'interrupt viene sempre generato
- [ ] il Cause register viene cancellato
- [ ] il bus viene disabilitato

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Nel MIPS, secondo le slide, per il mascheramento vengono usati:

- [x] i bit dall'8 al 15 dello Status register
- [ ] il registro ALU
- [ ] il registro dati della periferica
- [ ] il Program Counter

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Le interruzioni non mascherabili servono per:

- [x] situazioni di emergenza
- [ ] trasferimenti aritmetici
- [ ] evitare sempre il kernel
- [ ] sostituire il bus dati

Fonte: `IOinterruptSel.pdf`

---

### Domanda
Rispetto al controllo di programma, la gestione ad interrupt ha generalmente:

- [x] minore banda passante e maggiore latenza
- [ ] maggiore banda passante e minore latenza
- [ ] banda infinita
- [ ] latenza nulla

Fonte: `IOinterruptSel.pdf`

---

## Memory Mapped e controllo di programma - IOmemContrPr.pdf

### Domanda
Nel modello didattico del corso, il bus unico viene usato per:

- [x] memoria e periferiche
- [ ] solo ALU
- [ ] solo clock
- [ ] solo registri floating point

Fonte: `IOmemContrPr.pdf`

---

## Lezione 7 I/O Interrupt DMA 2025

### Domanda
L'I/O e' definito come:

- [x] insieme di architetture e dispositivi per il trasferimento di informazioni da e verso l'elaboratore
- [ ] solo trasferimento tra ALU e registri
- [ ] solo accesso alla cache
- [ ] solo gestione del clock

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
I dispositivi di I/O sono eterogenei per:

- [x] velocita, latenze, sincronizzazione e modalita di interazione
- [ ] solo opcode
- [ ] solo numero di registri CPU
- [ ] solo dimensione della ALU

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Nel corso si considera un bus comune che collega:

- [x] CPU, memoria e periferiche
- [ ] solo ALU e register file
- [ ] solo cache e ALU
- [ ] solo PC e IR

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Il bus dati serve a trasferire:

- [x] dati e istruzioni da e verso dispositivi
- [ ] solo segnali di controllo
- [ ] solo indirizzi
- [ ] solo clock

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Il bus di controllo trasporta:

- [x] informazioni sulle operazioni e sincronizzazione tra dispositivi
- [ ] solo dati
- [ ] solo indirizzi
- [ ] solo codice ASCII

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Il bus degli indirizzi trasporta:

- [x] indirizzi di memoria o di periferica
- [ ] solo dati
- [ ] solo segnali ready
- [ ] solo interrupt acknowledge

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Un vantaggio del bus di sistema comune e':

- [x] elevata flessibilita
- [ ] gestione sempre banale del canale condiviso
- [ ] assenza di periferiche
- [ ] eliminazione della memoria

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Uno svantaggio del bus comune e':

- [x] gestione complessa del canale condiviso
- [ ] impossibilita di trasferire dati
- [ ] assenza del bus indirizzi
- [ ] assenza di bus controllo

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Le interfacce delle periferiche hanno:

- [x] componente hardware e componente software
- [ ] solo ALU
- [ ] solo Program Counter
- [ ] solo clock

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Una interfaccia di periferica contiene:

- [x] registri dati/buffer e registri di stato
- [ ] solo registri floating point
- [ ] solo istruzioni jump
- [ ] solo cache lines

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Nel memory-mapped I/O, i registri della periferica:

- [x] sono mappati in memoria
- [ ] sono sempre dentro la ALU
- [ ] non hanno indirizzo
- [ ] sono accessibili solo con istruzioni branch

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
I registri memory-mapped delle periferiche sono accessibili direttamente da un programma utente?

- [ ] si', sempre
- [x] no, il programma utente deve passare dal sistema operativo
- [ ] solo se usa add
- [ ] solo se usa sub

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Dal punto di vista della CPU, l'accesso a una periferica memory-mapped e' simile a:

- [x] accesso alla memoria, per esempio con lw/sw
- [ ] esecuzione di una somma
- [ ] fetch del clock
- [ ] incremento automatico del PC

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Nel Programmed I/O la periferica ha ruolo:

- [x] passivo
- [ ] autonomo come nel DMA
- [ ] identico alla CPU
- [ ] di interrupt controller

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Nel Programmed I/O la CPU:

- [x] si occupa sia del controllo sia del trasferimento dati
- [ ] non interviene mai
- [ ] usa sempre DMA
- [ ] non legge mai il registro stato

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Lo svantaggio principale del Programmed I/O e':

- [x] CPU bloccata in busy waiting
- [ ] impossibilita di trasferire dati
- [ ] assenza di ready bit
- [ ] assenza di bus dati

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Un interrupt e':

- [x] evento asincrono che interrompe il normale funzionamento del processore
- [ ] istruzione aritmetica
- [ ] registro dati
- [ ] bus indirizzi

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
La periferica avvisa la CPU attivando:

- [x] interrupt request
- [ ] Program Counter
- [ ] ALUOp
- [ ] Data segment

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
La CPU informa la periferica di aver rilevato l'interrupt tramite:

- [x] interrupt acknowledge
- [ ] opcode
- [ ] funct
- [ ] Stack Pointer

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Un vantaggio dell'I/O ad interrupt rispetto al Programmed I/O e':

- [x] la CPU non fa piu' busy waiting
- [ ] la CPU non gestisce mai il trasferimento
- [ ] non serve contesto
- [ ] non serve periferica

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Il DMA e' usato soprattutto quando:

- [x] si trasferiscono velocemente grandi quantita di dati
- [ ] si trasferisce un solo bit raramente
- [ ] si vuole eliminare la memoria
- [ ] si vuole bloccare la CPU in busy wait

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Con DMA la periferica:

- [x] diventa autonoma nell'accesso alla memoria
- [ ] resta completamente passiva
- [ ] non puo' accedere alla memoria
- [ ] sostituisce il clock

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Per DMA servono due registri aggiuntivi per:

- [x] indirizzo di memoria e quantita di dati
- [ ] opcode e funct
- [ ] PC e IR
- [ ] solo ready e busy

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Alla fine del trasferimento DMA, la periferica:

- [x] invia un interrupt alla CPU
- [ ] entra in busy waiting
- [ ] cancella il bus
- [ ] aggiorna il Program Counter utente

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
La banda passante misura:

- [x] quantita di dati trasferiti per unita di tempo
- [ ] tempo tra periferica pronta e trasferimento
- [ ] numero di registri
- [ ] durata del clock

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
La latenza misura:

- [x] tempo tra periferica pronta e dato trasferito
- [ ] quantita di dati per unita di tempo
- [ ] dimensione della ALU
- [ ] numero di istruzioni ISA

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Secondo la lezione, Programmed I/O ha:

- [x] banda alta e latenza minima
- [ ] banda minima e latenza massima
- [ ] banda nulla
- [ ] latenza infinita

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Secondo la lezione, Interrupt I/O ha rispetto al Programmed I/O:

- [x] minor banda passante e maggior latenza
- [ ] maggior banda e minor latenza
- [ ] nessuna operazione aggiuntiva
- [ ] latenza sempre nulla

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Secondo la lezione, DMA ha:

- [x] banda massima e latenza minima
- [ ] banda minima e latenza massima
- [ ] busy waiting obbligatorio
- [ ] nessun accesso alla memoria

Fonte: `Lezione7-IO-Interrupt-2025.pdf`

---

### Domanda
Il bus di sistema e' composto da:

- [x] bus dati, bus controllo, bus indirizzi
- [ ] solo Program Counter e ALU
- [ ] solo cache e clock
- [ ] solo registro dati e registro istruzioni

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Nel modello del corso, la memoria utente arriva fino a:

- [x] `0x7FFFFFFC`
- [ ] `0xFFFF0000`
- [ ] `0x00000000`
- [ ] `0x80000180`

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Memory Mapped I/O significa che:

- [x] i registri della periferica appaiono in memoria
- [ ] la memoria viene eliminata
- [ ] la CPU non usa indirizzi
- [ ] tutte le periferiche usano DMA

Fonte: `IOmemContrPr.pdf`

---

### Domanda
La selezione della periferica si attiva quando:

- [x] sul bus indirizzi compare la combinazione corrispondente al suo indirizzo
- [ ] il bus dati vale sempre zero
- [ ] il clock e' spento
- [ ] la CPU esegue sempre una syscall

Fonte: `IOmemContrPr.pdf`

---

### Domanda
I due registri principali di interfaccia di una periferica sono:

- [x] registro di stato e registro dati
- [ ] PC e IR
- [ ] ALU e control unit
- [ ] registro opcode e funct

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Il registro di stato:

- [x] rappresenta lo stato della periferica ed e' letto dalla CPU
- [ ] contiene sempre il codice macchina
- [ ] e' il Program Counter
- [ ] contiene solo indirizzi di salto

Fonte: `IOmemContrPr.pdf`

---

### Domanda
PCSPIM simula:

- [x] console alfanumerica e tastiera utente
- [ ] hard disk e scheda video reale
- [ ] stampante fisica e scanner
- [ ] solo DMA

Fonte: `IOmemContrPr.pdf`

---

### Domanda
In PCSPIM Receiver e Transmitter sono:

- [x] indipendenti
- [ ] lo stesso dispositivo
- [ ] sempre sincronizzati automaticamente
- [ ] usati solo per DMA

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Un tasto premuto sulla tastiera in PCSPIM:

- [x] non viene automaticamente mostrato sulla console
- [ ] viene sempre stampato automaticamente
- [ ] cancella il Transmitter
- [ ] genera sempre DMA

Fonte: `IOmemContrPr.pdf`

---

### Domanda
L'indirizzo del Receiver Control e':

- [x] `0xFFFF0000`
- [ ] `0xFFFF0004`
- [ ] `0xFFFF0008`
- [ ] `0xFFFF000C`

Fonte: `IOmemContrPr.pdf`

---

### Domanda
L'indirizzo del Receiver Data e':

- [ ] `0xFFFF0000`
- [x] `0xFFFF0004`
- [ ] `0xFFFF0008`
- [ ] `0xFFFF000C`

Fonte: `IOmemContrPr.pdf`

---

### Domanda
L'indirizzo del Transmitter Control e':

- [ ] `0xFFFF0000`
- [ ] `0xFFFF0004`
- [x] `0xFFFF0008`
- [ ] `0xFFFF000C`

Fonte: `IOmemContrPr.pdf`

---

### Domanda
L'indirizzo del Transmitter Data e':

- [ ] `0xFFFF0000`
- [ ] `0xFFFF0004`
- [ ] `0xFFFF0008`
- [x] `0xFFFF000C`

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Nel Receiver Control, il bit 0 indica:

- [x] Ready
- [ ] Interrupt Enable
- [ ] Data
- [ ] Opcode

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Nel Receiver Control, il bit 1 indica:

- [ ] Ready
- [x] Interrupt Enable
- [ ] Data
- [ ] PC

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Il Receiver Data usa:

- [x] i primi 8 bit per il codice ASCII del tasto premuto
- [ ] tutti i 32 bit per il Program Counter
- [ ] solo il bit 31
- [ ] nessun bit

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Il codice in Receiver Data e' valido solo se:

- [x] Ready = 1
- [ ] Ready = 0
- [ ] Interrupt Enable = 0 sempre
- [ ] il bus dati e' scollegato

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Nel Transmitter Control, Ready = 0 significa:

- [x] Transmitter occupato a scrivere il carattere precedente
- [ ] Transmitter pronto a scrivere
- [ ] Receiver ha ricevuto un carattere
- [ ] interrupt sempre abilitati

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Se si scrive in Transmitter Data quando Ready = 0:

- [x] il carattere non viene visualizzato e va perso
- [ ] viene sempre stampato
- [ ] viene salvato automaticamente in coda infinita
- [ ] viene generato DMA

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Nel controllo di programma, se la periferica non e' pronta, la CPU:

- [x] continua a controllare lo stato della periferica
- [ ] esegue DMA
- [ ] ignora sempre la periferica
- [ ] passa automaticamente a interrupt vettorizzato

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Il ciclo in cui la CPU attende controllando continuamente lo stato della periferica e' detto:

- [x] busy wait
- [ ] DMA
- [ ] vettorizzazione
- [ ] cache miss

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Nel controllo di programma, la latenza e' minima perche':

- [x] la CPU controlla continuamente se la periferica e' pronta
- [ ] la CPU non controlla mai la periferica
- [ ] si usa sempre DMA
- [ ] si usa un interrupt non mascherabile

Fonte: `IOmemContrPr.pdf`

---

### Domanda
Nei trasferimenti multipli con controllo di programma servono:

- [x] un ciclo interno di busy wait e un ciclo esterno sui dati
- [ ] solo un registro PC
- [ ] solo DMA
- [ ] nessun controllo di stato

Fonte: `IOmemContrPr.pdf`
