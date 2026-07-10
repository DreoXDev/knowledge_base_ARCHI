# Domande aperte - Input/Output

Fonte: `dispensaIO.pdf`. Affidabilita: alta.

## Spiega cos'e' l'Input/Output

Punti:

- comunicazione tra CPU e periferiche;
- serve un canale di comunicazione;
- CPU e periferiche possono essere molto diverse;
- servono interfacce standard hardware e software;
- la soluzione migliore dipende dal contesto.

---

## Spiega il bus di sistema

Punti:

- collega processore, memoria e periferiche;
- Data Bus: dati e istruzioni;
- Control Bus: tipo di operazione e sincronizzazione;
- Address Bus: indirizzi;
- vantaggi: costo, semplicita, flessibilita;
- svantaggi: bus condiviso, collo di bottiglia, necessita di protocollo di accesso.

---

## Spiega il Memory Mapped I/O

Punti:

- alcuni indirizzi rappresentano registri di periferica;
- registro di stato;
- registro dati;
- CPU usa load/store;
- QTSPIM usa questo modello;
- normalmente accessibile solo al sistema operativo;
- QTSPIM non implementa la separazione tra SO e programmi utente.

---

## Spiega il Programmed I/O

Punti:

- tecnica software;
- CPU controlla stato e trasferimento;
- periferica passiva;
- polling/busy waiting;
- vantaggio: latenza minima;
- svantaggio: CPU occupata e sprecata.

---

## Spiega l'I/O ad interrupt

Punti:

- periferica invia interrupt;
- interrupt = evento asincrono;
- CPU invia acknowledge;
- salvataggio contesto;
- handler/gestore eccezioni;
- trasferimento dati;
- ritorno al programma;
- niente busy waiting;
- overhead e latenza maggiore rispetto al polling secondo la dispensa.

---

## Spiega il DMA

Punti:

- Direct Memory Access;
- hardware dedicato;
- CPU configura trasferimento;
- registri aggiuntivi: indirizzo e quantita;
- periferica/controller trasferisce direttamente da o verso memoria;
- CPU libera;
- completamento tramite interrupt;
- QTSPIM non supporta DMA.

---

## Confronta Programmed I/O, Interrupt I/O e DMA

Punti:

- Programmed I/O: polling, latenza minima, CPU sprecata;
- Interrupt I/O: periferica segnala, niente busy waiting, overhead interrupt, latenza maggiore;
- DMA: trasferimento hardware diretto, CPU libera, banda massima, richiede hardware dedicato.

---

## Spiega banda passante e latenza nell'I/O

Punti:

- banda passante = quantita di dati trasferiti per unita di tempo;
- latenza = tempo tra periferica pronta e dato trasferito;
- Programmed I/O: banda alta e latenza minima, ma CPU occupata;
- Interrupt I/O: banda minore e latenza maggiore per overhead;
- DMA: banda massima e latenza minima secondo la dispensa.

---

## Spiega il terminal device SPIM

Punti:

- SPIM simula una periferica terminal device;
- permette input da tastiera e output su console;
- richiede `Enable Mapped I/O`;
- e' diviso in Receiver e Transmitter;
- Receiver legge caratteri ASCII;
- Transmitter stampa caratteri ASCII;
- sono indipendenti: serve eco esplicito.

---

## Spiega i quattro registri memory-mapped del terminal device

Punti:

- Receiver Control `0xffff0000`;
- Receiver Data `0xffff0004`;
- Transmitter Control `0xffff0008`;
- Transmitter Data `0xffff000c`;
- registri di controllo: ready bit e interrupt enable bit;
- registri dati: 8 bit ASCII;
- Receiver Data valido solo se ready=1;
- scrivere Transmitter Data e' valido solo se Transmitter ready=1.

---

## Spiega il busy wait su Receiver in SPIM

Punti:

- CPU legge Receiver Control;
- isola bit 0 con `andi`;
- se bit 0 = 0, ripete il ciclo;
- se bit 0 = 1, legge Receiver Data;
- lettura di Receiver Data azzera il ready bit;
- poi il programma puo' stampare o salvare il carattere.

---

## Spiega come abilitare interrupt da tastiera in SPIM

Punti:

- abilitare interrupt globali nella CPU con Status bit 0;
- abilitare interrupt mask del Receiver nello Status;
- abilitare interrupt enable bit nel Receiver Control;
- usare `mfc0` e `mtc0` per Status;
- usare `lw/sw` su `0xffff0000` per Receiver Control;
- interrupt effettivo richiede sia abilitazione periferica sia CPU.

---

## Spiega il ruolo dei registri Status e Cause

Punti:

- Status contiene interrupt enable globale;
- Status contiene interrupt mask;
- Status contiene exception level;
- Cause contiene exception type;
- Cause contiene pending interrupt bits;
- CPU viene interrotta solo se interrupt e' pending in Cause e abilitato in Status;
- in interrupt l'exception code e' 0.

---

## Spiega l'esempio di interrupt handler per Receiver

Punti:

- controlla Cause register copiato in `$k0`;
- isola pending interrupt bits;
- verifica se e' interrupt da Receiver;
- disabilita temporaneamente interrupt da Receiver nella periferica;
- disabilita interrupt da Receiver nella CPU;
- legge il carattere da Receiver Data;
- stampa/gestisce il carattere;
- riabilita interrupt a fine handler.

---

## Spiega come si calcola l'uso CPU nei trasferimenti I/O

Punti:

- Programmed I/O: cicli utili per byte/word, tempo periferica, cicli totali disponibili, percentuale;
- Interrupt: interrupt al secondo, cicli per interrupt, rapporto con frequenza CPU;
- DMA: costo setup + interrupt finale, DMA al secondo, cicli CPU usati, rapporto con frequenza CPU;
- risultati tipici: `0,00008%`, `50%`, `0,3%`, `10^-11`, `2%`, `80%`.

---

## Spiega perche' si usa DMA

Punti:

- DMA = Direct Memory Access;
- supera limiti di banda e latenza dell'I/O a interrupt;
- evita busy wait;
- rende periferica autonoma nell'accesso alla memoria;
- utile per trasferimenti veloci di grandi quantita di dati;
- libera la CPU dal trasferimento elementare.

---

## Spiega i registri necessari per DMA

Punti:

- registri base: controllo/stato e dati;
- registri aggiuntivi: indirizzo di memoria e quantita dati;
- sono mappati in memoria;
- servono per sapere dove trasferire e quanti dati trasferire;
- il contatore viene aggiornato durante il trasferimento.

---

## Spiega i quattro passi del DMA

Punti:

- predisposizione: CPU imposta indirizzo e quantita;
- attivazione: CPU avvia trasferimento con un bit di controllo e poi puo' fare altro;
- trasferimento elementare: periferica accede alla memoria, trasferisce dato, aggiorna puntatore e contatore;
- se `Cont > 0`, continua con un altro trasferimento elementare;
- se `Cont = 0`, il trasferimento e' finito;
- interruzione finale: periferica genera interrupt per notificare la fine.

---

## Spiega il problema dell'arbitraggio nel DMA

Punti:

- periferica accede direttamente alla memoria;
- anche la CPU puo' voler accedere alla memoria;
- esempi CPU: fetch istruzione, `lw`, `sw`;
- serve arbitraggio per decidere chi usa il bus;
- nel corso i dettagli non vengono trattati;
- richiede linee di controllo e interfacce piu' complesse.

---

## Spiega perche' il DMA ha banda massima e latenza minima

Punti:

- CPU non esegue istruzioni per ogni trasferimento;
- trasferimento diretto tra periferica e memoria;
- la CPU configura e poi puo' fare altro;
- banda massima perche' non c'e' passaggio continuo attraverso la CPU;
- latenza minima perche' l'unico ritardo rilevante e' ottenere accesso al bus;
- a fine trasferimento si usa interrupt finale.

---

## Spiega perche' si usano gli interrupt

Punti:

- servono a liberare la CPU dal busy wait;
- permettono alla CPU di fare altro mentre la periferica lavora;
- la periferica segnala quando e' pronta;
- richiedono una linea di richiesta interrupt;
- richiedono una leggera complicazione hardware.

---

## Spiega il flusso di gestione di un interrupt

Punti:

- periferica genera interrupt;
- controllo passa automaticamente alla routine nel kernel;
- save dello stato;
- identificazione periferica;
- gestione periferica / trasferimento dati;
- restore dello stato;
- ritorno dall'interrupt con `rfe`;
- ripresa dall'istruzione successiva all'ultima eseguita.

---

## Spiega il problema dell'identificazione della periferica

Punti:

- con una sola linea di interrupt la CPU sa solo che una periferica ha interrotto;
- non sa quale;
- deve controllare i bit di stato delle periferiche;
- questa operazione e' onerosa se le periferiche sono molte;
- la vettorizzazione serve a migliorare questo aspetto.

---

## Spiega la vettorizzazione degli interrupt

Punti:

- la periferica invia un codice identificativo;
- esiste una base del vettore delle interruzioni;
- il codice viene usato come spiazzamento;
- la CPU esegue il gestore a `base_vettore + codice_periferica`;
- il vettore contiene gli indirizzi dei gestori;
- MIPS32 ha un unico gestore e usa i bit del Cause register.

---

## Spiega il mascheramento degli interrupt

Punti:

- serve a disabilitare temporaneamente gli interrupt;
- utile quando non si vuole essere interrotti;
- esempio: mentre si sta gia' gestendo un interrupt;
- mascheramento globale: un bit abilita/disabilita tutti gli interrupt;
- mascheramento per linea: AND tra Cause bit e mask bit;
- in MIPS si usano i bit 8-15 dello Status register;
- esistono interrupt non mascherabili per emergenze.

---

## Spiega perche' l'I/O ad interrupt ha minore banda e maggiore latenza rispetto al controllo di programma

Punti:

- per ogni trasferimento bisogna attraversare piu' codice;
- overhead iniziale;
- passaggio alla routine interrupt;
- save dello stato;
- identificazione periferica;
- gestione;
- restore;
- ritorno;
- quindi il trasferimento richiede piu' tempo.

---

## Spiega il modello di bus di sistema usato nel corso

Punti:

- modello didattico con unico bus;
- usato sia per memoria sia per periferiche;
- composto da bus dati, controllo, indirizzi;
- le architetture reali possono usare gerarchie di bus;
- nel corso ci si limita al modello semplificato.

---

## Spiega il Memory Mapped I/O secondo il modello del corso

Punti:

- i registri della periferica appaiono in memoria;
- ogni registro ha una locazione dedicata;
- lo spazio oltre `0x7FFFFFFC` e' riservato al sistema e usato anche per periferiche;
- accedere a periferiche diventa simile a leggere/scrivere memoria;
- non tutte le architetture usano questo schema.

---

## Spiega come viene selezionata una periferica

Punti:

- la CPU pone un indirizzo sul bus indirizzi;
- ogni periferica ha un circuito di selezione;
- la selezione si attiva solo se la combinazione di bit corrisponde all'indirizzo della periferica;
- solo la periferica selezionata partecipa al trasferimento.

---

## Spiega l'interfaccia di una periferica

Punti:

- CPU comunica con la periferica tramite registri;
- due registri principali: stato e dati;
- registro stato: dice se periferica pronta/occupata;
- registro dati: contiene il dato da leggere o scrivere;
- insieme costituiscono l'interfaccia della periferica.

---

## Spiega l'esempio della stampante

Punti:

- stampante pronta se ha finito di stampare il dato precedente;
- quando pronta scrive 1 nel registro di stato;
- CPU legge registro di stato;
- se trova 1, scrive prossimo carattere nel registro dati;
- dopo la scrittura, stato diventa 0;
- CPU deve attendere che torni a 1.

---

## Spiega le periferiche in PCSPIM

Punti:

- PCSPIM simula tastiera e console;
- tastiera = Receiver;
- console = Transmitter;
- entrambe usano registri memory-mapped;
- servono quattro registri: Receiver Control, Receiver Data, Transmitter Control, Transmitter Data;
- Receiver e Transmitter sono indipendenti;
- un tasto premuto non appare automaticamente su console;
- serve eco esplicito.

---

## Spiega Receiver Control e Receiver Data

Punti:

- Receiver Control usa bit 0 e 1;
- bit 0 Ready;
- bit 1 Interrupt Enable;
- Ready = 1 se e' stato ricevuto un carattere;
- Ready e' a sola lettura;
- Receiver Data usa i primi 8 bit;
- contiene codice ASCII del tasto premuto;
- codice valido solo se Ready = 1;
- dopo lettura di Receiver Data, Ready torna a 0.

---

## Spiega Transmitter Control e Transmitter Data

Punti:

- Transmitter Control usa bit 0 e 1;
- bit 0 Ready;
- bit 1 Interrupt Enable;
- Ready = 1 se puo' inviare un nuovo carattere;
- Ready = 0 se sta ancora scrivendo il carattere precedente;
- Transmitter Data usa i primi 8 bit;
- contiene codice ASCII del carattere da stampare;
- se si scrive quando Ready = 0, il carattere va perso.

---

## Spiega il controllo di programma

Punti:

- tecnica piu' semplice;
- CPU controlla stato periferica;
- se periferica non pronta, CPU continua a controllare;
- se periferica pronta, CPU trasferisce il dato;
- ciclo `READY?`;
- busy wait;
- latenza minima;
- CPU sprecata durante l'attesa.

---

## Spiega i trasferimenti multipli con controllo di programma

Punti:

- spesso bisogna trasferire piu' di un byte;
- si usano due cicli: ciclo interno per attendere ready, ciclo esterno per trasferire tutti i dati;
- bisogna decrementare contatore;
- bisogna incrementare puntatore;
- bisogna testare fine trasferimento;
- il busy wait puo' rendere il metodo inefficiente.

---

## Spiega perche' alcune periferiche sono critiche

Punti:

- periferiche diverse hanno urgenze diverse;
- una stampante e' lenta e spesso non critica;
- un disco puo' generare dati che devono essere letti prima che vengano persi/sovrascritti;
- il controllo di programma non sempre basta;
- servono interrupt o DMA.

---

## Spiega cosa si intende per Input/Output nella lezione 2025-2026

Punti:

- insieme di architetture e dispositivi;
- trasferimento di informazioni da e verso l'elaboratore;
- dispositivi eterogenei per velocita, latenza, sincronizzazione e modalita di interazione;
- necessita di tecniche diverse di gestione.

---

## Spiega il bus di sistema nella lezione 2025-2026

Punti:

- nel corso si usa un bus comune;
- collega CPU, memoria e periferiche;
- contiene dati, indirizzi e segnali di controllo;
- bus dati: dati e istruzioni;
- bus controllo: operazioni e sincronizzazione;
- bus indirizzi: indirizzi memoria/periferica;
- vantaggi: flessibilita, semplicita, basso costo;
- svantaggio: gestione complessa del canale condiviso.

---

## Spiega le periferiche e le interfacce nella lezione 2025-2026

Punti:

- periferiche = dispositivi per I/O;
- collegate tramite bus e/o interfacce;
- interfacce standardizzate;
- componente hardware: controllore;
- componente software: driver;
- interfaccia con registri dati/buffer e registri di stato.

---

## Spiega le periferiche mappate in memoria nella lezione 2025-2026

Punti:

- parte della memoria riservata al sistema e' usata per periferiche;
- ogni periferica ha spazio dedicato e identificatore/indirizzo unico;
- registri dell'interfaccia mappati in memoria;
- non accessibili direttamente da programmi utente;
- utenti passano dal sistema operativo;
- per la CPU accesso simile a memoria, per esempio `lw`/`sw`;
- non tutte le architetture usano questa soluzione.

---

## Spiega i passi semplificati dell'I/O

Punti:

- CPU interroga stato della periferica;
- periferica restituisce stato;
- se pronta, CPU richiede trasferimento;
- CPU invia o riceve dati.

---

## Spiega Programmed I/O nella lezione 2025-2026

Punti:

- periferica passiva;
- CPU controlla e trasferisce;
- CPU predispone controllore periferica;
- CPU interroga registro stato;
- attende ready bit;
- vantaggio: risposta veloce al ready bit;
- svantaggio: CPU bloccata in busy waiting.

---

## Spiega Interrupt Driven I/O nella lezione 2025-2026

Punti:

- interrupt = evento asincrono;
- periferica segnala attenzione sul bus controllo;
- attiva interrupt request;
- CPU se ne accorge, per esempio in fetch;
- CPU invia interrupt acknowledge;
- CPU salva contesto;
- esegue procedura di risposta;
- riprende programma interrotto;
- vantaggio: no busy waiting;
- svantaggio: CPU gestisce ancora trasferimento.

---

## Spiega DMA nella lezione 2025-2026

Punti:

- Direct Memory Access;
- usato per trasferire velocemente grandi quantita di dati;
- periferica autonoma nell'accesso alla memoria;
- CPU non interviene nel trasferimento;
- servono due registri aggiuntivi:
  - indirizzo memoria;
  - quantita dati;
- anche questi registri sono memory-mapped;
- a fine trasferimento periferica invia interrupt.

---

## Confronta le prestazioni delle tre tecniche I/O nella lezione 2025-2026

Punti:

- definire banda passante;
- definire latenza;
- Programmed I/O: banda alta, latenza minima, busy waiting;
- Interrupt I/O: banda minore, latenza maggiore, piu' operazioni da eseguire;
- DMA: banda massima, latenza minima, CPU non esegue istruzioni per il trasferimento.
