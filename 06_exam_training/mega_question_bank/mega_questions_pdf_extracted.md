# Mega question bank - estrazione PDF
Fonte: estrazione automatica da `raw_assets/Mega/**/*.pdf`. Affidabilita: alta per PDF testuali, da verificare dove il testo PDF contiene OCR sporco.
## Domande estratte
### MQ-7BE79E14B9 - numeri_codifica - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 1.

Qual è l'intervallo dei valori rappresentabili in complemento a due su 5 bit?   Scegli un'alternativa:  -15...+16   -15....+15   0...+31   -16...+15   -16...+16   non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-C3614B1BBB - non_classificato - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 2.

Dato il seguente segmento dati, dire quale valore è contenuto all'indirizzo 0x1000801C.   .data 0x10008000  .word 10  .word 21  .word 32  .word 23  .word 40  .word 12  .word 86  .word 72  .word 24  .word 18   Scegli un'alternativa:  non rispondo   86   12   40   nessuna delle altre risposte è corretta   72

Stato soluzione: pending conferma KB ufficiale.

### MQ-C6704377F8 - isa_mips - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 3.

Convertire la seguente istruzione dal formato mnemonico assembly al formato binario:  andi $s0,$a3,2   Scegli un'alternativa:  0011 0000 1111 0000 0000 0000 0000 0010   0011 0101 0101 0110 0000 0000 0000 1000   0011 0000 1100 0101 0000 0000 0000 1100   non rispondo   nessuna delle altre risposte è corretta   0010 0010 0101 0011 0000 0000 0000 0001

Stato soluzione: pending conferma KB ufficiale.

### MQ-30FB535613 - circuiti - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 4.

A quale circuito corrisponde il disegno in figura?   Scegli un'alternativa:  Un latch SR creato con porte NOR   Un latch D creato con porte NOR   Un latch SR creato con porte XOR   non rispondo   Un latch SR creato con porte AND   nessuna delle altre risposte è quella corretta  Domanda 5 Si descriva la differenza tra macchine sequenziali e combinatorie.  (Domanda qui in forma aperta, nel compitino sarà a risposte chiuse)

Stato soluzione: pending conferma KB ufficiale.

### MQ-5ABE4F180C - datapath - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 6.

Con riferimento al register file MIPS32 (si veda figura) si supponga che gli ingressi siano così configurati  ReadRegister1 valga 01000 e ReadRegister2 01001  WriteRegister valga 01001  WriteData abbia valore 0x00000032  Write abbia valore 0   Si consideri inoltre che i valori dei registri siano  $8 = 0x0000001A  $10 = 0x0000001B  $11 = 0x00000009  $9 = 0x00000010   Successivamente al fronte attivo del clock, quando i segnali logici saranno ormai divenuti stabili, che valore si avrà su  ReadD...

Stato soluzione: pending conferma KB ufficiale.

### MQ-5C615B7D82 - numeri_codifica - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 7.

Convertire la seguente istruzione dal formato binario al formato mnemonico assembly:  0000 0001 1000 1101 0001 0000 0010 0010   Scegli un'alternativa:  add $t0,$a0,$s5   nessuna delle altre risposte è corretta   sub $v0,$t5,$t5   non rispondo   add $v0,$t4,$t5   sub $t0,$a0,$s5

Stato soluzione: pending conferma KB ufficiale.

### MQ-DB31127782 - numeri_codifica - aperta
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 8.

Si spieghi per quale motivo in tutte le macchine si usa una codifica degli interi su n bit che consente di rappresentare  numeri che al massimo valgono (2n-1 - 1) invece di una codifica che consente di rappresentare valori fino a (2 n - 1). Nello  scrivere la risposta si inserisca la stringa "eol" ogni volta che si vuole andare a capo.  (Domanda qui in forma aperta, nel compitino sarà a risposte chiuse)

Stato soluzione: pending conferma KB ufficiale.

### MQ-44F9701B1F - assembly_catena - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 9.

Dato il seguente segmento di codice assembly, dire quale valore assume il registro $t0 alla fine della esecuzione.   # ...  li $t0, 5  li $t1, 4  li $t2, 5  li $t3, 4  li $t4, 8  beq $t3, $t1, Else  add $t0, $t1, $t2  j EndIf  Else: sub $t0, $t2, $t3  EndIf: nop  # fine esecuzione   Scegli un'alternativa:  non rispondo   2   10   nessuna delle altre risposte è corretta   1   5  Domanda 10 Due procedure (A e B) sono state assemblate separatamente e i file oggetto risultanti saranno successivam...

Stato soluzione: pending conferma KB ufficiale.

### MQ-9DA94D426F - non_classificato - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 11.

Dato il seguente segmento di codice assembly, dire quale valore assume il registro $v0 alla fine della esecuzione.   .text  main:  li $t0, 21  li $s2, 0x00f00f0f  and $t5, $t0, $s2  sll $v0, $t5, 3  # fine esecuzione   Scegli un'alternativa:  10   20   non rispondo   80   nessuna delle altre risposte è corretta   40

Stato soluzione: pending conferma KB ufficiale.

### MQ-F7A451A32A - assembly_catena - aperta
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 12.

Si descriva la struttura complessiva della catena programmativa che porta da un programma sorgente scritto in un  linguaggio di alto livello a un programma eseguibile caricato in memoria. Si evidenzi in particolare quale componente  svolga la fase iniziale della trasformazione delle etichette simboliche in indirizzi. Nello scrivere la risposta si inserisca la  stringa "eol" ogni volta che si vuole andare a capo.  (Domanda qui in forma aperta, nel compitino sarà a risposte chiuse)

Stato soluzione: pending conferma KB ufficiale.

### MQ-23C04F69E7 - non_classificato - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 13.

Dato il seguente segmento di codice assembly, dire quale valore assume il registro $v0 alla fine della esecuzione.  Attenzione: per risolvere l'esercizio, si supponga che il segmento DATA inizi all'indirizzo 0x10008000 e che il registro  utilizzato per l'accesso contenga lo stesso indirizzo.   .data 0x10008000  .word 0  .word 1  .word 2  .word 3  .word 4   .text  main:  #...  li $t3, 0x10008000  lw $v0, 0x0004($t3)  # fine esecuzione   Scegli un'alternativa:  non rispondo   3   4   0   nessun...

Stato soluzione: pending conferma KB ufficiale.

### MQ-8A3B78D20D - numeri_codifica - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 14.

Convertire la seguente istruzione dal formato mnemonico assembly al formato esadecimale:  lw $s3, 0($t1)   Scegli un'alternativa:  0x8FBF0010   0x8D330000   non rispondo   0x8D340000   nessuna delle altre risposte è corretta   0x8FB00060

Stato soluzione: pending conferma KB ufficiale.

### MQ-C0F19E7C24 - non_classificato - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 15.

Supponendo che i registri contengano i seguenti valori:  $a2 = 0x10008004  $t1 = 0x10008008  $t4 = 0x1000800C  $t7 = 0x10008010  $s2 = 0x10008000  $s7 = 0x10008018  Dire a quale indirizzo di memoria la seguente istruzione salva il valore contenuto nel registro indicato:  sw $s4, 0x1C($t1)   Scegli un'alternativa:  0x1000801C   nessuna delle altre risposte è corretta   0x10008018   0x1000802C   non rispondo   0x10008024

Stato soluzione: pending conferma KB ufficiale.

### MQ-B8AD1F63F3 - isa_mips - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 16.

Il seguente segmento di codice assembly esegue un calcolo su alcuni valori contenuti in un array, attraverso i loro indici.  Dire quale valore assume il registro $v0 alla fine della esecuzione.   .data  array: .word 10, 21, 32, 23, 40, 12, 86, 72, 23, 18, 35, 68, 27, 46, 55  .text  main:  li $v0, 0  li $t1, 1 # primo indice  li $t2, 3 # ultimo indice  loop:  bgt $t1, $t2, endloop # test di uscita  sll $t3, $t1, 2 # una word contiene 4 byte...  lw $t4, array($t3) # accesso al valore nell'array...

Stato soluzione: pending conferma KB ufficiale.

### MQ-A42C0EB004 - non_classificato - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 17.

Data la seguente tabella di verità, qual è la funzione logica in somma di prodotti corrispondente?   Scegli un'alternativa: (NB la linea sopra le lettere si deve intendere spezzata, a negare singole lettere sottostanti)  Non rispondo   ABC+ABC+BBC+ABC+CBA   ABC+BAC+ABC+ABC   Nessuna delle altre risposte è corretta   ABC+ABC+ABC+ABC+ABC

Stato soluzione: pending conferma KB ufficiale.

### MQ-1EA03B9288 - numeri_codifica - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 18.

Con una rappresentazione in virgola fissa di 8bit per rappresentare valori compresi tra 14.4 e 40.0, quale errore di  approssimazione (numero - approssimante) si commette nel rappresentare il numero 37.913?   Scegli un'alternativa:  -0.13   -0.013   0.0013   0.13   nessuna delle altre risposte è corretta   1.3   non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-46BC92E2EB - assembly_catena - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 19.

Si consideri il programma assembly MIPS32 qui sotto. A quante delle label presenti l'assemblatore assocerà  correttamente l'indirizzo?  .data 0x10010000  .text   #qui 11 istruzioni, nessuna pseudoistruzione né definizioni o uso di label  j primaL   secondaL:  #qui 9 istruzioni, nessuna pseudoistruzione né definizioni o uso di label   terzaL:  j secondaL   Scegli un'alternativa:   5   1   nessuna delle altre risposte è corretta   2   3   non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-00CCFDA8F3 - isa_mips - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioPrimoCompitino`, domanda 20.

Il seguente segmento di codice assembly effettua una calcolo su due valori presi da un un array, mediante una  procedura.  Dire quale valore assume il registro $t0 alla fine della esecuzione.   .data  array: .word 10, 21, 32, 23, 40, 12, 86, 72, 23, 18, 35, 68, 27, 46, 55  .text  main:  # Preparazione dei parametri e chiamata della procedura  la $a0, array  li $a1, 0  li $a2, 4  jal procedura  move $t0, $v0 # valore ritornato  # fine esecuzione  li $v0, 10  syscall   # Procedura  procedura:  ...

Stato soluzione: pending conferma KB ufficiale.

### MQ-19D1AD36F9 - cache_memoria - aperta
Fonte: `ARCHI-DI-2021_1-EsempioSecondoCompitino`, domanda 3.

Si descrivano brevemente i vantaggi e gli svantaggi di una architettura con cache rispetto a una architettura senza cache.

Stato soluzione: pending conferma KB ufficiale.

### MQ-9A48A6623E - io_dma_interrupt - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioSecondoCompitino`, domanda 4.

Si spieghi il significato della frase "al termine di un trasferimento ad interruzione di programma viene ripristinato lo stato  della computazione interrotta"  Domanda 5 Si consideri un processore come il MIPS32 con clock a 10MHz, in grado di eseguire tutte le istruzioni del suo ISA in 5  cicli di clock. Questo processore ha una periferica che genera dati da 4byte alla frequenza di 1kHz. Il registro dati della  periferica è pure a 32bit. Supponendo che per arrivare all'istruzione che sposta i...

Stato soluzione: pending conferma KB ufficiale.

### MQ-69669B9911 - io_dma_interrupt - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioSecondoCompitino`, domanda 6.

Con riferimento ai principi di funzionamento dell'I/O visti a lezione, rispetto all'I/O a controllo di programma e ad  Interruzione, la modalita' di I/O in DMA e', tra le altre cose:   Scegli un'alternativa:  nessuna delle altre risposte è corretta   piu' veloce in termini di tempo impiegato per il trasferimento di blocchi di dati   un'alternativa del tutto comparabile in termini di efficienza, economia e prestazioni alle altre tecniche di I/O   piu' economica in termini di componenti elettro...

Stato soluzione: pending conferma KB ufficiale.

### MQ-4338C74F11 - cache_memoria - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioSecondoCompitino`, domanda 7.

Si supponga che un programma impieghi 100 millisecondi per essere eseguito su una macchina sprovvista di cache e  con un tempo di accesso alla memoria RAM di 50 ns. Si supponga di eseguire lo stesso programma su una macchina  con lo stesso tipo di memoria RAM e con una cache con tempo di accesso di 1 ns. Se la hit rate durante l’esecuzione è  0.9, qual è (in prima approssimazione) il tempo di esecuzione del programma? (NB: si assuma che il tempo di  esecuzione del programma dipenda solo dagli...

Stato soluzione: pending conferma KB ufficiale.

### MQ-21B6B8C256 - datapath - aperta
Fonte: `ARCHI-DI-2021_1-EsempioSecondoCompitino`, domanda 9.

Si descrivano gli ingressi della rete Control Unit nel datapath multi - ciclo MIPS32

Stato soluzione: pending conferma KB ufficiale.

### MQ-101EC47661 - eccezioni - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioSecondoCompitino`, domanda 10.

Quali registri generali deve preservare un gestore delle eccezioni MIPS?   Scegli un'alternativa:  tutti i registri generali utilizzati, compreso $at, ma esclusi $k1 e $k0   solo il registro $at   solo i registri $at e $v0   solo i registri $k1 e $k0   i registri generali utilizzati e tutti i registri del Coprocessore 0   solo i registri del Coprocessore 0   non rispondo   nessuna delle altre risposte e' corretta

Stato soluzione: pending conferma KB ufficiale.

### MQ-E62CE0D175 - pipelining - chiusa
Fonte: `ARCHI-DI-2021_1-EsempioSecondoCompitino`, domanda 11.

Con riferimento al seguente insieme di istruzioni:  li $t3,32 # riga 1  la $t4,0x10001100 # riga 2  la $t0,0x80000440 # riga 3   L2: # riga 4  beq $t3,$0,L3 # riga 5   L1: # riga 6  lw $t1,0($t0) # riga 7  li $t2,1 # riga 8  and $t1,$t1,$t2 # riga 9  beq $t1,$0,L1 # riga 10  lw $t1,-4($t0) # riga 11  sw $t1,0($t4) # riga 12   addi $t3,$t3,-1 # riga 13  addi $t4,$t4,4 # riga 14  j L2 # riga 15   L3: # riga 16   Si chiede di specificare cosa viene fatto dalla istruzione alla riga 10.   Scegli u...

Stato soluzione: pending conferma KB ufficiale.

### MQ-21D47DBDDB - io_dma_interrupt - chiusa
Fonte: `ARCHI-RA-1819_Zetaexe_DomandeRagionamento`, domanda 12.

/ ( 6 * 108 ) = 2 / 108 = 2 * 10−8  Banda passante = ( 1 / tempo cicli totali) * 4 byte [ 1 / ( 2 * 10.−8 ) * 4 byte = ( 1/2 * 1/10−8 ) * 4 = ( 1/2 * 108 ) * 4 = 2 * 108 = 200 * 106 = 200 M b/s  Una CPU MIPS esegue 1 istruzione ogni ciclo di clock - Il clock della CPU è di 500 MHz​ /​ / 500 * 106 hertz oppure 5 * 108 hertz - Il device emette al massimo 1 KB/s (1000 byte/s) - Impostare i registri del DMA occupa 10 cicli di clock - Prologo/epilogo del controllo di programma trascurabili Si vuol...

Stato soluzione: pending conferma KB ufficiale.

### MQ-E71F7A7686 - cache_memoria - chiusa
Fonte: `ARCHI-RA-1819_Zetaexe_DomandeRagionamento`, domanda 10.

* [ 1 / (5 * 108 ) ] = 1 / ( 5 * 107 ) = 1/5 * 1/107 = 0, 2 * 10−7 = ( 2 * 10−1 ) * 10−7 = 2 * 10−8  Poi faccio un rapporto dei tempi del controllo di programma con quelli del DMA, ossia: ( 2 * 103 ) / ( 2 * 10−8 ) = 103 * 108 = 1011  Si ha un programma di 1024 byte a un indirizzo 0 ​ x1010 0000 Il programma ha all'interno una serie di cicli che sistemano un array di 1024 byte indirizzato all' indirizzo 0x1010 0000 in due array distinti ai rispettivi indirizzi: 0x1020 0000​ e ​0x1030 3000 La ...

Stato soluzione: pending conferma KB ufficiale.

### MQ-17C24A9F9E - assembly_catena - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 1.

Si descriva il funzionamento del componente "compilatore" della catena programmativa, chiarendo quali siano gli ingressi di  questo componente e quali le uscite prodotte. Si richiede anche di specificare da chi vengano predisposti gli ingressi ed in  quale momento questa predisposizione abbia luogo.

Stato soluzione: pending conferma KB ufficiale.

### MQ-CB4191CA83 - assembly_catena - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 2.

Si descriva il funzionamento del componente "assemblatore" della catena programmativa, chiarendo quali siano gli ingressi  di questo componente e quali le uscite prodotte. Si richiede anche di specificare da chi vengano predisposti gli ingressi ed in  quale momento questa predisposizione abbia luogo.

Stato soluzione: pending conferma KB ufficiale.

### MQ-B7D18E6ED3 - assembly_catena - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 3.

Si descriva il funzionamento del componente "linker" della catena programmativa, chiarendo quali siano gli ingressi di  questo componente e quali le uscite prodotte. Si richiede anche di specificare da chi vengano predisposti gli ingressi ed in  quale momento questa predisposizione abbia luogo.

Stato soluzione: pending conferma KB ufficiale.

### MQ-AD1A76B430 - assembly_catena - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 4.

Si descriva il funzionamento del componente "loader" della catena programmativa, chiarendo quali siano gli ingressi di  questo componente e quali le uscite prodotte. Si richiede anche di specificare da chi vengano predisposti gli ingressi ed in  quale momento questa predisposizione abbia luogo.

Stato soluzione: pending conferma KB ufficiale.

### MQ-B2F5F3D747 - assembly_catena - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 5.

Si descriva il funzionamento del componente "debugger" della catena programmativa, chiarendo quali siano gli ingressi di  questo componente e quali le uscite prodotte. Si richiede anche di specificare da chi vengano predisposti gli ingressi ed in  quale momento questa predisposizione abbia luogo.

Stato soluzione: pending conferma KB ufficiale.

### MQ-0F722142E3 - assembly_catena - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 6.

Si elenchino i cdi una catena programmativa, descrivendo brevemente le funzioni principali che ciascun componente svolge.

Stato soluzione: pending conferma KB ufficiale.

### MQ-92A6CF269A - datapath - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 7.

Si spieghi perch� il circuito "register file" fornisce in uscita il contenuto di due suoi registri contemporaneamente.

Stato soluzione: pending conferma KB ufficiale.

### MQ-2C2BE1F9D5 - circuiti - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 8.

Si descrivano gli ingressi e le uscite di full-adder.

Stato soluzione: pending conferma KB ufficiale.

### MQ-B20AA6A097 - circuiti - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 9.

Si descriva la differenza tra macchine sequenziali e combinatorie.

Stato soluzione: pending conferma KB ufficiale.

### MQ-8E3820C6CC - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 10.

Con riferimento al formalismo grafico per rappresentare macchine a stati finiti, cosa viene rappresentato dagli archi del  grafo?

Stato soluzione: pending conferma KB ufficiale.

### MQ-898C1DC17E - datapath - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 11.

Si spieghi la funzione svolta dal registro CPU chiamato Program Counter.

Stato soluzione: pending conferma KB ufficiale.

### MQ-13B6CFC257 - datapath - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 12.

Si spieghi la funzione svolta dal registro CPU chiamato Instruction Register.

Stato soluzione: pending conferma KB ufficiale.

### MQ-0AA78FA08A - isa_mips - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 13.

Si spieghi la funzione del sottoinsieme dei bit di una istruzione macchina chiamato "codice operativo".

Stato soluzione: pending conferma KB ufficiale.

### MQ-5478F7D679 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 14.

Indicare quali sono le relazioni fra i formati R e J delle istruzioni MIPS ed i seguenti aspetti chiave dell'architettura: numero  di registri accessibili al programmatore e dimensioni della finestra di salto raggiungibile con una istruzione di salto  incondizionato.

Stato soluzione: pending conferma KB ufficiale.

### MQ-118413C118 - assembly_catena - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 15.

Si elenchino i tipici componenti di una catena programmativa, descrivendo brevemente le funzioni principali che ciascun  componente svolge.

Stato soluzione: pending conferma KB ufficiale.

### MQ-1E31839C78 - assembly_catena - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 16.

Si descriva il funzionamento del componente "linker" della catena programmativa, chiarendo quali siano gli ingressi di  questo componente e quali le uscite prodotte. Si richiede anche di specificare da chi vengano predisposti gli ingressi ed in  quale momento questa predisposizione abbia luogo.

Stato soluzione: pending conferma KB ufficiale.

### MQ-25E6695DF0 - isa_mips - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 17.

Nella architettura MIPS la lunghezza in bit di una istruzione � uguale alla dimensione dei registri general purpose della  CPU: questa condizione secondo voi � necessaria? Quali sarebbero vantaggi e svantaggi di modificarla?

Stato soluzione: pending conferma KB ufficiale.

### MQ-908864F43B - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 18.

Si descrivano i vantaggi e gli svantaggi di avere uno stack separato dedicato al kernel.

Stato soluzione: pending conferma KB ufficiale.

### MQ-5D8CF079E5 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 19.

Si descrivano i vantaggi e gli svantaggi di avere pi� di due registri di uso generale dedicati al kernel.

Stato soluzione: pending conferma KB ufficiale.

### MQ-4105B21B96 - io_dma_interrupt - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 20.

Si discuta la correttezza della affermazione "la gestione delle periferiche a controllo di programma consente di gestire  periferiche pi� critiche in termini di latenza e capacit� di trasferimento dati (banda passante) di quelle gestibili con la  tecnica interruzione di programma".

Stato soluzione: pending conferma KB ufficiale.

### MQ-687E907A37 - io_dma_interrupt - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 21.

Si spieghi per quali aspetti la tecnica di ingresso/uscita chiamata accesso diretto alla memoria (DMA) � migliorativa  rispetto alle tecniche controllo di programma ed interruzione di programma.

Stato soluzione: pending conferma KB ufficiale.

### MQ-D4896B73FC - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 22.

Ha senso ipotizzare una architettura di I/O che utilizzi esclusivamente il DMA e non preveda la possibilit� di interrupt?

Stato soluzione: pending conferma KB ufficiale.

### MQ-55A439F8CA - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 23.

Come devono essere gestiti i registri della CPU in caso di interrupt?

Stato soluzione: pending conferma KB ufficiale.

### MQ-DD951F0068 - eccezioni - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 24.

Descrivere quali operazioni effettua l'hardware nella attivazione di un gestore di eccezioni.

Stato soluzione: pending conferma KB ufficiale.

### MQ-23A53F6879 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 25.

Si commenti la correttezza della seguente affermazione: "Il pipeling consente ad un maggiore numero di istruzioni di  raggiungere il completamento, per unit� di tempo, ma non diminuisce il tempo perch� una istruzione venga completata".

Stato soluzione: pending conferma KB ufficiale.

### MQ-252A53E538 - pipelining - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 26.

Si chiarisca se una lunga sequenza di istruzioni, priva di salti condizionati, dia luogo ad una migliore o peggiore  performance in una cpu con pipelining.

Stato soluzione: pending conferma KB ufficiale.

### MQ-4407709C7E - pipelining - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 27.

Si descrivano degli esempi di "data hazards" e si accenni a come questi si potrebbero affrontare, potendo intervenire  sull'hardware della cpu.

Stato soluzione: pending conferma KB ufficiale.

### MQ-4672E09ED9 - datapath - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 28.

Quali sono i principali tipi di segnali che si scambiano datapath e unit� di controllo e a che cosa servono ?

Stato soluzione: pending conferma KB ufficiale.

### MQ-A071A6F09D - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 29.

Se si volessero implementare 64 registri general purpose in una architettura MIPS, che conseguenze ci sarebbero sul  formato delle istruzioni ?

Stato soluzione: pending conferma KB ufficiale.

### MQ-018DE8B878 - cache_memoria - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 30.

Si descrivano i vantaggi e gli svantaggi di avere una cache di primo livello molto grande, ad esempio di alcuni megabyte.

Stato soluzione: pending conferma KB ufficiale.

### MQ-F5A7241391 - pipelining - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 31.

Si descrivano i vantaggi e gli svantaggi di avere cache di primo livello separate per istruzioni e dati in una architettura di  cpu con pipelining.

Stato soluzione: pending conferma KB ufficiale.

### MQ-5550608AE7 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 32.

Si descrivano i vantaggi e gli svantaggi di mantenere sempre in memoria (in una parte della memoria non paginabile) le  page table dei processi piu' utilizzati.

Stato soluzione: pending conferma KB ufficiale.

### MQ-F3B5ABC4B1 - cache_memoria - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 33.

Si descrivano gli approcci chiamati write-through e write-back per la gestione delle scritture in memoria, chiarendo i  vantaggi che ciascun approccio fornisce.

Stato soluzione: pending conferma KB ufficiale.

### MQ-D7032D0853 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 34.

Si motivi la scelta, comune in molti processori, di selezionare il blocco di cache da sostituire in modo casuale.

Stato soluzione: pending conferma KB ufficiale.

### MQ-427AF84F1B - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 35.

Si descriva la necessit� di avere due modi di funzionamento del processore (ad esempio chiamati user e kernel in molti  processori) per garantire la coesistenza di spazi di indirizzamento diversi.

Stato soluzione: pending conferma KB ufficiale.

### MQ-AEB8529745 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 36.

Si spieghi perch� la page table � parte dello stato di un processo.

Stato soluzione: pending conferma KB ufficiale.

### MQ-6C59CB7DBA - cache_memoria - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 37.

Si descriva il funzionamento di una gerachia di memoria che preveda pi� livelli di cache.

Stato soluzione: pending conferma KB ufficiale.

### MQ-C79797B910 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 38.

Si chiarisca il motivo per cui non sia ragionevole usare l'approccio chiamato write-through nei sistemi di memoria virtuale.

Stato soluzione: pending conferma KB ufficiale.

### MQ-DB41E32525 - cache_memoria - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 39.

Si descrivano gli approcci chiamati write-through e write-back per la gestione delle scritture in memoria, chiarendo i  vantaggi che ciascun approccio fornisce.

Stato soluzione: pending conferma KB ufficiale.

### MQ-A8CFF5BB34 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 40.

Si motivi la scelta, comune in molti processori, di selezionare il blocco di cache da sostituire in modo casuale.

Stato soluzione: pending conferma KB ufficiale.

### MQ-EB21953A5F - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 41.

Si descriva la necessit� di avere due modi di funzionamento del processore (ad esempio chiamati user e kernel in molti  processori) per garantire la coesistenza di spazi di indirizzamento diversi.

Stato soluzione: pending conferma KB ufficiale.

### MQ-04D0A72285 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 42.

Si descriva la necessit� di usare un bit di abilitazione / disabilitazione all'accesso in scrittura ad ogni pagina di memoria.

Stato soluzione: pending conferma KB ufficiale.

### MQ-70E3B41973 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 43.

Si spieghi perch� la page table � parte dello stato di un processo.

Stato soluzione: pending conferma KB ufficiale.

### MQ-2E3E52B600 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 44.

Si spieghi la differenza tra salti condizionati ed incondizionati.

Stato soluzione: pending conferma KB ufficiale.

### MQ-B16F0F9907 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 45.

Si spieghi la differenza tra salti assoluti e relativi.

Stato soluzione: pending conferma KB ufficiale.

### MQ-EEE5EB3C68 - isa_mips - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 46.

Si spieghi la differenza, nell'architettura MIPS32, tra i salti incondizionato "j" e quelli "jr".

Stato soluzione: pending conferma KB ufficiale.

### MQ-A5BEAE3D91 - isa_mips - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 47.

Si spieghi perch�, nella architettura MIPS32, i 16 bit del campo immediato di una istruzione "beq" consentano di  identificare una tra 2^18 locazioni di memoria.

Stato soluzione: pending conferma KB ufficiale.

### MQ-1DFEF50550 - isa_mips - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 48.

Si spieghi perch�, nella architettura MIPS32, i 26 bit del campo address di una istruzione "j" consentano di identificare una  tra 2^28 locazioni di memoria.

Stato soluzione: pending conferma KB ufficiale.

### MQ-E9210A1076 - assembly_catena - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 49.

Si spieghi la differenza tra istruzioni macchina e pseudoistruzioni.

Stato soluzione: pending conferma KB ufficiale.

### MQ-2F9FF5F5D4 - pipelining - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 50.

Si descriva cosa si intende per pipeline stall e perch� sia comunemente chiamata "bubble".

Stato soluzione: pending conferma KB ufficiale.

### MQ-10B2380488 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 51.

Si descriva cosa sia la branch prediction ed in quale modo ci� possa effetivamente migliorare la performance.

Stato soluzione: pending conferma KB ufficiale.

### MQ-38FBBB7B8A - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 52.

Si commenti la correttezza della seguente affermazione: "Il pipeling consente ad un maggiore numero di istruzioni di  raggiungere il completamento, per unit� di tempo, ma non diminuisce il tempo perch� una istruzione venga completata".

Stato soluzione: pending conferma KB ufficiale.

### MQ-01F4F2A7C5 - pipelining - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 53.

Si chiarisca se una lunga sequenza di istruzioni, priva di salti condizionati, dia luogo ad una migliore o peggiore  performance in una cpu con pipelining.

Stato soluzione: pending conferma KB ufficiale.

### MQ-0021DC16D9 - pipelining - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 54.

Si descrivano degli esempi di "data hazards" e si accenni a come questi si potrebbero affrontare, potendo intervenire  sull'hardware della cpu.

Stato soluzione: pending conferma KB ufficiale.

### MQ-670BED393C - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 55.

Si descrivano i vantaggi e gli svantaggi di avere una memoria fisica pi� grande dello spazio di indirizzamento virtuale.

Stato soluzione: pending conferma KB ufficiale.

### MQ-A0EA3D799F - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 56.

Si descrivano i vantaggi e gli svantaggi di mantenere sempre in memoria (memoria non paginabile) le page table dei  processi pi� utilizzati.

Stato soluzione: pending conferma KB ufficiale.

### MQ-4C5D53B49E - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 57.

Si descrivano i vantaggi e gli svantaggi di avere pi� di due registri dedicati al kernel.

Stato soluzione: pending conferma KB ufficiale.

### MQ-EFF75B40A5 - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 58.

Si descrivano i vantaggi e gli svantaggi di avere uno stack separato dedicato al kernel.

Stato soluzione: pending conferma KB ufficiale.

### MQ-DD390C194C - non_classificato - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 59.

Si descrivano i vantaggi e gli svantaggi di avere una memoria fisica pi� grande dello spazio di indirizzamento virtuale.

Stato soluzione: pending conferma KB ufficiale.

### MQ-475B43110A - io_dma_interrupt - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 60.

Si descrivano i vantaggi e gli svantaggi di avere pi� gestori delle eccezioni, a indirizzi predeterminati, dedicati a specifiche  classi di eccezioni o interrupt.

Stato soluzione: pending conferma KB ufficiale.

### MQ-EE0E6ED097 - cache_memoria - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 61.

Si descrivano i vantaggi e gli svantaggi di avere una cache di primo livello molto grande, ad esempio di alcuni megabyte.

Stato soluzione: pending conferma KB ufficiale.

### MQ-C64AEBD7C4 - numeri_codifica - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 62.

Si descriva il problema dell'overflow.

Stato soluzione: pending conferma KB ufficiale.

### MQ-4C8CFCEB1B - numeri_codifica - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 63.

Si descrivano le codifiche che conoscete per rappresentare numeri interi positivi e negativi.

Stato soluzione: pending conferma KB ufficiale.

### MQ-C686DA8B81 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 64.

Si abbia un codice di n bit rappresentante un numero x, il cui valore assoluto sia compreso tra 0 e (2^(n-1) - 1). Si  descriva come ottenere il  codice in complemento a 2 rappresentante il numero -x.

Stato soluzione: pending conferma KB ufficiale.

### MQ-359C4A0DA5 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 65.

Si dica a quale prezzo i numeri in virgola mobile consentono di rappresentare valori in un intervallo molto maggiore di  quello consentito da rappresentazioni in virgola fissa.

Stato soluzione: pending conferma KB ufficiale.

### MQ-7FB4C7CE70 - datapath - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 66.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di  controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede la lista di tutte le  istruzioni in cui avviene una scrittura nel register file   non rispondo  tutte le istruzioni R-type (add, and, or, slt, sub)  add, and, lw, or, slt, sub  add, lw, or, sub, sw  tutte meno beq e j

Stato soluzione: pending conferma KB ufficiale.

### MQ-A3FF8F509A - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 67.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di  controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede la lista di tutte le  istruzioni in cui la ALU usa il registro A come sorgente di una delle sue operazioni   tutte meno j  tutte meno beq e j  non rispondo  tutte le istruzioni aritmetico-logiche (add, and, or, sub)  add, and, beq, lw, or, slt, sub

Stato soluzione: pending conferma KB ufficiale.

### MQ-B08DCA57B9 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 68.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di  controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede la lista di tutte le  istruzioni in cui la ALU usa il registro B come sorgente di una delle sue operazioni   non rispondo  tutte meno beq e j  add, and, beq, or, slt, sub  tutte le istruzioni R-type (add, and, or, slt, sub)  add, and, or, sub

Stato soluzione: pending conferma KB ufficiale.

### MQ-3292D92BC6 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 69.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di  controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede la lista di tutte le  istruzioni in cui viene utilizzato il contenuto del registro B   add, and, beq, or, slt, sub, sw  tutte le istruzioni R-type (add, and, or, slt, sub)  non rispondo  tutte meno j, lw e sw  add, and, or, sub

Stato soluzione: pending conferma KB ufficiale.

### MQ-A8F9BA0B9A - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 70.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di  controllo, si supponga di affrontare in modo diverso da quanto visto a lezione il problema di salvare il PC in EPC per la  gestione delle eccezioni. Si supponga di salvare all'inizio di ogni istruzione (fase di fetch) il valore del PC in EPC,  utilizzando hardware apposito, in modo da evitare la sottrazione di 4 necessaria se il salvataggio avviene nelle fasi  successive. Tal...

Stato soluzione: pending conferma KB ufficiale.

### MQ-346965A278 - pipelining - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 71.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di  controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede quali siano le istruzioni  durante la cui realizzazione (fetch + execute) la ALU effettua tre somme.   in nessuna, la ALU non ha pipeline ed effettua una operazione aritmetica per istruzione  non rispondo  add, beq, j, lw, sw  add  add, lw, sw

Stato soluzione: pending conferma KB ufficiale.

### MQ-06F7B681DB - pipelining - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 72.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodit� in figura, e alla relativa logica di  controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede quali siano le istruzioni  durante la cui realizzazione (fetch + execute) la ALU effettua due o pi� somme.   add, lw, sw  tutte le istruzioni   add, beq, lw, sw  non rispondo  in nessuna, la ALU non ha pipeline ed effettua una operazione aritmetica per istruzione

Stato soluzione: pending conferma KB ufficiale.

### MQ-B0B0422203 - pipelining - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 73.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodit� in figura, e alla relativa logica di  controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede quali siano le istruzioni  durante la cui realizzazione (fetch + execute) la ALU effettua due somme ed una sottrazione.   sub, beq, slt  non rispondo  beq, slt  sub, beq  in nessuna, la ALU non ha pipeline ed effettua una operazione aritmetica per istruzione

Stato soluzione: pending conferma KB ufficiale.

### MQ-A1C6086FC2 - pipelining - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 74.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodit� in figura, e alla relativa logica di  controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede quali siano le istruzioni  durante la cui realizzazione (fetch + execute) la ALU effettua esattamente due somme (e non tre).   add, beq, j, lw, sw  and, beq, j, or, slt, sub  in nessuna, la ALU non ha pipeline ed effettua una operazione aritmetica per istruzione  non rispondo  a...

Stato soluzione: pending conferma KB ufficiale.

### MQ-2960D410D4 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 75.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodit� in figura, e alla relativa logica di  controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede quali siano le istruzioni  durante la cui realizzazione (fetch + execute) la ALU effettua una sottrazione.   sub  non rispondo  sub, beq  beq, slt, sub  sub, slt

Stato soluzione: pending conferma KB ufficiale.

### MQ-32AE9F7278 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 76.

Un segnale periodico ha periodo 5*10^(-5) s. Qual e' la frequenza ad esso associata?  1MHz  non rispondo  500Hz  20kHz  0.5MHz  50uHz (u = micro)

Stato soluzione: pending conferma KB ufficiale.

### MQ-8E6C5B57DA - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 77.

Si deve realizzare con dischi da 40GB un file server da 1TB.Quanti dischi sono necessari approssimativamente?  50  non rispondo  25  100  250  10

Stato soluzione: pending conferma KB ufficiale.

### MQ-3710F06AC1 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 78.

Un segnale periodico ha frequenza di 33MHz. Qual e' il suo periodo?  non rispondo  circa 900ms  circa 0.3030ps  circa 30.30ns  circa 33s  circa 303us (u=micro)

Stato soluzione: pending conferma KB ufficiale.

### MQ-5ABAF30682 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 79.

Un server contiene 16GB di memoria RAM suddivisa in 128 moduli. Qual e' la capacita' di ciascun modulo?  512MB  2MB  non rispondo  128MB  128KB  32MB  1024MB

Stato soluzione: pending conferma KB ufficiale.

### MQ-5C682FBC00 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 80.

Si vuole effettuare un backup (copia di sicurezza) di un hard disk contenente 25GB di dati. Si utilizzano CDROM da  700MB. Approssimativamente quanti CDROM occorreranno per il backup?  40  4  400  100  non rispondo  1

Stato soluzione: pending conferma KB ufficiale.

### MQ-C074A2B098 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 81.

Un segnale periodico ha periodo 5s. Qual e' la frequenza ad esso associata?  2Hz  5Hz  0.2Hz   non rispondo  2MHz  0.5Hz

Stato soluzione: pending conferma KB ufficiale.

### MQ-0367CF020A - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 82.

Un segnale periodico ha periodo di 2ns. Qual e' la sua frequenza?  2MHz  5Hz  non rispondo  5GHz  500MHz  50MHz

Stato soluzione: pending conferma KB ufficiale.

### MQ-E99276F6D3 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 83.

Un file server e' condiviso da 16 utenti. Ciascun utente puo' occupare al massimo 1GB di disco. Nel caso peggiore  quanti CDROM da 800MB occorrerebbero per fare un backup completo del disco?  21  98  16  non rispondo  3

Stato soluzione: pending conferma KB ufficiale.

### MQ-48A5ADED70 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 84.

Il numero decimale 23 e' rappresentato dal numero binario:  10111  non rispondo  10101  01111  10110

Stato soluzione: pending conferma KB ufficiale.

### MQ-49125F362B - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 85.

Il numero binario 1101101 e' rappresentato dal numero esadecimale:  0xD5  0x6D  0x2F  non rispondo  0x32

Stato soluzione: pending conferma KB ufficiale.

### MQ-A379016716 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 86.

Si determini il risultato su 8 bit della somma dei seguenti numeri binari in complemento a due: 1111 1100 + 0001  0001.  non rispondo  0000 1111  0111 0000  0001 1001  0000 1101  1110 1100

Stato soluzione: pending conferma KB ufficiale.

### MQ-633542A878 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 87.

Se 100 e 110 sono numeri in complemento a due di tre cifre binarie quanto vale (100 - 110)?  001  110  010  101  non rispondo  il risultato non � rappresentabile con tre cifre

Stato soluzione: pending conferma KB ufficiale.

### MQ-1184588750 - numeri_codifica - chiusa
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 88.

Qual � l'intervallo dei valori rappresentabili in complemento a due su 4 bit?  -7....+7  -7...+8  0...+15  -8...+7  non rispondo  -8...+8

Stato soluzione: pending conferma KB ufficiale.

### MQ-6FD30D3570 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 89.

Se 0111 e 1000 sono numeri in complemento a due di quattro cifre binarie, quanto vale (0111 + 1000)?  0101  il risultato non � rappresentabile con quattro cifre  0000  non rispondo  0001  1111

Stato soluzione: pending conferma KB ufficiale.

### MQ-643A938DAF - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 90.

Se 0111 e 0011 sono numeri in complemento a due di quattro cifre binarie, quanto vale (0111 - 0011)?  il risultato non � rappresentabile con quattro cifre  1000  non rispondo  0001  0100  0101

Stato soluzione: pending conferma KB ufficiale.

### MQ-AB66696F9B - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 91.

Se 0111 e 0011 sono numeri in complemento a due di quattro cifre binarie, quanto vale (0111 + 0011)?  0001  0100  non rispondo  0101  1000  il risultato non � rappresentabile in complemento a due su quattro bit

Stato soluzione: pending conferma KB ufficiale.

### MQ-F76D82C1A5 - numeri_codifica - chiusa
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 92.

Qual � l'intervallo dei valori rappresentabili in complemento a due su 5 bit?  -16...+16  non rispondo  -16...+15   0...+31  -15....+15  -15...+16

Stato soluzione: pending conferma KB ufficiale.

### MQ-BEDD2750C8 - numeri_codifica - chiusa
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 93.

Qual � l'intervallo dei valori rappresentabili in complemento a due su 6 bit?  non rispondo  -31....+31  -32...+32  -31...+32  0...+63  -32...+31

Stato soluzione: pending conferma KB ufficiale.

### MQ-8F5422367A - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 94.

Al massimo quanti caratteri in codifica ASCII possono essere memorizzati in un registro di 32 bit?  1  non rispondo  8  16  32  2  4  64

Stato soluzione: pending conferma KB ufficiale.

### MQ-DDBBBC60A5 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 95.

Sapendo che il codice ASCII del carattere 'a' � 65 decimale, qual � il codice ASCII di 'D' (esadecimale)?  0x0D  0x64  non rispondo  0x44

Stato soluzione: pending conferma KB ufficiale.

### MQ-8BD1BDD330 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 96.

Avendo a disposizione 16 bit, al massimo quanti caratteri in codifica ASCII possono essere memorizzati?  4  non rispondo  1  2  32  16  8  64

Stato soluzione: pending conferma KB ufficiale.

### MQ-D39601BBF2 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 97.

Al massimo quanti caratteri in codifica ASCII possono essere memorizzati in due registri da 32 bit ciascuno?  64  16  8  4  non rispondo  2   1  32

Stato soluzione: pending conferma KB ufficiale.

### MQ-62146C8601 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 98.

Qual � il codice ASCII del carattere 'd' (in binario)?  01000100  non rispondo  01100010  01100100

Stato soluzione: pending conferma KB ufficiale.

### MQ-8E433BAB32 - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 99.

Qual � il codice ASCII del carattere 'd' (in decimale)?  64  non rispondo  68  100

Stato soluzione: pending conferma KB ufficiale.

### MQ-7AE94102EC - numeri_codifica - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 100.

Qual � il codice ASCII del carattere 'd' (in esadecimale)?  0x100  0x68  non rispondo  0x64

Stato soluzione: pending conferma KB ufficiale.

### MQ-B69AE3C716 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 101.

Sia 1 00000001 00000000000000000000001 la rappresentazione IEEE 754 in singola precisione (1 bit di segno, 8 di  esponente, 23 di mantissa) di un numero. Tale numero �:  non rispondo  compreso fra 0 e 1  compreso fra -1 e 0  minore di -1  /div>

Stato soluzione: pending conferma KB ufficiale.

### MQ-6A4EA2A0C5 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 102.

Sia 0 10010000 00000000000000000000000 la rappresentazione IEEE 754 in singola precisione (1 bit di segno, 8 di  esponente, 23 di mantissa) di un numero. Tale numero �:  non rispondo  non ha significato nella codifica IEEE 754  una potenza di 2 negativa  un numero intero positivo

Stato soluzione: pending conferma KB ufficiale.

### MQ-943831D7FC - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 103.

Sia 0 10000000 10000000000000000000000 la rappresentazione IEEE 754 in singola precisione (1 bit di segno, 8 di  esponente, 23 di mantissa) di un numero. Tale numero �:  3  non rispondo  2^(128)  2^(30)+2^(22)

Stato soluzione: pending conferma KB ufficiale.

### MQ-E051CE0988 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 104.

Sia 0 00000001 10000000000000000000000 la rappresentazione IEEE 754 in singola precisione (1 bit di segno, 8 di  esponente, 23 di mantissa) di un numero. Tale numero �:  un numero positivo il cui modulo � molto pi� piccolo di 1  2^(23)+2^(22)  non rispondo  2^(22)

Stato soluzione: pending conferma KB ufficiale.

### MQ-7F53459859 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 105.

Sia 0 10000000 11000000000000000000000 la rappresentazione IEEE 754 in singola precisione (1 bit di segno, 8 di  esponente, 23 di mantissa) di un numero. Tale numero �:  3  minore di 3  non rispondo  maggiore di 3

Stato soluzione: pending conferma KB ufficiale.

### MQ-E2D383F59D - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 106.

Sia 0 10000010 01100000000000000000000 la rappresentazione IEEE 754 in singola precisione (1 bit di segno, 8 di  esponente, 23 di mantissa) di un numero. Tale numero �:  non rispondo  0,375  11  3

Stato soluzione: pending conferma KB ufficiale.

### MQ-0CAD2B1F80 - non_classificato - chiusa
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 107.

Sia 1 01111111 00000000000000000000001 la rappresentazione IEEE 754 in singola precisione (1 bit di segno, 8 di  esponente, 23 di mantissa) di un numero. Tale numero �:  minore di -1  non rispondo  maggiore di -1  -1

Stato soluzione: pending conferma KB ufficiale.

### MQ-7F8A746E86 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 108.

Se una ROM ha un numero di elementi indirizzabili pari a 512 ed ogni elemento � composto da 32 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  Non rispondo  32  128  256  16

Stato soluzione: pending conferma KB ufficiale.

### MQ-CD06D75BFD - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 109.

Se una ROM ha un numero di elementi indirizzabili pari a 1024 ed ogni elemento � composto da 32 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  32  128  Non rispondo  16  256

Stato soluzione: pending conferma KB ufficiale.

### MQ-8804901ED9 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 110.

Se una ROM ha un numero di elementi indirizzabili pari a 2048 ed ogni elemento � composto da 32 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  Non rispondo  16  32  256  128

Stato soluzione: pending conferma KB ufficiale.

### MQ-36938F6159 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 111.

Se una ROM ha un numero di elementi indirizzabili pari a 512 ed ogni elemento � composto da 16 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  128  16  Non rispondo  32  256

Stato soluzione: pending conferma KB ufficiale.

### MQ-1E2D4F788E - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 112.

Se una ROM ha un numero di elementi indirizzabili pari a 256 ed ogni elemento � composto da 16 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  128  256  64  Non rispondo  16

Stato soluzione: pending conferma KB ufficiale.

### MQ-5C79D34127 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 113.

Se una ROM ha un numero di elementi indirizzabili pari a 1024 ed ogni elemento � composto da 16 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  32  Non rispondo  16  256  128

Stato soluzione: pending conferma KB ufficiale.

### MQ-150DE7E6D1 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 114.

Se una ROM ha un numero di elementi indirizzabili pari a 2048 ed ogni elemento � composto da 16 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  256  16  128  Non rispondo  32

Stato soluzione: pending conferma KB ufficiale.

### MQ-C658772A2D - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 115.

Se una ROM ha un numero di elementi indirizzabili pari a m ed ogni elemento � composto da n bit, quanti saranno i  bit in uscita (ampiezza) della ROM?  n x 2^m  2^n   Non rispondo  n  n^m  m

Stato soluzione: pending conferma KB ufficiale.

### MQ-A4301E5496 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 116.

Se una ROM ha un numero di elementi indirizzabili pari a 1024 ed ogni elemento � composto da 16 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  128  Non rispondo  4  256  Nessuna delle altre risposte  32

Stato soluzione: pending conferma KB ufficiale.

### MQ-CA7106EF96 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 117.

Se una ROM ha un numero di elementi indirizzabili pari a 512 ed ogni elemento � composto da 16 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  Non rispondo  2^16  16 x 2^512  16 x 512  512  16

Stato soluzione: pending conferma KB ufficiale.

### MQ-F9B6FCAE42 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 118.

Se una ROM ha un numero di elementi indirizzabili pari a 2^10 ed ogni elemento � composto da 2^5 bit, quanti  saranno i bit in uscita (ampiezza) della ROM?  Non rispondo  10  5  32  10/5  1024

Stato soluzione: pending conferma KB ufficiale.

### MQ-59B19DDE4D - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 119.

Qual � il massimo numero di ingressi che pu� avere un multiplexer con 4 linee di selezione?  Non rispondo  10  48  16  32

Stato soluzione: pending conferma KB ufficiale.

### MQ-4EA5D0F4AF - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 120.

Qual � il massimo numero di linee di ingresso che pu� avere un multiplexer con 5 linee di selezione?  16  32  Non rispondo  48  10

Stato soluzione: pending conferma KB ufficiale.

### MQ-0DE5A3467F - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 121.

Quante linee di selezione sono necessarie in un multiplexer con 12 ingressi?  Non rispondo  6  4  3  5

Stato soluzione: pending conferma KB ufficiale.

### MQ-956BC53618 - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 122.

Quante linee di selezione sono necessarie in un multiplexer con 16 ingressi?  5  Non rispondo  4  6  3

Stato soluzione: pending conferma KB ufficiale.

### MQ-3B4389F87E - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 123.

Quante linee di selezione sono necessarie in un multiplexer con 6 ingressi?  4  6  5  Non rispondo  3

Stato soluzione: pending conferma KB ufficiale.

### MQ-6181999405 - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 124.

Quante linee di selezione sono necessarie in un decoder con 8 linee d uscita?  3  Non rispondo  5  2  4

Stato soluzione: pending conferma KB ufficiale.

### MQ-9BE2707D45 - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 125.

Quante linee di selezione sono necessarie in un decoder con 16 linee di uscita?  5  3  4  Non rispondo  2

Stato soluzione: pending conferma KB ufficiale.

### MQ-E7F39DA52F - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 126.

Il diagramma rappresenta una macchina a stati finiti che:   E' un contatore modulo 4 che si arresta se l'ingresso Y vale 0  non rispondo  ha un numero di bit di uscita superiore al numero di bit di ingresso, quindi deve essere realizzata come macchina  di Mealy  E' un contatore modulo 4 che si azzera se l'ingresso Y vale 0  genera un'uscita Y che resta a 1 per un numero di cicli di clock pari al valore iniziale dell'ingresso X

Stato soluzione: pending conferma KB ufficiale.

### MQ-E444E8571E - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 127.

Il diagramma rappresenta una macchina a stati finiti che:   genera un'uscita X su due bit dipendente dal numero di periodi di clock in cui l'ingresso Y ? rimasto a 1  E' un contatore modulo 4 che si arresta se l'ingresso Y vale 0  non rispondo  E' un contatore modulo 4 che si azzera se l'ingresso Y vale 0  ha un numero di bit di uscita superiore al numero di bit di ingresso, quindi deve essere realizzata come macchina  di Mealy

Stato soluzione: pending conferma KB ufficiale.

### MQ-0CC6038654 - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 128.

Il diagramma rappresenta una macchina a stati finiti che:   non rispondo  E' un contatore modulo 4 che si azzera quando l'ingresso C vale 0  conta (in modulo 4) le transizioni del valore dell'ingresso C  non puo' funzionare correttamente in quanto, se il valore di C rimane fisso, non tutti gli stati vengono percorsi  realizza un contatore up (crescente) o down (decrescente) a seconda del valore dell'ingresso C

Stato soluzione: pending conferma KB ufficiale.

### MQ-8AA1AAE2DE - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 129.

Il diagramma rappresenta una macchina a stati finiti che:   genera un'uscita X su due bit dipendente dal numero di periodi di clock in cui l'ingresso Y � rimasto a 1  mantiene l'uscita a 1 per un numero di periodi di clock determinato dal valore dell'ingresso alla fine di un periodo  con uscita a 0  non rispondo  E' un contatore modulo 4 che si arresta se l'ingresso Y vale 0  non pu� funzionare correttamente in quanto il numero di bit di uscita � superiore al numero di bit di ingresso

Stato soluzione: pending conferma KB ufficiale.

### MQ-36217F79FB - circuiti - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 130.

Il diagramma rappresenta una macchina a stati finiti che:   non rispondo  realizza un contatore che si azzera quando l'ingresso C vale 0  genera in uscita un segnale di clock il cui periodo � doppio di quello dell'ingresso  non puo' funzionare correttamente in quanto alcune transizioni vengono imboccate indipendentemente dal valore  dell'ingresso C  conta in modulo 3 o 4 a seconda del valore del segnale di controllo C

Stato soluzione: pending conferma KB ufficiale.

### MQ-D3B959F033 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 131.

A ciascuna pseudo-istruzione MIPS32 corrisponde:  una o pi� istruzioni macchina  esattamente due istruzioni macchina  non rispondo  nessuna istruzione macchina  esattamente una istruzione macchina

Stato soluzione: pending conferma KB ufficiale.

### MQ-D1608567A2 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 132.

Le pseudo-istruzioni dell'assembly MIPS32 servono anche a:  risparmiare tempo di esecuzione  non rispondo  risparmiare spazio occupato dall'eseguibile in memoria  migliorare le prestazioni del processore  a migliorare la leggibilit� del codice  risparmiare sul numero dei registri usati

Stato soluzione: pending conferma KB ufficiale.

### MQ-FB12DDF024 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 133.

In generale, una pseudo-istruzione  non rispondo  � sempre pi� veloce di una istruzione macchina nativa  richiede sempre pi� memoria di una istruzione macchina nativa  impiega le stesse risorse delle istruzioni in cui viene tradotta  � sempre pi� lenta di una istruzione macchina nativa  richiede sempre meno memoria di una istruzione macchina nativa

Stato soluzione: pending conferma KB ufficiale.

### MQ-B579CD793B - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 134.

Nell'architettura MIPS32 quanti sono i bit presenti in una parola di memoria?  16  non rispondo   8  1  64  5  32  4

Stato soluzione: pending conferma KB ufficiale.

### MQ-5A08C65E53 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 135.

Nell'architettura MIPS32 con quanti bit viene codificata una istruzione?  4  5  16  32  1  non rispondo  8  64

Stato soluzione: pending conferma KB ufficiale.

### MQ-6224FB5806 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 136.

Nell'architettura MIPS32 quanti bit occorrono per specificare un registro generale (specificare = indicare quale  registro, tra i registri presenti nella cpu)?  64  non rispondo  32  8  5  1  4  16

Stato soluzione: pending conferma KB ufficiale.

### MQ-B46DB62B7B - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 137.

Nell'architettura MIPS32 qual � la pi� piccola quantit� di memoria indirizzabile con una singola istruzione macchina  (prescindendo dal fatto che il dato sia allineato o meno)?  1 bit  non rispondo  byte (8 bit)  half-word (16 bit)  word (32 bit)

Stato soluzione: pending conferma KB ufficiale.

### MQ-D11858D8DD - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 138.

Nell'architettura MIPS32 quanti bit sono presenti in un registro general-purpose della cpu?  5  non rispondo  4  32  16  64  8  1

Stato soluzione: pending conferma KB ufficiale.

### MQ-B46FE44BC9 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 139.

Nell'ISA (Instruction Set Architecture) del MIPS32 la lunghezza in bit di una istruzione macchina:  non rispondo  non � fissa, ma dipende dal tipo di istruzione  � costante e pari ad una word (32 bit)  non � fissa, ma dipende dalla dimensione degli argomenti (valori immediati a 16 o 32 bit ecc.)  � costante e pari ad una double word (64 bit)

Stato soluzione: pending conferma KB ufficiale.

### MQ-51C5D0F331 - eccezioni - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 140.

Nella sintassi dell'assembly MIPS32, che cosa rappresenta la stringa "$0"?  la locazione di memoria numero 0  non rispondo  il valore esadecimale 0  il registro generale numero 0  il valore binario 0  quella parte di processore chiamata "coprocessore 0"

Stato soluzione: pending conferma KB ufficiale.

### MQ-F8B86FE299 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 141.

Nell'architettura MIPS32 quanti registri general-purpose sono presenti in cpu?  32  1  5  16  4  non rispondo  64  8

Stato soluzione: pending conferma KB ufficiale.

### MQ-E56DAF421B - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 142.

A quale istruzione simbolica MIPS corrisponde il codice macchina esadecimale 0xad0a0000?  sh $10, 0($8)  sb $8, 0($10)  sw $18, 0($16)  sb $10, 0($8)  non rispondo  sh $8, 0($10)  sw $10, 0($8)

Stato soluzione: pending conferma KB ufficiale.

### MQ-A30418E456 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 143.

Considerando il seguente spezzone di codice si specifichi qual � il valore (in decimale) specificato nei meno  significativi 16 bit dell'istruzione macchina beq:  beq $9, $8, L1  add $16, $16, $16  add $16, $16, $16  j EXIT  L1:  sub $15, $16, $9  EXIT:  ... # altre istruzioni che non ci interessano   non rispondo  16  0  4  3  2  8

Stato soluzione: pending conferma KB ufficiale.

### MQ-AFDB8F21C6 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 144.

A quale codice macchina espresso in esadecimale corrisponde la istruzione simbolica MIPS 'jr $31'?  0x04013ffc  0x03e00008  non rispondo  0x21090004  0x81080004  0x214affff  0x21100001  0xad280000

Stato soluzione: pending conferma KB ufficiale.

### MQ-398A9F1C1C - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 145.

Considerando il seguente spezzone di codice si specifichi qual � il valore (in decimale) specificato nei meno  significativi 16 bit dell'istruzione macchina beq:  beq $9, $8, L1  add $16, $16, $16  L1:  sub $15, $16, $9  ... # altre istruzioni che non ci interessano   2  0  8  non rispondo  1  16

Stato soluzione: pending conferma KB ufficiale.

### MQ-20575149A4 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 146.

A quale istruzione simbolica MIPS corrisponde il codice macchina esadecimale 0x8d090000?  lw $9, 0($8)  sb $9, 0($8)  lw $17, 0($16)  non rispondo  lb $9, 0($8)  sw $9, 0($8)  la $9, 0($8)

Stato soluzione: pending conferma KB ufficiale.

### MQ-FB3F48E6FC - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 147.

A quale codice macchina esadecimale corrisponde la istruzione assembly MIPS "lw $8, 1($9)"?  0x8d280001  0x81080004  0xad280000  0x04013ffc  0x214affff  non rispondo  0x21100001  0x21090004

Stato soluzione: pending conferma KB ufficiale.

### MQ-A87F30079D - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 148.

Considerando il seguente spezzone di codice si specifichi qual � il valore (in esadecimale) specificato nei 26 bit  dell'istruzione j (ipotizzando che l'istruzione beq venga memorizzata all'indirizzo 0x00400000):  beq $9, $8, L1  add $18, $16, $17   j EXIT  L1:  add $16, $17, $18  EXIT:  ... # altre istruzioni che non ci interessano   0x1  0x0100001  non rispondo  0x0400010  0x040000C  0x0100004  0x4  mancando delle informazioni, non � possibile specificare la risposta

Stato soluzione: pending conferma KB ufficiale.

### MQ-E12B57D7E4 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 149.

Dire a quale istruzione macchina MIPS corrisponde il codice macchina esadecimale 0x3c100000  non rispondo  lui $0, 0  jr $31  lui $8, 0  lui $2, 0  lui $16, 0

Stato soluzione: pending conferma KB ufficiale.

### MQ-601BE81C56 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 150.

Considerando il seguente spezzone di codice si specifichi qual � il valore (in esadecimale) specificato nei 26 bit  dell'istruzione j (ipotizzando che l'istruzione beq venga memorizzata all'indirizzo 0x00400000):  beq $9, $8, L1  add $18, $16, $17  j EXIT  L1:  add $16, $17, $18  sub $15, $16, $9  EXIT:  ... # altre istruzioni che non ci interessano   0x8  0x0100002  non rispondo  0x0400010  0x0100005  0x0400014  0x2  mancando delle informazioni, non � possibile specificare la risposta

Stato soluzione: pending conferma KB ufficiale.

### MQ-4A48E580F7 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 151.

Dire a quale istruzione macchina MIPS corrisponde il codice macchina esadecimale 0x3c080002  lui $16, 2  lui $2, 2  jr $31  lui $0, 2  non rispondo  lui $8, 2

Stato soluzione: pending conferma KB ufficiale.

### MQ-6A294C4460 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 152.

Considerando il seguente spezzone di codice si specifichi qual � il valore (in esadecimale) specificato nei 26 bit  dell'istruzione j (ipotizzando che l'istruzione beq venga memorizzata all'indirizzo 0x00400000):  beq $9, $8, L1  add $16, $16, $16  add $16, $16, $16   j EXIT  L1:  sub $15, $16, $9  EXIT:  ... # altre istruzioni che non ci interessano   0x1  0x0400010  non rispondo  mancando delle informazioni, non � possibile specificare la risposta  0x4  0x0100002  0x0400014  0x0100005

Stato soluzione: pending conferma KB ufficiale.

### MQ-341C8936EA - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 153.

Dire a quale istruzione macchina MIPS corrisponde il codice macchina esadecimale 0x21280020  add $8, $9, 20  non rispondo  addi $8, $9, 20  addi $8, $9, 32  ori $8, $9, 32

Stato soluzione: pending conferma KB ufficiale.

### MQ-7B974EB0E3 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 154.

Considerando il seguente spezzone di codice, si specifichi qual � il valore (in decimale) specificato nei meno  significativi 16 bit dell'istruzione macchina beq:  beq $9, $8, L1  add $16, $16, $16  add $16, $16, $16  L1:  sub $15, $16, $9  ... # altre istruzioni che non ci interessano   8  2  non rispondo  16  0  1

Stato soluzione: pending conferma KB ufficiale.

### MQ-0F15211C90 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 155.

Data l'istruzione macchina il cui simbolico � "addi $7, $3, 10", il campo costituito dai bit dal 25 al 21 compresi  avranno valore pari a:  01010  non rispondo  00000  00011  00111

Stato soluzione: pending conferma KB ufficiale.

### MQ-FD0DEF0988 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 156.

Data l'istruzione macchina il cui simbolico � "addu $2, $4, $12", il campo costituito dai bit dal 25 al 21 compresi  avranno valore pari a:  01100  00010  00000  non rispondo  00100

Stato soluzione: pending conferma KB ufficiale.

### MQ-B5B192562D - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 157.

Data l'istruzione macchina il cui simbolico � "subu $3, $5, $13", il campo costituito dai bit dal 25 al 21 compresi  avranno valore pari a:  00101  non rispondo  01101  00011  00000

Stato soluzione: pending conferma KB ufficiale.

### MQ-E212F6AC65 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 158.

Dato il seguente frammento di codice:  .text  main:  li $16, 0li $8, 1  li $17, 5  ciclo:  add $16, $8, $16  addi $8, $8, 1  # istruzione mancante  jr $31   Se al termine del programma i registri hanno i seguenti valori: $8=5, $16=10, quale tra le seguenti � l'istruzione  mancante?  ble $8, $17, ciclo  beq $8, $17, ciclo  non rispondo  bne $8, $17, ciclo  bgt $8, $17, ciclo

Stato soluzione: pending conferma KB ufficiale.

### MQ-0A81A0A782 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 159.

Dato il seguente frammento di codice:  .text  main:  li $16, 0  li $8, 1  li $17, 5  ciclo:  add $16, $8, $16  addi $8, $8, 2  # istruzione mancante  jr $31   Se al termine del programma i registri hanno i seguenti valori: $8=5, $16=4, quale tra le seguenti � l'istruzione  mancante?  non rispondo  bne $8, $17, ciclo  beq $8, $17, ciclo  bge $8, $17, ciclo  bgt $8, $17, ciclo

Stato soluzione: pending conferma KB ufficiale.

### MQ-43F17ED3D0 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 160.

Dato il seguente frammento di codice:  li $10, 2  li $16, 4  ciclo:  bgt $10, $16, fine_ciclo  sw $16, 0($8)  addi $8, $8, 4  addi $10, $10, 3  j ciclo  fine_ciclo:  jr $31   Quante volte viene ripetuta la istruzione "sw"?  quattro volte   una volta  mai  non rispondo  due volte  pi� di quattro volte

Stato soluzione: pending conferma KB ufficiale.

### MQ-F6A90FB36B - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 161.

Dato il seguente frammento di codice:  .text  main:  li $16, 0  li $8, 2  li $17, 6  ciclo:  # istruzione mancante  add $16, $8, $16  addi $8, $8, 2  j ciclo  fine:  jr $31   Se al termine del programma i registri hanno i seguenti valori: $8=2, $16=0, quale tra le seguenti � l'istruzione  mancante?  non rispondo  bge $8, $17, fine  beq $8, $17, fine  bgt $8, $17, fine  bne $8, $17, fine

Stato soluzione: pending conferma KB ufficiale.

### MQ-DA31CAB8DD - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 162.

Dato il seguente frammento di codice:  .text  main:  li $16, 0  li $8, 2  li $17, 6  ciclo:  # istruzione mancante  add $16, $8, $16  addi $8, $8, 2  j ciclofine:  jr $31   Se al termine del programma i registri hanno i seguenti valori: $8=2, $16=0, quale tra le seguenti � l'istruzione  mancante?  blt $8, $17, fine  beq $8, $17, fine  non rispondo  bge $8, $17, fine  bgt $8, $17, fine

Stato soluzione: pending conferma KB ufficiale.

### MQ-0FB66ADC08 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 163.

Dato il seguente frammento di codice:  .text  main:  li $16, 0  li $8, 2  li $17, 6  ciclo:  # istruzione mancante  add $16, $8, $16  addi $8, $8, 2  j ciclofine:  jr $31   Se al termine del programma i registri hanno i seguenti valori: $8=6, $16=6, quale tra le seguenti � l'istruzione  mancante?  bne $8, $17, fine  bgt $8, $17, fine   beq $8, $17, fine  non rispondo  blt $8, $17, fine

Stato soluzione: pending conferma KB ufficiale.

### MQ-9B50E8DCF7 - isa_mips - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 164.

Dato il seguente frammento di codice:  .text  main:  li $16, 0  li $8, 2  li $17, 6  ciclo:  # istruzione mancante  add $16, $8, $16  addi $8, $8, 2  j ciclofine:  jr $31   Se al termine del programma i registri hanno i seguenti valori: $8=6, $16=6, quale tra le seguenti � l'istruzione  mancante?  bgt $8, $17, fine  non rispondo  bne $8, $17, fine  bge $8, $17, fine  blt $8, $17, fine

Stato soluzione: pending conferma KB ufficiale.

### MQ-F44D458AB2 - assembly_catena - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 165.

Una etichetta, in un sorgente assembly, identifica in generale:  una variabile utilizzata dal programma  un registro della macchina  il punto di ingresso di una procedura  non rispondo  una locazione di memoria

Stato soluzione: pending conferma KB ufficiale.

### MQ-1C9E50B230 - assembly_catena - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 166.

Nell'assembler MIPS/SPIM le etichette:  si riferiscono a locazioni di memoria e sono quindi gestite dall'assemblatore  sono istruzioni simboliche e sono quindi gestite dall'assemblatore  sono pseudo-istruzioni e sono quindi gestite dall'assemblatore  sono istruzioni macchina e sono quindi gestite dall'hardware  non rispondo  si riferiscono a registri macchina e sono quindi gestite dall'hardware

Stato soluzione: pending conferma KB ufficiale.

### MQ-57CD1CE303 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 167.

Con riferimento ai principi di funzionamento dell'I/O visti a lezione, rispetto all'I/O a controllo di programma e su  Interruzione, la modalita' di I/O in DMA e', tra le altre cose:  un'alternativa del tutto comparabile in termini di efficienza, economia e prestazioni alle altre tecniche di I/O  piu' efficiente in termini di uso del processore principale  piu' veloce in termini di tempo effettivo impiegato per il trasferimento dati  piu' economica in termini di componenti elettronici richies...

Stato soluzione: pending conferma KB ufficiale.

### MQ-511DBD19B8 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 168.

Con riferimento ai principi di funzionamento dell'I/O visti a lezione, si indichi un motivo plausibile per cui la modalita'  di I/O in DMA e' piu' efficiente rispetto all'I/O a controllo di programma e ad Interruzione:   perche' il DMA e' migliaia di volte piu' veloce della CPU nel trasferire i dati tra Periferiche e Memoria  perche', a differenza della CPU, il DMA non deve effettuare busy wait  perche' il DMA e' migliaia di volte piu' veloce delle altre tecniche nel completare l'I/O  perche'...

Stato soluzione: pending conferma KB ufficiale.

### MQ-07ACBA7EDA - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 169.

Con riferimento ai principi di funzionamento dell'I/O, il DMA richiede una circuiteria apposita, con capacita' di accesso  al bus e alle periferiche e per questo e' tipicamente realizzata da:  un circuito dedicato all'interno della CPU  un pezzo di codice situato nel gestore delle Eccezioni di sistema e attivato dalle Interruzioni delle periferiche  un circuito dedicato all'interno della Memoria principale  un circuito dedicato, concettualmente pensabile interno alla Periferica  non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-3CE6F38FE7 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 170.

Con riferimento ai principi di funzionamento dell'I/O, il processore dopo aver avviato il DMA:  e' libero di proseguire l'esecuzione di programmi  e' costretto a fare polling sulla periferica per verificare se e' pronta, e di conseguenza abilitare e disabilitare il DMA  e' costretto a fare busy wait finche' i dati non sono stati trasferiti  e' costretto a controllare il DMA finche' il trasferimento non e' terminato  non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-4F4952CCE2 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 171.

Con riferimento ai principi di funzionamento dell'I/O, il DMA richiede l'utilizzo di:  piu' tempo di CPU per poter completare il trasferimento dei dati  un set di istruzioni apposite per essere eseguito  meno registri periferica rispetto al controllo di programma  piu' registri periferica rispetto al controllo di programma  non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-78F8342043 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 172.

Con riferimento ai principi di funzionamento dell'I/O, nel caso di I/O Memory Mapped il bit di Ready di una periferica,  fisicamente e' realizzato:  nel registro Status del coprocessore 0  nei circuiti di una periferica di I/O, ma appare come uno dei bit di una specifica locazione dello spazio di  indirizzamento di memoria  nel registro Cause del coprocessore 0  da una word di memoria RAM del sistema e quindi appare come uno dei bit di una normale locazione di memoria  in un registro generale...

Stato soluzione: pending conferma KB ufficiale.

### MQ-F7693F1D2F - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 173.

Con riferimento ai principi di funzionamento dell'I/O, nel caso di I/O Memory Mapped, la CPU puo' fare I/O:  solo con istruzioni del processore riservate all'I/O  solo nel gestore eccezioni  solo con il DMA  accedendo ai registi dati e controllo della periferica come se fossero normali locazioni di memoria  non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-8469D74FE6 - io_dma_interrupt - aperta
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 174.

Con riferimento ai principi di funzionamento dell'I/O, qual e' il vantaggio principale dell'I/O Memory Mapped?  Il set di istruzioni della CPU non deve essere esteso con istruzioni specifiche per accedere ai dispositivi di I/O  Semplifica la circuiteria delle periferiche, che quindi sono piu' economiche  Permette l'I/O su Interruzione, altrimenti impossibile  E' piu' efficiente in termini di velocita' di trasferimento dati con le periferiche  non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-F218CA0A92 - assembly_catena - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 175.

Come noto una chiamata a una procedura richiede lo svolgimento di una serie di passi. Uno di questi e' la  acquisizione delle risorse di memoria sullo stack necessarie per le variabili locali della procedura. Quale insieme di  istruzioni svolge questo compito?  l'assemblatore, a seguito della analisi delle istruzioni della procedura chiamata  il sistema operativo, al momento del trasferimento del controllo dal chiamante al chiamato  non rispondo  l'assemblatore, assegnando una quantita' fissa...

Stato soluzione: pending conferma KB ufficiale.

### MQ-330C571A64 - assembly_catena - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 176.

Come noto una chiamata a una procedura richiede lo svolgimento di una serie di passi. Uno di questi e' il salvataggio  dei parametri per la procedura chiamata in un luogo in cui possano essere letti dalla procedura chiamata. Chi effettua  effettivamente questo salvataggio?  il sistema operativo, al momento del trasferimento del controllo dal chiamante al chiamato  l'assemblatore, a seguito della analisi delle istruzioni della procedura chiamata  il sistema operativo, all'atto della attivazion...

Stato soluzione: pending conferma KB ufficiale.

### MQ-04896865AE - assembly_catena - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 177.

Come noto una chiamata a una procedura richiede lo svolgimento di una serie di passi. Uno di questi e' il salvataggio  dei risultati forniti dalla procedura in un luogo da dove possano essere letti dalla procedura chiamante. Chi effettua  effettivamente questo compito?  il sistema operativo, all'atto della attivazione del programma  il chiamante  non rispondo  l'assemblatore, assegnando una quantita' fissa di memoria a qualunque procedura  il sistema operativo, al momento del trasferimento de...

Stato soluzione: pending conferma KB ufficiale.

### MQ-81D838DC0C - assembly_catena - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 178.

Come noto una chiamata a una procedura richiede lo svolgimento di una serie di passi. Uno di questi e' il  trasferimento del controllo alla procedura chiamata. Chi effettua effettivamente questo compito?  il chiamante  l'assemblatore, a seguito della analisi delle istruzioni della procedura chiamata  la procedura chiamata  il sistema operativo, al momento del trasferimento del controllo dal chiamante al chiamato   il sistema operativo, all'atto della attivazione del programma  non rispondo  l...

Stato soluzione: pending conferma KB ufficiale.

### MQ-380CD4F46C - assembly_catena - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 179.

Come noto una chiamata a una procedura richiede lo svolgimento di una serie di passi. Uno di questi e' il ritorno del  controllo alla procedura chiamante. Chi effettua effettivamente questo compito?  il sistema operativo, all'atto della attivazione del programma  non rispondo  l'assemblatore, a seguito della analisi delle istruzioni della procedura chiamata  la procedura chiamata  il chiamante  l'assemblatore, assegnando una quantita' fissa di memoria a qualunque procedura  il sistema operati...

Stato soluzione: pending conferma KB ufficiale.

### MQ-E1AF069C75 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 180.

Si consideri una procedura A che effettua una chiamata ad una procedura B. La procedura B richiede in ingresso tre  parametri (scalari a 32 bit) e fornisce uno scalare a 32 bit in uscita. La procedura A ha calcolato i valori da passare a  B rispettivamente nei registri $t2, $s0 e $t1. Quali delle seguenti istruzioni permettono il corretto passaggio dei  parametri a B?   move $t2, $a0move $s0, $a2move $t1, $a1   non rispondo   move $a2, $t1move $a0, $t2move $a1, $s0   la $a0, $t2move $a1, $s0l...

Stato soluzione: pending conferma KB ufficiale.

### MQ-051CD32FAC - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 181.

La procedura A, durante la sua esecuzione, chiama la procedura figlia B. La procedura B esegue i suoi compiti senza  chiamare nessuna altra procedura. La procedura B fornisce 1 scalare a 32 bit in uscita.L'interfaccia tra la procedura A  e la procedura B segue le convenzioni di uso dei registri e di passaggio parametri.Indicare quali delle seguenti scelte  sono necessarie per garantire un risultato corretto delle elaborazioni.  non rispondo  la procedura A, al ritorno della chiamata della pro...

Stato soluzione: pending conferma KB ufficiale.

### MQ-F0AB524434 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 182.

La procedura A, durante la sua esecuzione, chiama la procedura figlia B. La procedura B esegue i suoi compiti senza  chiamare nessuna altra procedura. La procedura B richiede 2 parametri in ingresso (scalari a 32 bit) e fornisce 1  scalare a 32 bit in uscita.L'interfaccia tra la procedura A e la procedura B segue le convenzioni di uso dei registri e di  passaggio parametri.Indicare quali delle seguenti scelte sono necessarie per garantire un risultato corretto delle  elaborazioni.  La procedu...

Stato soluzione: pending conferma KB ufficiale.

### MQ-D2AA3D62B9 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 183.

La procedura A, durante la sua esecuzione, chiama la procedura figlia B. La procedura B esegue i suoi compiti senza  chiamare nessuna altra procedura. La procedura B richiede 4 parametri in ingresso (scalari a 32 bit) e fornisce 1  scalare a 32 bit in uscita.L'interfaccia tra la procedura A e la procedura B segue le convenzioni di uso dei registri e di  passaggio parametri.Indicare quali delle seguenti scelte sono necessarie per garantire un risultato corretto delle  elaborazioni.  La procedu...

Stato soluzione: pending conferma KB ufficiale.

### MQ-0CD5EE2357 - eccezioni - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 184.

Quali registri generali deve preservare un gestore delle eccezioni MIPS?  solo il registro $at  solo i registri $at e $v0  i registri generali utilizzati e tutti i registri del Coprocessore 0  solo i registri del Coprocessore 0  solo i registri $k1 e $k0  tutti i registri generali utilizzati, compreso $at, ma esclusi $k1 e $k0  non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-7901A974C5 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 185.

Se il registro Cause assume il valore 0x00000100, quale eccezione si e' verificata?  Overflow Exception  IBE (fetch illegale dalla memoria)  Break Exception  Syscall Exception  non si e' verificata nessuna eccezione  DBE (accesso illegale alla memoria)  Interrupt Exception  AdEL (lettura non allineata da memoria)  AdES (scrittura non allineata in memoria)  non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-8B62CBBBD4 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 186.

Se il registro Cause assume il valore 0x00000018, quale eccezione si e' verificata?  Syscall Exception  Non rispondo  Interrupt Exception  Break Exception  AdEL (lettura non allineata da memoria)  Non si e' verificata nessuna eccezione  Overflow Exception   AdES (scrittura non allineata in memoria)  DBE (accesso illegale alla memoria)  IBE (fetch illegale dalla memoria)

Stato soluzione: pending conferma KB ufficiale.

### MQ-C28D9311F2 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 187.

Se il registro Cause assume il valore 0x00000200, quale eccezione si e' verificata?  DBE (accesso illegale alla memoria)  AdES (scrittura non allineata in memoria)  Break Exception  Syscall Exception  IBE (fetch illegale dalla memoria)  Overflow Exception  Non si e' verificata nessuna eccezione  AdEL (lettura non allineata da memoria)  Interrupt Exception  Non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-4E32351E3D - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 188.

Se il registro Cause assume il valore 0x00000000, quale eccezione si e' verificata?  Syscall Exception  Non si e' verificata nessuna eccezione  Interrupt Exception  AdEL (lettura non allineata da memoria)  IBE (fetch illegale dalla memoria)  Break Exception  Overflow Exception  DBE (accesso illegale alla memoria)  AdES (scrittura non allineata in memoria)  non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-B80DB251AF - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 189.

Se il registro Cause assume il valore 0x00000020, quale eccezione si e' verificata?  Non si e' verificata nessuna eccezione  Interrupt Exception  Syscall Exception  IBE (fetch illegale dalla memoria)  AdES (scrittura non allineata in memoria)  DBE (accesso illegale alla memoria)  Break Exception  Overflow Exception  AdEL (lettura non allineata da memoria)  Non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-688EFA4D4A - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 190.

Se il registro Cause assume il valore 0x00000014, quale eccezione si e' verificata?  AdES (scrittura non allineata in memoria)  Non si e' verificata nessuna eccezione  IBE (fetch illegale dalla memoria)  Overflow Exception  AdEL (lettura non allineata da memoria)  Syscall Exception  Break Exception   Interrupt Exception  DBE (accesso illegale alla memoria)  Non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-61F6F8B7F2 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 191.

Se il registro Cause assume il valore 0x00000030, quale eccezione si e' verificata?  Syscall Exception  DBE (accesso illegale alla memoria)  Non si e' verificata nessuna eccezione  Break Exception  IBE (fetch illegale dalla memoria)  AdEL (lettura non allineata da memoria)  Overflow Exception  Interrupt Exception  AdES (scrittura non allineata in memoria)  Non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-227127CECF - eccezioni - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 192.

Nell'architettura di riferimento MIPS R2000/3000, secondo le convenzioni software utilizzate da PC SPIM, il gestore  delle eccezioni puo' essere collocato:  solo a partire dalla locazione 0x80000180  ovunque nel segmento ktext  ovunque nel segmento kdata  ovunque nel segmento data  ovunque in memoria  ovunque nel segmento text  non rispondo

Stato soluzione: pending conferma KB ufficiale.

### MQ-AC69153EA6 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 193.

Considerando di avere una cache di 16 blocchi di 4 words, a che numero di blocco viene mappato l�indirizzo 64  (indirizzamento al byte) ?  4  8  16  2

Stato soluzione: pending conferma KB ufficiale.

### MQ-0D97FA4E26 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 194.

Considerando di avere una cache di 16 blocchi di 8 words, a che numero di blocco viene mappato l�indirizzo 128  (indirizzamento al byte) ?  0  4  16  2

Stato soluzione: pending conferma KB ufficiale.

### MQ-A6C7A3D760 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 195.

Considerando di avere una cache di 4 blocchi di 8 words, a che numero di blocco viene mappato l�indirizzo 128  (indirizzamento al byte) ?  4  2  0  3

Stato soluzione: pending conferma KB ufficiale.

### MQ-798C45F456 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 196.

Considerando di avere una cache di 8 blocchi di 16 words, a che numero di blocco viene mappato l�indirizzo  256(indirizzamento al byte) ?  4  8  2  6

Stato soluzione: pending conferma KB ufficiale.

### MQ-C40102DBE4 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 197.

Considerando di avere una cache di 8 blocchi di 4 words, a che numero di blocco viene mappato l�indirizzo  64(indirizzamento al byte) ?  4  6  8  2

Stato soluzione: pending conferma KB ufficiale.

### MQ-E541D7D7BC - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 198.

Considerando di avere una cache di 8 blocchi di 8 words, a che numero di blocco viene mappato l�indirizzo 128  (indirizzamento al byte) ?  4  0  16  8

Stato soluzione: pending conferma KB ufficiale.

### MQ-7FEEC31E55 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 199.

Considerando di avere una cache di 8 blocchi di 8 words, a che numero di blocco viene mappato l�indirizzo 64?  8  2  0  4

Stato soluzione: pending conferma KB ufficiale.

### MQ-621A56A536 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 200.

Considerando di avere una cache di 8 blocchi di 8 words, a che numero di blocco viene mappato l�indirizzo 96  (indirizzamento al byte) ?  12  3  6  5

Stato soluzione: pending conferma KB ufficiale.

### MQ-D41AD93C27 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 201.

Data una macchina con 10 CPI per accessi solo in cache, 15 cicli di miss penalty (intesa come tempo di trasferimento  blocco + accesso) e hit probability 0,8, qual e' il numero medio di CPI ?  11  12  20  8

Stato soluzione: pending conferma KB ufficiale.

### MQ-716E1D4E77 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 202.

Data una macchina con 10 CPI per accessi solo in cache, 15 cicli di miss penalty (intesa come tempo di trasferimento  blocco + accesso) e hit probability 0,9, qual e' il numero medio di CPI ?  10,5  11,5  9  22,5

Stato soluzione: pending conferma KB ufficiale.

### MQ-6ADE3F20E2 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 203.

Data una macchina con 10 CPI per accessi solo in cache, 20 cicli di miss penalty (intesa come tempo di trasferimento  blocco + accesso) e hit probability 0,8, qual e' il numero medio di CPI ?  12  8  16  24

Stato soluzione: pending conferma KB ufficiale.

### MQ-8BF0C53F4F - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 204.

Data una macchina con 10 CPI per accessi solo in cache, 25 cicli di miss penalty (intesa come tempo di trasferimento  blocco + accesso) e hit probability 0,85, qual e' il numero medio di CPI ?  13,75  8,5  12,25  29,75

Stato soluzione: pending conferma KB ufficiale.

### MQ-0765A647B2 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 205.

Data una macchina con 2.2 GHz di frequenza di clock, 10 CPI per accessi solo in cache, 15 cicli di miss penalty  (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,8, qual e' velocit� media in istruzioni/sec?  circa 226.2 milioni  25 milioni  200 milioni  75 milioni

Stato soluzione: pending conferma KB ufficiale.

### MQ-D494F32424 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 206.

Data una macchina con 450 MHz di frequenza di clock, 15 CPI per accessi solo in cache, 25 cicli di miss penalty  (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,7, qual e' velocit� media in istruzioni/sec?  75 milioni  circa 26.2 milioni  25 milioni  10 milioni

Stato soluzione: pending conferma KB ufficiale.

### MQ-FFE292BE8B - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 207.

Data una macchina con 5 CPI per accessi solo in cache, 10 cicli di miss penalty (intesa come tempo di trasferimento  blocco + accesso) e hit probability 0,3, qual e' il numero medio di CPI ?  8,5  1,5  3,5  4,5

Stato soluzione: pending conferma KB ufficiale.

### MQ-56A6AF6B58 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 208.

Data una macchina con 5 CPI per accessi solo in cache, 20 cicli di miss penalty (intesa come tempo di trasferimento   blocco + accesso) e hit probability 0,65, qual e' il numero medio di CPI ?  10,25  16,25  12  3,25

Stato soluzione: pending conferma KB ufficiale.

### MQ-DEF56D9746 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 209.

Data una macchina con 5 CPI per accessi solo in cache, 25 cicli di miss penalty (intesa come tempo di trasferimento  blocco + accesso) e hit probability 0,5, qual e' il numero medio di CPI ?  16  15  12,5  2,5

Stato soluzione: pending conferma KB ufficiale.

### MQ-A0B4196905 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 210.

Data una macchina con 600 MHz di frequenza di clock, 10 CPI per accessi solo in cache, 20 cicli di miss penalty  (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,8, qual e' velocit� media in istruzioni/sec?  100 milioni  circa 30.5 milioni  75 milioni  50 milioni

Stato soluzione: pending conferma KB ufficiale.

### MQ-B494956250 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 211.

Data una macchina con 700 MHz di frequenza di clock, 5 CPI per accessi solo in cache, 10 cicli di miss penalty (intesa  come tempo di trasferimento blocco + accesso) e hit probability 0,6, qual e' velocit� media in istruzioni/sec?  100 milioni  circa 120.6 milioni  75 milioni  25 milioni

Stato soluzione: pending conferma KB ufficiale.

### MQ-F9A1C5AB56 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 212.

Data una macchina con 750 MHz di frequenza di clock, 5 CPI per accessi solo in cache, 30 cicli di miss penalty (intesa  come tempo di trasferimento blocco + accesso) e hit probability 0,6, qual e' velocit� media in istruzioni/sec?  25 milioni  50 milioni  circa 80 milioni  75 milioni

Stato soluzione: pending conferma KB ufficiale.

### MQ-CBB17FABC3 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 213.

Data una macchina con 800 MHz di frequenza di clock, 10 CPI per accessi solo in cache, 30 cicli di miss penalty  (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,7, qual e' velocit� media in istruzioni/sec?  25 milioni  100 milioni  circa 50 milioni  75 milioni

Stato soluzione: pending conferma KB ufficiale.

### MQ-48A6B12D12 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 214.

Data una macchina con 800 MHz di frequenza di clock, 5 CPI per accessi solo in cache, 15 cicli di miss penalty (intesa  come tempo di trasferimento blocco + accesso) e hit probability 0,7, qual e' velocit� media in istruzioni/sec?   circa 94.2 milioni  135 milioni  75 milioni  100 milioni

Stato soluzione: pending conferma KB ufficiale.

### MQ-5DFAF6991B - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 215.

Data una macchina con 800 MHz di frequenza di clock, 5 CPI per accessi solo in cache, 20 cicli di miss penalty (intesa  come tempo di trasferimento blocco + accesso) e hit probability 0,8, qual e' velocit� media in istruzioni/sec?  100 milioni  circa 42 milioni  75 milioni  25 milioni

Stato soluzione: pending conferma KB ufficiale.

### MQ-8DEA426181 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 216.

Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 2 word. Se la cache parte vuota e si esegue 2  volte un loop che utilizza le locazioni di memoria 5, 2, 3, 4, 4, quanti miss ci saranno ?  2  5  9  4

Stato soluzione: pending conferma KB ufficiale.

### MQ-10B0145D68 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 217.

Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 2 word. Se la cache parte vuota e si esegue 6  volte un loop che utilizza le locazioni di memoria 7, 5, 6, 4, 7 (indirizzamento alla word, non al byte), quanti miss ci  saranno ?  2  12  6  0

Stato soluzione: pending conferma KB ufficiale.

### MQ-449825B1A4 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 218.

Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 4 word. Se la cache parte vuota e si esegue 3  volte un loop che utilizza le locazioni di memoria 6, 9, 11, 14, 1 (indirizzamento alla word, non al byte), quanti miss  ci saranno ?  12  9  0  4

Stato soluzione: pending conferma KB ufficiale.

### MQ-2345C0D03E - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 219.

Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 4 word. Se la cache parte vuota e si esegue 8  volte un loop che utilizza le locazioni di memoria 6, 4, 11, 15, 5 (indirizzamento alla word, non al byte), quanti miss  ci saranno ?  24  3  8  0

Stato soluzione: pending conferma KB ufficiale.

### MQ-E5E3B07333 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 220.

Si supponga di avere una cache a mappaggio diretto con 8 blocchi da 2 word. Se la cache parte vuota e si esegue 7   volte un loop che utilizza le locazioni di memoria 7, 9, 12, 2, 6 (indirizzamento alla word, non al byte), quanti miss ci  saranno ?  4  21  0  9

Stato soluzione: pending conferma KB ufficiale.

### MQ-B3CBF396A4 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 221.

Si supponga di avere una cache a mappaggio diretto con 8 blocchi da 4 word. Se la cache parte vuota e si esegue 11  volte un loop che utilizza le locazioni di memoria 7, 4, 18, 31, 16 (indirizzamento alla word, non al byte), quanti miss  ci saranno ?  16  6  9  3

Stato soluzione: pending conferma KB ufficiale.

### MQ-EAFDD39A45 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 222.

Si supponga di avere una cache a mappaggio diretto con 8 blocchi da 4 word. Se la cache parte vuota e si esegue 9  volte un loop che utilizza le locazioni di memoria 4, 29, 24, 27, 6 (indirizzamento alla word, non al byte), quanti miss  ci saranno ?  0  9  5  3

Stato soluzione: pending conferma KB ufficiale.

### MQ-BF99469220 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 223.

Si supponga di avere una cache a mappaggio diretto con 8 blocchi da 8 word. Se la cache parte vuota e si esegue 10  volte un loop che utilizza le locazioni di memoria 58, 26, 31, 17, 42 (indirizzamento alla word, non al byte), quanti  miss ci saranno ?  5  20  9  4

Stato soluzione: pending conferma KB ufficiale.

### MQ-7B04B9DED3 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 224.

Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da 0x00100000 a  0x0010007FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio diretto con 16 blocchi da 4  word; se la cache, inizialmente vuota, alloca sulla scrittura e adotta una politica di write-back, quanti write-back ci  saranno dopo aver scritto tutto il vettore?  120  2048  112  512  8

Stato soluzione: pending conferma KB ufficiale.

### MQ-3D9154A4D1 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 225.

Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da 0x001000000 a  0x001003FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio diretto con 16 blocchi da 8 word;  se la cache, inizialmente vuota, alloca sulla scrittura e adotta una politica di write-back, quanti write-back ci saranno  dopo aver scritto tutto il vettore?  15  96  128   16  64

Stato soluzione: pending conferma KB ufficiale.

### MQ-A92B9A1561 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 226.

Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da 0x01000000 a  00100007FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio diretto con 8 blocchi da 8 word;  se la cache, inizialmente vuota, alloca sulla scrittura e adotta una politica di write-back, quanti write-back ci saranno  dopo aver scritto tutto il vettore?  nessuno  56  15  1024  64

Stato soluzione: pending conferma KB ufficiale.

### MQ-99DAC9DD4C - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 227.

Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da 0x10000000 a  0x100003FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio diretto con 8 blocchi da 4 word;  se la cache, inizialmente vuota, alloca sulla scrittura e adotta una politica di write-back, quanti write-back ci saranno  dopo aver scritto tutto il vettore?  512  72  24  56  nessuno

Stato soluzione: pending conferma KB ufficiale.

### MQ-51F9B80974 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 228.

Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da 0x10010000 a  0x10010FFF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio diretto con 8 blocchi da 4 word;  se la cache, inizialmente vuota, alloca sulla scrittura e adotta una politica di write-back, quanti write-back ci saranno  dopo aver scritto tutto il vettore?  128  248  504  nessuno  15

Stato soluzione: pending conferma KB ufficiale.

### MQ-0FD899A21A - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 229.

Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da 0x10100000 a  0x101001FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio diretto con 16 blocchi da 4 word;  se la cache, inizialmente vuota, alloca sulla scrittura e adotta una politica di write-back, quanti write-back ci saranno  dopo aver scritto tutto il vettore?  64  15  8  16  nessuno

Stato soluzione: pending conferma KB ufficiale.

### MQ-394804C1FF - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 230.

Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da 0x10101000 a  0x101011FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio diretto con 16 blocchi da 8 word;  se la cache, inizialmente vuota, alloca sulla scrittura e adotta una politica di write-back, quanti write-back ci saranno  dopo aver scritto tutto il vettore?  nessuno  16   64  496  8

Stato soluzione: pending conferma KB ufficiale.

### MQ-B7F6459554 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 231.

Data una memoria virtuale da 1 Gbyte, pagine da 4 kbyte ed indirizzamento fisico a 28 bit, che percentuale del  numero totale di pagine virtuali puo' stare fisicamente in memoria?  50%  80%  40%  25%  12.5%

Stato soluzione: pending conferma KB ufficiale.

### MQ-01FB508460 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 232.

Data una memoria virtuale da 10 Gbyte, pagine da 2 kbyte ed indirizzamento fisico a 33 bit, che percentuale del  numero totale di pagine virtuali puo' stare fisicamente in memoria?  40%  12.5%  80%  50%  25%

Stato soluzione: pending conferma KB ufficiale.

### MQ-66794E5F61 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 233.

Data una memoria virtuale da 10 Gbyte, pagine da 3 kbyte ed indirizzamento fisico a 32 bit, che percentuale del  numero totale di pagine virtuali puo' stare fisicamente in memoria?  50%  40%  25%  12.5%  80%

Stato soluzione: pending conferma KB ufficiale.

### MQ-F8950209A4 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 234.

Data una memoria virtuale da 4 Gbyte, pagine da 12 kbyte ed indirizzamento fisico a 30 bit, che percentuale del  numero totale di pagine virtuali puo' stare fisicamente in memoria?  40%  12.5%  25%  80%  50%

Stato soluzione: pending conferma KB ufficiale.

### MQ-A4BD17847E - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 235.

Data una memoria virtuale da 4 Gbyte, pagine da 4 kbyte ed indirizzamento fisico a 30 bit, che percentuale del  numero totale di pagine virtuali puo' stare fisicamente in memoria?  50%  80%  40%  12.5%  25%

Stato soluzione: pending conferma KB ufficiale.

### MQ-1369887FF9 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 236.

Data una memoria virtuale da 8 Gbyte, pagine da 2 kbyte ed indirizzamento fisico a 32 bit, che percentuale del  numero totale di pagine virtuali puo' stare fisicamente in memoria?  25%  80%  50%  40%  12.5%

Stato soluzione: pending conferma KB ufficiale.

### MQ-D48F378973 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 237.

Data una memoria virtuale da 8 Gbyte, pagine da 3 kbyte ed indirizzamento fisico a 30 bit, che percentuale del  numero totale di pagine virtuali puo' stare fisicamente in memoria?  25%  40%  50%  12.5%  80%

Stato soluzione: pending conferma KB ufficiale.

### MQ-8AB36053BC - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 238.

Data una memoria virtuale da 8 Gbyte, pagine da 4 kbyte ed indirizzamento fisico a 32 bit, che percentuale del  numero totale di pagine virtuali puo' stare fisicamente in memoria?  25%  12.5%  80%  40%  50%

Stato soluzione: pending conferma KB ufficiale.

### MQ-319176093C - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 239.

Dove risiede la Page Table di un processo attivo?  nella memoria principale  Non rispondo  nei registri interni alla CPU  nella cache  nella memoria di massa

Stato soluzione: pending conferma KB ufficiale.

### MQ-5217E484DC - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 240.

E' possibile gestire una Page Table senza nessun aiuto da parte dell'architettura hw?  No, perche' ci vuole troppo tempo  Si', usando una inverted page-tablE  S�, a condizione di non utilizzare il TLB  Non rispondo  No, perche' occorre comunque accorgersi della Page Fault

Stato soluzione: pending conferma KB ufficiale.

### MQ-2B7B43912C - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 241.

In un meccanismo di memoria virtuale le pagine sono gestite via software perche�:  Non rispondo  l�hardware si deve occupare della cache  la miss penalty alta giustifica l�utilizzo di algoritmi complessi  migliora il tempo di accesso ai dati  gestire la memoria via hardware e' troppo oneroso

Stato soluzione: pending conferma KB ufficiale.

### MQ-FEB15C488C - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 242.

In una memoria virtuale si puo' usare un meccanismo di scrittura write-through?  No, non si usa per ragioni di prestazioni  Si, e' l'unico meccanismo utilizzabile  Non rispondo  Si, e' un'alternativa al piu' performante ma piu' costoso write-back  No, non si puo' mai usare perche' non lo si puo' implementare

Stato soluzione: pending conferma KB ufficiale.

### MQ-2A90DABB78 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 243.

Nel mapping da memoria virtuale a fisica, sapendo che la page table ha entry da 18 bit senza contare i bit di valid,  dirty ecc, e sapendo che la page size e' di 4 kbyte, quanto e' grande la memoria fisica?  2 Gbyte  8 Gbyte  1 Gbyte  4 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-E75DE08A8C - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 244.

Nel mapping da memoria virtuale a fisica, sapendo che la page table ha entry da 18 bit senza contare i bit di valid,  dirty ecc, e sapendo che la page size e' di 8 kbyte, quanto e' grande la memoria fisica?  2 Gbyte  8 Gbyte  4 Gbyte  1 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-F6002617B2 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 245.

Nel mapping da memoria virtuale a fisica, sapendo che la page table ha entry da 20 bit senza contare i bit di valid,  dirty ecc, e sapendo che la page size e' di 1 kbyte, quanto e' grande la memoria fisica?  4 Gbyte  2 Gbyte  8 Gbyte  1 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-9F3098CDB2 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 246.

Nel mapping da memoria virtuale a fisica, sapendo che la page table ha entry da 20 bit senza contare i bit di valid,  dirty ecc, e sapendo che la page size e' di 4 kbyte, quanto e' grande la memoria fisica?  8 Gbyte  4 Gbyte  1 Gbyte  2 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-D0974308CD - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 247.

Nel mapping da memoria virtuale a fisica, sapendo che la page table ha entry da 20 bit senza contare i bit di valid,  dirty ecc, e sapendo che la page size e' di 8 kbyte, quanto e' grande la memoria fisica?  4 Gbyte  2 Gbyte  8 Gbyte  1 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-C97749E291 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 248.

Nel mapping da memoria virtuale a fisica, sapendo che la page table ha entry da 21 bit senza contare i bit di valid,  dirty ecc, e sapendo che la page size e' di 2 kbyte, quanto e' grande la memoria fisica?  4 Gbyte  8 Gbyte  2 Gbyte  1 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-BD259802EB - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 249.

Nel mapping da memoria virtuale a fisica, sapendo che la page table ha entry da 22 bit senza contare i bit di valid,  dirty ecc, e sapendo che la page size e' di 1 kbyte, quanto e' grande la memoria fisica?  4 Gbyte  2 Gbyte  8 Gbyte  1 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-47451555B2 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 250.

Nel mapping da memoria virtuale a fisica, sapendo che la page table ha entry da 22 bit senza contare i bit di valid,  dirty ecc, e sapendo che la page size e' di 2 kbyte, quanto e' grande la memoria fisica?  1 Gbyte  8 Gbyte  4 Gbyte  2 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-1F4AD92802 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 251.

Ogni volta che c'e' una Page Fault c'e' stato anche un TLB miss?  No, perche' la pagina potrebbe essere in memoria  Si, per arrivare a una page fault bisogna per prima cosa che la traduzione non sia presente nella TLB  Non rispondo  No, perche' la traduzione potrebbe essere stata presente nella TLB ma non nella Page Table  Si, una page fault genera anche automaticamente un TLB miss

Stato soluzione: pending conferma KB ufficiale.

### MQ-7FABC9B6F2 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 252.

Quale delle seguenti propriet� viene garantita da un�implementazione efficace della sicurezza nell�ambito della  memoria virtuale?  Non rispondo  Un processo utente puo' modificare la page table solo in kernel mode  Ogni processo puo' accedere solo allo spazio a lui assegnato  Ogni processo puo' leggere lo spazio degli altri processi solo in kernel mode  Un processo puo' modificare la page table solo se il sistema operativo non e' gia' in kernel mode

Stato soluzione: pending conferma KB ufficiale.

### MQ-F92E903C8D - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 253.

Quanto e' grande la Page Table di una macchina con indirizzo virtuale di 32 bit e pagine da 1 kbyte, se ogni riga della  tabella e' di 32 bit ?  16 Mbyte  4 Mbyte  2 Mbyte  32 Mbyte  1 Mbyte  8 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-3AB6312B25 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 254.

Quanto e' grande la Page Table di una macchina con indirizzo virtuale di 32 bit e pagine da 2 kbyte, se ogni riga della  tabella e' di 32 bit ?  4 Mbyte  1 Mbyte  2 Mbyte  32 Mbyte  8 Mbyte  16 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-18D0616698 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 255.

Quanto e' grande la Page Table di una macchina con indirizzo virtuale di 32 bit e pagine da 8 kbyte, se ogni riga della  tabella e' di 16 bit ?  4 Mbyte  1 Mbyte  32 Mbyte  8 Mbyte  2 Mbyte  16 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-3F4508A8AF - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 256.

Quanto e' grande la Page Table di una macchina con indirizzo virtuale di 32 bit e pagine da 8 kbyte, se ogni riga della  tabella e' di 32 bit ?  1 Mbyte  2 Mbyte  32 Mbyte  8 Mbyte  4 Mbyte  16 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-967F4712EE - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 257.

Quanto e' grande la Page Table di una macchina con indirizzo virtuale di 34 bit e pagine da 1 kbyte, se ogni riga della  tabella e' di 32 bit ?  2 Mbyte  8 Mbyte  32 Mbyte  16 Mbyte  1 Mbyte  64 Mbyte  4 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-FFF0974DEC - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 258.

Quanto e' grande la Page Table di una macchina con indirizzo virtuale di 34 bit e pagine da 2 kbyte, se ogni riga della  tabella e' di 32 bit ?  4 Mbyte  8 Mbyte  1 Mbyte  16 Mbyte  32 Mbyte  2 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-350A8F7C16 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 259.

Quanto e' grande la Page Table di una macchina con indirizzo virtuale di 34 bit e pagine da 4 kbyte, se ogni riga della  tabella e' di 32 bit ?  2 Mbyte  8 Mbyte  32 Mbyte  16 Mbyte  1 Mbyte  4 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-641893C0D9 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 260.

Quanto e' grande la Page Table di una macchina con indirizzo virtuale di 34 bit e pagine da 8 kbyte, se ogni riga della  tabella e' di 32 bit ?  8 Mbyte  8 Mbyte  2 Mbyte  16 Mbyte  4 Mbyte  32 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-3DCA71DD35 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 261.

Se una page table ha 2^18 righe da 20 bit, includendo i bit dirty, write e valid, e l�indirizzo virtuale e' da 32 bit,  quanto e' grande la memoria fisica?  8 Gbyte  512 Mbyte  1 Gbyte  2 Gbyte  4 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-11594AA0A9 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 262.

Se una page table ha 2^18 righe da 22 bit, includendo i bit dirty, write e valid, e l�indirizzo virtuale e' da 30 bit,  quanto e' grande la memoria fisica?  2 Gbyte  1 Gbyte  8 Gbyte  4 Gbyte  512 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-25CB2B0EF6 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 263.

Se una page table ha 2^20 righe da 18 bit, includendo i bit dirty e valid, e l�indirizzo virtuale e' da 32 bit, quanto e'  grande la memoria fisica?  4 Gbyte  2 Gbyte  512 Mbyte  256 Mbyte  1 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-18D192F903 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 264.

Se una page table ha 2^20 righe da 19 bit, includendo i bit dirty e valid, e l�indirizzo virtuale e' da 32 bit, quanto e'  grande la memoria fisica?   1 GByte  2 Gbyte  8 Gbyte  4 Gbyte  512 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-25B0E053F0 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 265.

Se una page table ha 2^20 righe da 20 bit, includendo i bit dirty, write e valid, e l�indirizzo virtuale e' da 32 bit,  quanto e' grande la memoria fisica?  4 Gbyte  512 Mbyte  1 Gbyte  256 Mbyte  2 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-142CA2374C - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 266.

Se una page table ha 2^20 righe da 21 bit, includendo i bit dirty, write e valid, e l�indirizzo virtuale e' da 32 bit,  quanto e' grande la memoria fisica?  1 Gbyte  8 Gbyte  2 Gbyte  4 Gbyte  512 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-32F113F9B0 - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 267.

Se una page table ha 2^20 righe da 23 bit, includendo i bit dirty e valid, e l�indirizzo virtuale e' da 32 bit, quanto e'  grande la memoria fisica?  512 Mbyte  8 Gbyte  2 Gbyte  4 Gbyte  1 Gbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-6A55C59A3D - non_classificato - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 268.

Se una page table ha 2^20 righe da 23 bit, includendo i bit dirty, write e valid, e l�indirizzo virtuale e' da 32 bit,  quanto e' grande la memoria fisica?  1 Gbyte  8 Gbyte  2 Gbyte  4 Gbyte  512 Mbyte

Stato soluzione: pending conferma KB ufficiale.

### MQ-CC9C4B2FCC - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 269.

Un meccanismo di memoria virtuale utilizza pagine di almeno qualche migliaio di byte, tra gli altri motivi, anche  perche':  perche' tradizionalmente si e' sempre fatto cosi'  perche' accedere a un byte o a 100 byte di un disco richiede essenzialmente lo stesso tempo  perche' la miss penalty e' estremamente bassa  Non rispondo  perche' i programmi sono di molte migliaia di byte

Stato soluzione: pending conferma KB ufficiale.

### MQ-B1A88A3439 - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 270.

Un meccanismo di memoria virtuale utilizza pagine di almeno qualche migliaio di byte, tra gli altri motivi, anche  perche':  perche' la miss penalty e' estremamente alta  Non rispondo  perche' la miss penalty e' estremamente bassa  perche' i programmi sono di molte migliaia di byte  perche' tradizionalmente si e' sempre fatto cosi'

Stato soluzione: pending conferma KB ufficiale.

### MQ-ED9E22A24C - cache_memoria - esercizio
Fonte: `ARCHI-RA-1920_DomandeQuiz`, domanda 271.

Un meccanismo di memoria virtuale utilizza pagine di almeno qualche migliaio di byte, tra gli altri motivi, anche  perche':  perche' tradizionalmente si e' sempre fatto cosi'  perche' il divario di tempo di accesso tra memoria RAM e disco e' molto alto  perche' la miss penalty e' estremamente bassa  Non rispondo  perche' i programmi sono di molte migliaia di byte

Stato soluzione: pending conferma KB ufficiale.

### MQ-426D34BEA7 - pipelining - aperta
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 5.

bit e quindi 2^5 possibili combinazioni.  12) A cosa serve in un circuito sequenziale il segnale di clock:  Un circuito sequenziale è un tipo di circuito dove le uscite, non dipendono solo dai livelli logici  presenti sugli ingressi nello stesso istante, ma anche dai livelli logici assunti dalle uscite negli  istanti precedenti. Quindi dato che devono tenere traccia di questi livelli, serve una sorta di  “feedback” che riporta in ingresso lo stato delle uscite. Il clock serve a questo, contro...

Stato soluzione: pending conferma KB ufficiale.

### MQ-519EE34696 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 4.

(N°byte blocco=N°word*N°bit(32)/8  Indrizzo mappato/N°byte blocco=Y  Y%N°blocchi=Ris)  40) Considerando di avere una cache di 16 blocchi di 8 words, a che numero di blocco viene mappato  l’indirizzo 128 (indirizzamento al byte)?

Stato soluzione: pending conferma KB ufficiale.

### MQ-104224B9DC - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 4.

41) Considerando di avere una cache di 4 blocchi di 8 words, a che numero di blocco viene mappato  l’indirizzo 128 (indirizzamento al byte)?

Stato soluzione: pending conferma KB ufficiale.

### MQ-CE65DA0D2C - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 0.

42) Considerando di avere una cache di 8 blocchi di 16 words, a che numero di blocco viene mappato  l’indirizzo 256(indirizzamento al byte)?

Stato soluzione: pending conferma KB ufficiale.

### MQ-A929805D68 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 4.

43) Considerando di avere una cache di 8 blocchi di 4 words, a che numero di blocco viene mappato  l’indirizzo 64(indirizzamento al byte)?

Stato soluzione: pending conferma KB ufficiale.

### MQ-2ACB0D389E - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 4.

44) Considerando di avere una cache di 8 blocchi di 8 words, a che numero di blocco viene mappato  l’indirizzo 128 (indirizzamento al byte)?

Stato soluzione: pending conferma KB ufficiale.

### MQ-2113FC13AD - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 4.

45) Considerando di avere una cache di 8 blocchi di 8 words, a che numero di blocco viene mappato  l’indirizzo 64?

Stato soluzione: pending conferma KB ufficiale.

### MQ-DCC7C2941D - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 2.

46) Considerando di avere una cache di 8 blocchi di 8 words, a che numero di blocco viene mappato  l’indirizzo 96 (indirizzamento al byte)?

Stato soluzione: pending conferma KB ufficiale.

### MQ-F5791C3B06 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 3.

47) Data una macchina con 10 CPI per accessi solo in cache, 15 cicli di miss penalty (intesa come  tempo di trasferimento blocco + accesso) e hit probability 0,8, qual è numero medio di CPI?

Stato soluzione: pending conferma KB ufficiale.

### MQ-D1697A9E13 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 11.

(HIT*HIT PROB + MISS*(1-HIT PROB))  48) Data una macchina con 10 CPI per accessi solo in cache, 15 cicli di miss penalty (intesa come  tempo di trasferimento blocco + accesso) e hit probability 0,9, qual è il numero medio di CPI?  10,5   49) Data una macchina con 10 CPI per accessi solo in cache, 20 cicli di miss penalty (intesa come  tempo di trasferimento blocco + accesso) e hit probability 0,8, qual è il numero medio di CPI?

Stato soluzione: pending conferma KB ufficiale.

### MQ-456EEC1B22 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 12.

50) Data una macchina con 10 CPI per accessi solo in cache, 25 cicli di miss penalty (intesa come  tempo di trasferimento blocco + accesso) e hit probability 0,85, qual è il numero medio di CPI?  12,25   51) Data una macchina con 2.2 GHz di frequenza di clock, 10 CPI per accessi solo in cache, 15 cicli di  miss penalty (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,8, qual è  velocità media in istruzioni/sec?

Stato soluzione: pending conferma KB ufficiale.

### MQ-10B1EE427D - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 200.

milioni (VELOCITA’=f/CPI)   52) Data una macchina con 450 MHz di frequenza di clock, 15 CPI per accessi solo in cache, 25 cicli di  miss penalty (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,7, qual è  velocità media in istruzioni/sec?

Stato soluzione: pending conferma KB ufficiale.

### MQ-2D2EF7D68C - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 25.

milioni  53) Data una macchina con 5 CPI per accessi solo in cache, 10 cicli di miss penalty (intesa come tempo  di trasferimento blocco + accesso) e hit probability 0,3, qual è il numero medio di CPI?  8,5  54) Data una macchina con 5 CPI per accessi solo in cache, 20 cicli di miss penalty (intesa come tempo  di trasferimento blocco + accesso) e hit probability 0,65, qual è il numero medio di CPI?  10,25  55) Data una macchina con 5 CPI per accessi solo in cache, 25 cicli di miss penalty (in...

Stato soluzione: pending conferma KB ufficiale.

### MQ-1A07832250 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 15.

56) Data una macchina con 600 MHz di frequenza di clock, 10 CPI per accessi solo in cache, 20 cicli di  miss penalty (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,8, qual è  velocità media in istruzioni/sec?

Stato soluzione: pending conferma KB ufficiale.

### MQ-033D8C236D - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 50.

milioni  57) Data una macchina con 700 MHz di frequenza di clock, 5 CPI per accessi solo in cache, 10 cicli di  miss penalty (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,6, qual è  velocità media in istruzioni/sec?

Stato soluzione: pending conferma KB ufficiale.

### MQ-B43DD51653 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 100.

milioni  58) Data una macchina con 750 MHz di frequenza di clock, 5 CPI per accessi solo in cache, 30 cicli di  miss penalty (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,6, qual è  velocità media in istruzioni/sec?

Stato soluzione: pending conferma KB ufficiale.

### MQ-43EA733BB7 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 50.

milioni  59) Data una macchina con 800 MHz di frequenza di clock, 10 CPI per accessi solo in cache, 30 cicli di  miss penalty (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,7, qual è  velocità media in istruzioni/sec?

Stato soluzione: pending conferma KB ufficiale.

### MQ-3E82D67D28 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 50.

milioni  60) Data una macchina con 800 MHz di frequenza di clock, 5 CPI per accessi solo in cache, 15 cicli di  miss penalty (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,7, qual è  velocità media in istruzioni/sec?

Stato soluzione: pending conferma KB ufficiale.

### MQ-9D8B5445B2 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 100.

milioni  61) Data una macchina con 800 MHz di frequenza di clock, 5 CPI per accessi solo in cache, 20 cicli di  miss penalty (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,8, qual è  velocità media in istruzioni/sec?

Stato soluzione: pending conferma KB ufficiale.

### MQ-E295D7E747 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 100.

milioni  62) Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 2 word. Se la cache parte  vuota e si esegue 2 volte un loop che utilizza le locazioni di memoria 5, 2, 3, 4, 4, quanti miss ci  saranno?

Stato soluzione: pending conferma KB ufficiale.

### MQ-5A194C2673 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 2.

63) Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 2 word. Se la cache parte  vuota e si esegue 6 volte un loop che utilizza le locazioni di memoria 7, 5, 6, 4, 7 (indirizzamento  alla word, non al byte), quanti miss ci saranno?

Stato soluzione: pending conferma KB ufficiale.

### MQ-D56833F3C6 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 2.

64) Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 4 word. Se la cache parte  vuota e si esegue 3 volte un loop che utilizza le locazioni di memoria 6, 9, 11, 14, 1 (indirizzamento  alla word, non al byte), quanti miss ci saranno?

Stato soluzione: pending conferma KB ufficiale.

### MQ-A8FCE9DF65 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 4.

65) Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 4 word. Se la cache parte  vuota e si esegue 8 volte un loop che utilizza le locazioni di memoria 6, 4, 11, 15, 5 (indirizzamento  alla word, non al byte), quanti miss ci saranno?

Stato soluzione: pending conferma KB ufficiale.

### MQ-9589E4108C - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 3.

66) Si supponga di avere una cache a mappaggio diretto con 8 blocchi da 2 word. Se la cache parte  vuota e si esegue 7 volte un loop che utilizza le locazioni di memoria 7, 9, 12, 2, 6 (indirizzamento  alla word, non al byte), quanti miss ci saranno?

Stato soluzione: pending conferma KB ufficiale.

### MQ-1F6937601A - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 4.

67) Si supponga di avere una cache a mappaggio diretto con 8 blocchi da 4 word. Se la cache parte  vuota e si esegue 11 volte un loop che utilizza le locazioni di memoria 7, 4, 18, 31, 16  (indirizzamento alla word, non al byte), quanti miss ci saranno?

Stato soluzione: pending conferma KB ufficiale.

### MQ-B3E296D904 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 3.

68) Si supponga di avere una cache a mappaggio diretto con 8 blocchi da 4 word. Se la cache parte  vuota e si esegue 9 volte un loop che utilizza le locazioni di memoria 4, 29, 24, 27, 6  (indirizzamento alla word, non al byte), quanti miss ci saranno?

Stato soluzione: pending conferma KB ufficiale.

### MQ-746D4391E2 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 3.

69) Si supponga di avere una cache a mappaggio diretto con 8 blocchi da 8 word. Se la cache parte  vuota e si esegue 10 volte un loop che utilizza le locazioni di memoria 58, 26, 31, 17, 42  (indirizzamento alla word, non al byte), quanti miss ci saranno?

Stato soluzione: pending conferma KB ufficiale.

### MQ-47C35E40FF - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 4.

70) Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da  0x00100000 a 0x0010007FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a  mappaggio diretto con 16 blocchi da 4 word; se la cache, inizialmente vuota, alloca sulla scrittura  e adotta una politica di write-back, quanti write-back ci saranno dopo aver scritto tutto il vettore?

Stato soluzione: pending conferma KB ufficiale.

### MQ-EA6A1A7415 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 112.

71) Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da  0x001000000 a 0x001003FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a  mappaggio diretto con 16 blocchi da 8 word; se la cache, inizialmente vuota, alloca sulla scrittura  e adotta una politica di write-back, quanti write-back ci saranno dopo aver scritto tutto il vettore?

Stato soluzione: pending conferma KB ufficiale.

### MQ-7FBEF1F107 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 16.

72) Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da  0x01000000 a 00100007FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio  diretto con 8 blocchi da 8 word; se la cache, inizialmente vuota, alloca sulla scrittura e adotta una  politica di write-back, quanti write-back ci saranno dopo aver scritto tutto il vettore?

Stato soluzione: pending conferma KB ufficiale.

### MQ-F754CCB408 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 56.

73) Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da  0x10000000 a 0x100003FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio  diretto con 8 blocchi da 4 word; se la cache, inizialmente vuota, alloca sulla scrittura e adotta una  politica di write-back, quanti write-back ci saranno dopo aver scritto tutto il vettore?

Stato soluzione: pending conferma KB ufficiale.

### MQ-B9C04624F0 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 56.

74) Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da  0x10010000 a 0x10010FFF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio  diretto con 8 blocchi da 4 word; se la cache, inizialmente vuota, alloca sulla scrittura e adotta una  politica di write-back, quanti write-back ci saranno dopo aver scritto tutto il vettore?

Stato soluzione: pending conferma KB ufficiale.

### MQ-E7F0CD7B23 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 248.

75) Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da  0x10100000 a 0x101001FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio  diretto con 16 blocchi da 4 word; se la cache, inizialmente vuota, alloca sulla scrittura e adotta  una politica di write-back, quanti write-back ci saranno dopo aver scritto tutto il vettore?

Stato soluzione: pending conferma KB ufficiale.

### MQ-955EEA9A06 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 16.

76) Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da  0x10101000 a 0x101011FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio  diretto con 16 blocchi da 8 word; se la cache, inizialmente vuota, alloca sulla scrittura e adotta  una politica di write-back, quanti write-back ci saranno dopo aver scritto tutto il vettore?  Nessuno  77) Data una memoria virtuale da 1 Gbyte, pagine da 4 kbyte ed indirizzamento fisico a 28 bit, che  ...

Stato soluzione: pending conferma KB ufficiale.

### MQ-8D5358D19B - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 16.

Mbyte (2INDIRIZZI/2DIM PAGINA=N° RIGHE  DIM PAGE TABLE=N°RIGHE*DIM RIGA)  100) Quanto è grande la Page Table di una macchina con indirizzo virtuale di 32 bit e pagine da 2  kbyte, se ogni riga della tabella è di 32 bit?

Stato soluzione: pending conferma KB ufficiale.

### MQ-73EC6978F6 - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 8.

Mbyte  101) Quanto è grande la Page Table di una macchina con indirizzo virtuale di 32 bit e pagine da 8  kbyte, se ogni riga della tabella è di 16 bit?

Stato soluzione: pending conferma KB ufficiale.

### MQ-BEB014A7BC - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 1.

Mbyte  102) Quanto è grande la Page Table di una macchina con indirizzo virtuale di 32 bit e pagine da 8  kbyte, se ogni riga della tabella è di 32 bit?

Stato soluzione: pending conferma KB ufficiale.

### MQ-2ACF25A794 - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 2.

Mbyte  103) Quanto è grande la Page Table di una macchina con indirizzo virtuale di 34 bit e pagine da 1  kbyte, se ogni riga della tabella è di 32 bit?

Stato soluzione: pending conferma KB ufficiale.

### MQ-BFAA0116DA - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 64.

Mbyte  104) Quanto è grande la Page Table di una macchina con indirizzo virtuale di 34 bit e pagine da 2  kbyte, se ogni riga della tabella è di 32 bit?

Stato soluzione: pending conferma KB ufficiale.

### MQ-4C1136B0FC - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 32.

Mbyte  105) Quanto è grande la Page Table di una macchina con indirizzo virtuale di 34 bit e pagine da 4  kbyte, se ogni riga della tabella è di 32 bit?

Stato soluzione: pending conferma KB ufficiale.

### MQ-CECD131C7A - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 16.

Mbyte  106) Quanto è grande la Page Table di una macchina con indirizzo virtuale di 34 bit e pagine da 8  kbyte, se ogni riga della tabella è di 32 bit?

Stato soluzione: pending conferma KB ufficiale.

### MQ-00829A8BBC - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 8.

Mbyte  107) Se una page table ha 218 righe da 20 bit, includendo i bit dirty, write e valid, e l’indirizzo virtuale è  da 32 bit, quanto è grande la memoria fisica?  108) Se una page table ha 218 righe da 22 bit, includendo i bit dirty, write e valid, e l’indirizzo virtuale è  da 30 bit, quanto è grande la memoria fisica?  109) Se una page table ha 220 righe da 18 bit, includendo i bit dirty e valid, e l’indirizzo virtuale è da 32  bit, quanto è grande la memoria fisica?  110) Se una page tab...

Stato soluzione: pending conferma KB ufficiale.

### MQ-0DB5FE926A - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 4.

125) Sapendo che il codice ASCII del carattere ‘A’ è 65 decimale, qual è il codice ASCII di ‘D’?  0x44  126) Qual è il codice ASCII del carattere ‘d’(binario-decimale-esadecimale)?  01100100-100-0x64  127) Calcolare il tempo di trasferimento con DMA, sapendo che impostare i registri del DMA occupa 10  cicli di clock; il clock ha una frequenza di 500Mhz:  2*10-8 (Togni ciclo=1/f  Ttrasf =N°CICLI* Togni ciclo)   CARRY OUT=1  RESULT=1   CARRY OUT=1  RESULT=0   Il registro dati della periferica ...

Stato soluzione: pending conferma KB ufficiale.

### MQ-3B0DA2F378 - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 216.

con valori 5 e 9 e mul alla fine

Stato soluzione: pending conferma KB ufficiale.

### MQ-87EC8F0A39 - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 420.

con valori 5 e 10 e mul alla fine

Stato soluzione: pending conferma KB ufficiale.

### MQ-369E080D8A - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 11.

con valori 1 e 0 e sub alla fine   0000 0000 1001 0101 0100 0000 0010 0010   Se ho 5,3,6,4,8  9  Se ho 5,4,2,4,8  6  Se ho 5,7,2,4,8  -2  Se ho t0=21 operatore=or srl=6  60 Se ho t0=21 operatore=or srl=7  30 Se ho t0=100 operatore=and srl=1  2   NESSUNA DELLE  RISPOSTE È CORRETTA   NESSUNA DELLE RISPOSTE È CORRETTA   NESSUNA DELLE  RISPOSTE È CORRETTA   Se ho 0,0,2  63  Se ho 0,7,9  Nessuna  delle altre è giusta  Se ho 0,2,4  76

Stato soluzione: pending conferma KB ufficiale.

### MQ-D286D2911E - isa_mips - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 2.

Addi $t3, $s5(9)   Add $t0,$a0,$s5  Nessuna delle altre è giusta   Andi $a3,$a1,9   0x10008028   Conta in (modula 4) le  transizioni del valore  dell’ingresso C  Mantiene l’uscita a 1 per un numero di periodi di  clock determinato dal valore dell’ingresso alla  fine di un periodo con uscita a 0   Conta in modulo 3 o 4 a seconda del  valore del segnale ci controllo C   NESSUNA DELLE  RISPOSTE È CORRETTA

Stato soluzione: pending conferma KB ufficiale.

### MQ-5A6309F46A - cache_memoria - chiusa
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 10.

Aggiornamento Giugno 2020 1) Si consideri un processore come il MIPS32 con clock a 10MHz, in grado di eseguire tutte le istruzioni del suo ISA in 5 cicli di clock. Questo processore ha una periferica che genera dati da 4byte alla frequenza di 1kHz. Il registro dati della periferica è pure a 32bit. Supponendo che per arrivare all'istruzione che sposta il dato dalla periferica ci vogliano 120 istruzione dell'handler e che dopo il trasferimento ci vogliano altre 80 istruzioni dell'handler, si di...

Stato soluzione: pending conferma KB ufficiale.

### MQ-FF1046EEE9 - io_dma_interrupt - chiusa
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 110.

= -4 e 110 = -2 quindi -4 - (-2)= - 2 che corrisponde a 110 in complemento a due.  6). Convertire la seguente istruzione dal formato mnemonico assembly al formato binario: add $t0, $a0, $s5 - 0000 0000 1001 0101 0100 0000 0010 0010. - 0000 0001 1000 1101 0001 0000 0010 0010. - 0000 0010 1010 0100 0100 0000 0010 0000. - 0000 0000 1001 0101 0100 0000 0010 0000. - Nessuna delle altre risposte è corretta.  7) Convertire la seguente istruzione dal formato mnemonico assembly al formato binario: add...

Stato soluzione: pending conferma KB ufficiale.

### MQ-5B2577DBC3 - cache_memoria - chiusa
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 0.

+ 0 + 1 = 1 resto 0  25) Dato il seguente segmento di codice assembly, dire quale valore assume il registro $v0 alla fine della esecuzione. Attenzione: per risolvere l'esercizio, si supponga che il segmento DATA inizi all'indirizzo 0x10008000 e che il registro utilizzato per l'accesso contenga lo stesso indirizzo.  .data 0x10008000 .word 20 .word 3 .word 1 .word 35 .word 15  .text main:  #... li $t4, 0x10008000 Iw $v0, 0x0004($t4)  # fine esecuzione  - nessuna delle altre risposte è corretta ...

Stato soluzione: pending conferma KB ufficiale.

### MQ-B00F8939FC - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_DomandeQuiz`, domanda 2.

a 6 e li si trasforma in decimale. A quel punto si controlla nella tabella e si trova l' eccezione.  NB: Nel caso risultassero tutti 0 allora non c'è nessuna eccezione.  Tutorial Per Domande del Tipo: Si consideri un processore MIPS32 con clock......   Risultato | Riposta  Cpu > Periferica | Si riuscendo anche...  Cpu < Periferica | Non è possibile....  Cpu = Periferica | In linea teorica....  TUTORIAL CACHE + VARIE

Stato soluzione: pending conferma KB ufficiale.

### MQ-EA98218A96 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 200.

* 10^6 istruzioni/secondo= 200 milioni istruzioni/secondo  Esercizio 52:  fClock= 450 Mhz CPI=15 cicli miss penality=25 cicli hit probability=0,7 miss probability=0,3 vMedia? NmedioAccessi= 15*0,7 + 25*0,3= 10,5 + 7,5= 18 cicli/istruzioni vMedia= fClock/nMedioAccessi= (450 * 10^6)/18= 25 * 10^6 istruzioni/secondo= 25 milioni istr/sec  Esercizio 53:  CPI=5 cicli miss penality= 10 cicli hit probability=0,3 miss probability=0,7 nMedioAccessi= 5*0,3 + 7= 8,5  Esercizio 54:  CPI= 5 cicli miss pena...

Stato soluzione: pending conferma KB ufficiale.

### MQ-F479BDBE1F - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 50.

milioni istruzioni/secondo  Esercizio 57:  fClock=700 Mhz CPI= 5 cicli miss penality= 10 cicli hit prob= 0,6 miss prob=0,4 vMedia= fClock/nMedioAccessi nMedioAccessi= 5*0,6 + 4= 7 cicli/istruzioni vMedia= (700 * 10^6 cicli/secondo)/(7 cicli/istruzioni)= 100 * 10^6 istruzioni/secondo=

Stato soluzione: pending conferma KB ufficiale.

### MQ-88B32E0137 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 100.

milioni istruzioni/secondo  Esercizio 58:  fClock= 750Mhz CPI=5 cicli miss penality= 30 cicli hit prob= 0,6 miss prob= 0,4 vMedia= fClock/nMedioAccessi nMedioAccessi= 5*0,6 + 30*0,4= 3+ 12= 15 cicli/istruzioni vMedia= (750* 10^6)/15= 50 * 10^6 istruzioni/secondo= 50 milioni istruzioni/secondo  Esercizio 59:  fClock= 800 Mhz CPI=10 cicli miss penality= 30 cicli hit prob= 0,7 miss prob= 0,3 nMedioAccessi= 7 + 9=16 cicli/istruzioni vMedia= fClock/nMedioAccessi= 50 *10^6 istruzioni/secondo= 50 mi...

Stato soluzione: pending conferma KB ufficiale.

### MQ-7627F88F86 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 2.

mod 4= 2  Sequenza di hit/miss: Inizio con cache vuota: 1. Miss → carico 2 2. Miss → carico 1 3. Hit → 1 è già presente in cache 4. Hit → 2 già presente in cache 5. Hit → 2 già presente in cache Totale miss= 2  Esecizio 63:  Altezza= 4 blocchi Ampiezza= 2 word Indirizzi alla word: 7,5,6,4,7 Indirizzi di blocco: 7/2= 3 5/2= 2 6/2= 3 4/2= 2 7/2= 3 Trovo gli indici dei blocchi:

Stato soluzione: pending conferma KB ufficiale.

### MQ-A276FC03EC - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 3.

mod 2= 1 Sequenza di hit/miss: Suppongo cache inizialmente vuota 1. Miss → Carico 3 2. Miss → Carico 2 3. Hit → 3 già caricato 4. Hit → 2 già caricato 5. Hit → 3 già caricato Totale miss: 2  Esercizio 64:  Altezza= 4 blocchi Ampiezza= 4 word Sequenza di indirizzi alla word: 6,9,11,14,1 Indirizzi di blocco: 6/4= 1 9/4= 2 11/4 = 2 14/4= 3 1/4= 0 Trovo gli indici per mappare in cache:

Stato soluzione: pending conferma KB ufficiale.

### MQ-4D9548B7E4 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 0.

mod 4= 0 Sequenza di hit/miss: 1. Miss → Caricare 1 2. Miss → Caricare 2 3. Miss → Caricare 3 4. Miss → Caricare 0 Totale miss: 4  Esercizio 65:  Altezza: 4 blocchi = 2^2 → 2 bit per indice Ampiezza: 4 word Indirizzi alla word: 6,4,11,15,5 Indirizzi di blocco: 6/4= 1 4/4= 1 11/4= 2 15/4= 3 5/4= 1 Indici degli indirizzi:

Stato soluzione: pending conferma KB ufficiale.

### MQ-58259C8E8E - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 1.

mod 4= 1  Sequenza di hit/miss: 1. Miss → Carico 1 2. Hit → 1 esiste già 3. Miss → Carico 2 4. Miss → Carico 3 5. Hit → 1 esiste già  Esercizio 66:  Altezza= 8 blocchi Ampiezza= 2 word Sequenza di indirizzi alla word: 7,9,12,2,6 Indirizzi di blocco: 7/2= 3 9/2= 4 12/2=6 2/2=1 6/2=3 Indici per mappare in cache:

Stato soluzione: pending conferma KB ufficiale.

### MQ-4BA68BBDFE - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 3.

mod 8= 3  Sequenza di hit/miss: 1. Miss → Carico 3 2. Miss → Carico 4 3. Miss → Carico 6 4. Miss → Carico 1 5. Hit → 3 esiste già Totale miss= 4  Esercizio 67:  Altezza= 8 blocchi Ampiezza= 4 word Sequenza indirizzi alla word: 7,4,18,31,16 Indirizzi di blocco: 7/4= 1 4/4= 1  18/4= 4 31/4= 7 16/4= 4 Indici degli indirizzi di blocco:

Stato soluzione: pending conferma KB ufficiale.

### MQ-34FB9D31A7 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 4.

mod 8= 4 Sequenza di hit/miss: 1. Miss → Carico 1 2. Hit → 1 esiste già 3. Miss → Carico 4 4. Miss → Carico 7 5. Hit → 4 esiste già Totale miss= 3  Esercizio 68:  Altezza= 8 blocchi Ampiezza= 4 word Sequenza indirizzi alla word: 4,29,24,27,6 Indirizzi di blocco: 4/4= 1 29/4= 7 24/4=6 27/4=6 6/4=1 Trovo indici per mappare in memoria:

Stato soluzione: pending conferma KB ufficiale.

### MQ-73D2E2FE27 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 1.

mod 8= 1 Sequenza di hit/miss: 1. Miss → Carico 1 2. Miss → Carico 7 3. Miss → Carico 6 4. Hit → 6 esiste già 5. Hit → 1 esiste già Totale di miss= 3  Esercizio 69:  Altezza= 8 blocchi Ampiezza= 8 word Sequenza indirizzi indirizzi alla word: 58,26,31,17,42 Indirizzi di blocco: 58/8= 7 26/8=3 31/8=3 17/8=2 42/8=5 Indici per mappare in memoria:

Stato soluzione: pending conferma KB ufficiale.

### MQ-6C9C5C1B98 - cache_memoria - chiusa
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 5.

mod 8=5 Sequenza di hit/miss: 1. Miss → Carico 7 2. Miss → Carico 3 3. Hit → 3 esiste già 4. Miss → Carico 2 5. Miss → Carico 5 Totale miss= 4  Esercizi sulle cache con indirizzi di array e write back:  Procedimento generale: - Prendo indirizzo finale dell’array(fornito di solito in esadecimale) e lo converto in decimale. - Quello che trovo lo devo dividere per numero di byte presenti in un blocco - A quello che trovo gli sottraggo il numero di blocchi della cache(Altezza della cache)  Eserci...

Stato soluzione: pending conferma KB ufficiale.

### MQ-82CA652108 - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 1.

istruzione = 5 cicli di clock

Stato soluzione: pending conferma KB ufficiale.

### MQ-DC97AC7C82 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 10.

000 000 : X = 5 : 1 X=10 000 000/5= 2 000 000 di istruzioni totali possibili dal processore fPeriferica=100kHz= 100000Hz= 100 000 cicli/sec totIstruzioni per trasferire il dato= (120+80) *100000= 20 000 000 istruzioni da fare X<totIstruzioni allora non è possibile gestire il trasferimento perché il processore perderebbe dati  Esercizio 118:

Stato soluzione: pending conferma KB ufficiale.

### MQ-274668BA72 - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 1.

istruzione = 1 ciclo di clock fClock= 500Mhz= 500 000 000 Hz= 500 000 000 cicli/sec.

Stato soluzione: pending conferma KB ufficiale.

### MQ-65B44788FB - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 10.

cicli per impostare DMA velTrasf= 1 Kib/sec.= 1 * 2^10 bit/sec=2^7 byte/sec. dimensione da trasferire= 2*10^6 byte  tempoImpiegoDMA= 10/500 000 000 Hz= 2*10^(-8)sec tempoTrasmissione= dimTrasf/velTrasm= (2*10^6)/(2^7)=15625 sec. CicliClockCPU= tempoTrasmissione*fClock= 78125*10^12 cicli  Eserecizio 121:  Numeri max rappresentabili= 2^8= 256 numeri rappresentabili Ampiezza= 40,0-14,4=25,6 N bit rappresentabili dopo la virgola: Ampiezza/NmaxRappresentabili= 2,56/256= 0,1 Il valore 37,913 può es...

Stato soluzione: pending conferma KB ufficiale.

### MQ-49814DF8FF - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 1.

istruzione = 5 cicli fPeriferica= 1kHz= 1000 hz

Stato soluzione: pending conferma KB ufficiale.

### MQ-96ACA03984 - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 10.

000 000 : X= 5 : 1 X= 10 000 000/5 = 2000000 istruzioni totali ammesse dalla CPU  istruzioni totali per trasferire il dato= (120+80)*1000 hz= 200 000 istruzioni X>200000 → Il processore riesce a gestire il trasferimento senza perdere dati  Esercizio 2:  fClock= 10 000 000 cicli/sec.

Stato soluzione: pending conferma KB ufficiale.

### MQ-C5930AF859 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 1.

istruzione = 5 cicli istruzioni totali per CPU= 10 000 000/5= 2 000 000 fPeriferica= 10 000 hz istruzioni totali per trasferire il dato= (120+80)*10000= 2 000 000 istruzioni

Stato soluzione: pending conferma KB ufficiale.

### MQ-458847DA16 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 2.

000 000 = 2 000 000 → Con questi valori numerici, la risposta in linea teorica è si, ma il programma che viene interrotto ad ogni richiesta di trasferimento non avanzerebbe  Esercizio 3:  Macchina senza cache: tempoEsecuzione= 100ms tempoAccessoRAM= 50 ns  Macchina con cache: tempoAccessoCache= 1 ns hit rate= 0,8=80% miss rate=1- 0.8= 0,2= 20%  Numero totale accessi in RAM (macchina senza cache)= tempoEsecuzione/tempoAccessoRAM= =(100 * 10^(-3))/(50 *10^(-9))= 2 000 000 accessi in RAM accessi...

Stato soluzione: pending conferma KB ufficiale.

### MQ-778072B2E0 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 1.

1 1  Esercizio 22:  Il text segment per convenzione ha indirizzo: 0x00400000 Il text di A parte da 0x00400000 e arriva fino a 0x00400200  Esercizio 23:  Indirizzo base= 0x00400000 Indirizzo finale A= 0x00400200 Il valore del campo address per chiamare B, nel file oggetto sarà indefinito perché il file oggetto A non conosce B, verrà conosciuto solo quando verranno linkati dal linker quindi il campo address è indefinito  Esercizio 24:  Indirizzo base per text segment= 0x00400000 Indirizzo final...

Stato soluzione: pending conferma KB ufficiale.

### MQ-20C4DB44A9 - non_classificato - chiusa
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 6.

bit: numeri positivi: hanno primo bit sempre a 0 per rappresentare il segno quindi effettivamente ho 5 bit per il modulo → 2^5 -1= +31 numeri negativi: 100000 = -32  Esercizio 4:  0111 + 1000= 1111  Esercizio 5:  100-110=100 + (-110) -110:

Stato soluzione: pending conferma KB ufficiale.

### MQ-5DC8B981BB - cache_memoria - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 110.

→ 001 + 1 → 010 100+010= 110  Esercizio 16:  not(A)*not(B)*not(C)+ not(A)*B*not(C)+not(A)*B*C+A*B*not(C)+A*B*C  Esercizio 17:  Corrisponde ad un latch SR usando 2 NOR come implementazione  Esercizio 18:  Nessuna delle risposte è corretta  Esercizio 20:  Nessuna delle figure mostrate memorizzano 2 bit. Memorizzano tutte 1 solo bit  Esercizio 21:  Flip-Flop di tipo D  Esercizio 22:  Le istruzioni che richiedono una sottrazione alla ALU sono: beq, sub, slt  Esercizio 23:  Le istruzioni che richi...

Stato soluzione: pending conferma KB ufficiale.

### MQ-82CA652108 - non_classificato - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 1.

istruzione = 5 cicli di clock

Stato soluzione: pending conferma KB ufficiale.

### MQ-CF427314D1 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-1920_Mirra_DomandeQuiz`, domanda 10.

000 000 : X = 5 : 1 X= 10 000 000/5= 2000000 istruzioni totali fPeriferica= 1kHz= 1000Hz= 1000 cicli/s istruzioniTotali per spostare dato= (120+80)* 1000= 200*1000= 200000 istruzioni  X>istruzioniTotali quindi il processore riesce a gestire il trasferimento   FINE DEGLI APPUNTI!! SPERO SIANO STATE UTILI :)

Stato soluzione: pending conferma KB ufficiale.

### MQ-66EF8499B7 - numeri_codifica - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 1.

Si descriva il problema dell'overflow.

Stato soluzione: pending conferma KB ufficiale.

### MQ-959D83EC1D - numeri_codifica - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 2.

Si descrivano le codifiche che conoscete per rappresentare numeri interi positivi e negativi.

Stato soluzione: pending conferma KB ufficiale.

### MQ-11C8E7135E - numeri_codifica - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 3.

Si abbia un codice di n bit rappresentante un numero x, il cui valore assoluto sia compreso tra 0 e (2^(n-1) - 1). Si descriva come ottenere il codice in complemento a 2 rappresentante il numero -x.

Stato soluzione: pending conferma KB ufficiale.

### MQ-FE4D7486F0 - numeri_codifica - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 4.

Si dica a quale prezzo i numeri in virgola mobile consentono di rappresentare valori in un intervallo molto maggiore di quello consentito da rappresentazioni in virgola fissa.  CIRCUITI LOGICI

Stato soluzione: pending conferma KB ufficiale.

### MQ-25A86609EA - circuiti - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 5.

Si descrivano gli ingressi e le uscite di full-adder.

Stato soluzione: pending conferma KB ufficiale.

### MQ-C9660447FE - circuiti - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 6.

Si descriva la differenza tra macchine sequenziali e combinatorie.

Stato soluzione: pending conferma KB ufficiale.

### MQ-912B45F6C9 - assembly_catena - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 7.

Con riferimento al formalismo grafico per rappresentare macchine a stati finiti, cosa viene rappresentato dagli archi del grafo?  ASSEMBLY E CATENA PROGRAMMATIVA

Stato soluzione: pending conferma KB ufficiale.

### MQ-1FC41B2500 - isa_mips - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 8.

Si spieghi la funzione del sottoinsieme dei bit di una istruzione macchina chiamato "codice operativo".

Stato soluzione: pending conferma KB ufficiale.

### MQ-3BAC377A7B - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 9.

Indicare quali sono le relazioni fra i formati R e J delle istruzioni MIPS ed i seguenti aspetti chiave dell'architettura: numero di registri accessibili al programmatore e dimensioni della finestra di salto raggiungibile con una istruzione di salto incondizionato.

Stato soluzione: pending conferma KB ufficiale.

### MQ-C98DF4971B - non_classificato - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 10.

Si spieghi la differenza tra salti condizionati e incondizionati.

Stato soluzione: pending conferma KB ufficiale.

### MQ-3E8E670D05 - isa_mips - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 11.

Si spieghi la differenza, nell'architettura MIPS32, tra i salti incondizionato "j" e quelli "jr".

Stato soluzione: pending conferma KB ufficiale.

### MQ-7F2B649D98 - non_classificato - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 12.

Si spieghi la differenza tra salti assoluti e relativi.

Stato soluzione: pending conferma KB ufficiale.

### MQ-32C5461740 - isa_mips - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 13.

Si spieghi perché, nell'architettura MIPS32, i 16 bit del campo immediato di una istruzione "beq" consentano di identificare una tra 218 locazioni di memoria.

Stato soluzione: pending conferma KB ufficiale.

### MQ-1E62BA1088 - isa_mips - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 14.

Si spieghi perché, nella architettura MIPS32, i 26 bit del campo address di una istruzione "j" consentano di identificare un'altra 228 locazioni di memoria

Stato soluzione: pending conferma KB ufficiale.

### MQ-FF01B1B310 - assembly_catena - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 15.

Si spieghi la differenza tra istruzioni macchina e pseudoistruzioni.

Stato soluzione: pending conferma KB ufficiale.

### MQ-A6C1C86AA8 - isa_mips - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 16.

Nell'architettura MIPS la lunghezza in bit di una istruzione è uguale alla dimensione dei registri general purpose della CPU: questa condizione secondo voi è necessaria? Quali sarebbero vantaggi e svantaggi di modificarla?

Stato soluzione: pending conferma KB ufficiale.

### MQ-B0E27BC8F4 - assembly_catena - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 17.

Si descriva il funzionamento del componente "x" della catena programmativa, chiarendo quali siano gli ingressi di questo componente e quali le uscite prodotte. Si richiede anche di specificare da chi vengano predisposti gli ingressi ed in quale momento questa predisposizione abbia luogo. x = assemblatore, compilatore, linker, loader, debugger

Stato soluzione: pending conferma KB ufficiale.

### MQ-D967A3D437 - assembly_catena - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 18.

Si elenchino i componenti di una catena programmativa, descrivendo brevemente le funzioni principali che ciascun componente svolge.  DOMANDE CHIUSE PRIMA PARTE  TEORIA DELL’INFORMAZIONE

Stato soluzione: pending conferma KB ufficiale.

### MQ-0CB0B27CDF - numeri_codifica - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 1.

Il numero decimale 23 e' rappresentato dal numero binario:

Stato soluzione: pending conferma KB ufficiale.

### MQ-3779B65A20 - numeri_codifica - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 2.

Il numero binario 1101101 e' rappresentato dal numero esadecimale:

Stato soluzione: pending conferma KB ufficiale.

### MQ-F1E459204A - non_classificato - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 3.

Si determini il risultato su 8 bit della somma dei seguenti numeri binari in complemento a due: 1111 1100 + 00010001.

Stato soluzione: pending conferma KB ufficiale.

### MQ-FBFECDB6B5 - numeri_codifica - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 4.

Se 100 e 110 sono numeri in complemento a due di tre cifre binarie quanto vale (100 - 110)?

Stato soluzione: pending conferma KB ufficiale.

### MQ-39EF0F5AA7 - numeri_codifica - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 5.

Qual è l'intervallo dei valori rappresentabili in complemento a due su 4 bit?

Stato soluzione: pending conferma KB ufficiale.

### MQ-68C9757516 - numeri_codifica - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 6.

Al massimo quanti caratteri in codifica ASCII possono essere memorizzati in un registro di

Stato soluzione: pending conferma KB ufficiale.

### MQ-A658280AA4 - non_classificato - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 32.

bit?  CIRCUITI LOGICI

Stato soluzione: pending conferma KB ufficiale.

### MQ-781674B23F - circuiti - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 7.

Qual è il massimo numero di ingressi che può avere un multiplexer con 4 linee di selezione?

Stato soluzione: pending conferma KB ufficiale.

### MQ-697297BD4D - circuiti - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 8.

Quante linee di selezione sono necessarie in un multiplexer con 6 ingressi?

Stato soluzione: pending conferma KB ufficiale.

### MQ-6FF8F39C00 - circuiti - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 9.

Quante linee di selezione sono necessarie in un decoder con 8 linee d'uscita?  [MACCHINE A STATI FINITI NON PRESENTI]  ASSEMBLY

Stato soluzione: pending conferma KB ufficiale.

### MQ-F015194E8E - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 10.

A ciascuna pseudo-istruzione MIPS32 corrisponde:  ● una o più istruzioni macchina  ● esattamente due istruzioni macchina  ● nessuna istruzione macchina  ● esattamente una istruzione macchina

Stato soluzione: pending conferma KB ufficiale.

### MQ-93E9DA3C98 - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 11.

Le pseudo-istruzioni dell'assembly MIPS32 servono anche a:  ● risparmiare tempo di esecuzione  ● risparmiare spazio occupato dall'eseguibile in memoria  ● migliorare le prestazioni del processore  ● risparmiare sul numero dei registri usati  ● a migliorare la leggibilità del codice

Stato soluzione: pending conferma KB ufficiale.

### MQ-F57EE0D9B9 - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 12.

In generale, una pseudo-istruzione  ● è sempre più veloce di una istruzione macchina nativa  ● richiede sempre più memoria di una istruzione macchina nativa  ● impiega le stesse risorse delle istruzioni in cui viene tradotta  ● è sempre più lenta di una istruzione macchina nativa  ● richiede sempre meno memoria di una istruzione macchina nativa

Stato soluzione: pending conferma KB ufficiale.

### MQ-04AFAAAB23 - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 13.

Nell'architettura MIPS32 quanti sono i bit presenti in una parola di memoria?

Stato soluzione: pending conferma KB ufficiale.

### MQ-B3D191201F - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 14.

Nell'architettura MIPS32 con quanti bit viene codificata una istruzione?

Stato soluzione: pending conferma KB ufficiale.

### MQ-71E12C2CEB - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 15.

Nell'architettura MIPS32 quanti bit occorrono per specificare un registro generale (specificare = indicare quale registro, tra i registri presenti nella cpu)?

Stato soluzione: pending conferma KB ufficiale.

### MQ-3EAE4A1DDF - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 16.

Nell'architettura MIPS32 qual è la più piccola quantità di memoria indirizzabile con una singola istruzione macchina(prescindendo dal fatto che il dato sia allineato o meno)?

Stato soluzione: pending conferma KB ufficiale.

### MQ-5677DA2EC9 - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 17.

Nell'architettura MIPS32 quanti bit sono presenti in un registro general-purpose della cpu?

Stato soluzione: pending conferma KB ufficiale.

### MQ-5E1D4141AB - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 18.

Nell'architettura MIPS32 quanti registri general-purpose sono presenti in cpu?

Stato soluzione: pending conferma KB ufficiale.

### MQ-EC7209E75E - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 19.

Nell'ISA (Instruction Set Architecture) del MIPS32 la lunghezza in bit di una istruzione macchina è fissa?

Stato soluzione: pending conferma KB ufficiale.

### MQ-245EE47174 - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 20.

Nella sintassi dell'assembly MIPS32, che cosa rappresenta la stringa "$0"?

Stato soluzione: pending conferma KB ufficiale.

### MQ-9263C89913 - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 21.

A quale istruzione simbolica MIPS corrisponde il codice macchina esadecimale 0xad0a0000?

Stato soluzione: pending conferma KB ufficiale.

### MQ-1EA200C85F - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 22.

Considerando il seguente spezzone di codice si specifichi qual è il valore (in decimale) specificato nei meno significativi 16 bit dell'istruzione macchina beq $9, $8, L1

Stato soluzione: pending conferma KB ufficiale.

### MQ-D7A4C1BBCB - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 23.

A quale codice macchina espresso in esadecimale corrisponde la istruzione simbolica MIPS 'jr $31'?

Stato soluzione: pending conferma KB ufficiale.

### MQ-641C44C9BD - isa_mips - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 24.

Data l'istruzione macchina il cui simbolico è "addi $7, $3, 10", il campo costituito dai bit dal 25 al 21 compresi avranno valore pari a:

Stato soluzione: pending conferma KB ufficiale.

### MQ-B5F8182B49 - assembly_catena - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 25.

Un'etichetta, in un sorgente assembly, identifica in generale:  ● una variabile utilizzata dal programma  ● un registro della macchina  ● il punto di ingresso di una procedura  ● una locazione di memoria

Stato soluzione: pending conferma KB ufficiale.

### MQ-CF21D7F9D5 - datapath - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 26.

Nell'assembler MIPS/SPIM le etichette:  ● si riferiscono a locazioni di memoria e sono quindi gestite dall'assemblatore  ● sono istruzioni simboliche e sono quindi gestite dall'assemblatore  ● sono pseudo-istruzioni e sono quindi gestite dall'assemblatore  ● sono istruzioni macchina e sono quindi gestite dall'hardware  ● si riferiscono a registri macchina e sono quindi gestite dall'hardware  PROCEDURE   ACQUISIZIONE CHIAMATA   SALVATAGGIO RISULTATI CHIAMATA   SALVATAGGIO PARAMETRI CHIAMANTE  ...

Stato soluzione: pending conferma KB ufficiale.

### MQ-8BE3F3C428 - datapath - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 1.

Si spieghi perché il circuito "register file" fornisce in uscita il contenuto di due suoi registri contemporaneamente

Stato soluzione: pending conferma KB ufficiale.

### MQ-89BF6E02EE - datapath - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 2.

Si spieghi la funzione svolta dal registro CPU chiamato Program Counter.

Stato soluzione: pending conferma KB ufficiale.

### MQ-8B4EC63C88 - datapath - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 3.

Si spieghi la funzione svolta dal registro CPU chiamato Instruction Register.

Stato soluzione: pending conferma KB ufficiale.

### MQ-E1A75EF902 - datapath - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 4.

Quali sono i principali tipi di segnali che si scambiano datapath e unità di controllo e a che cosa servono ?

Stato soluzione: pending conferma KB ufficiale.

### MQ-8F1CEB2136 - pipelining - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 5.

Se si volessero implementare 64 registri general purpose in una architettura MIPS, che conseguenze ci sarebbero sul formato delle istruzioni ?  PIPELINING

Stato soluzione: pending conferma KB ufficiale.

### MQ-551D3696C9 - pipelining - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 6.

Si commenti la correttezza della seguente affermazione: "Il pipelining consente ad un maggiore numero di istruzioni di raggiungere il completamento, per unità di tempo, ma non diminuisce il tempo perché un’istruzione venga completata".

Stato soluzione: pending conferma KB ufficiale.

### MQ-C8CFC0E2AD - pipelining - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 7.

Si chiarisca se una lunga sequenza di istruzioni, priva di salti condizionati, dia luogo ad una migliore o peggiore performance in una cpu con pipelining.

Stato soluzione: pending conferma KB ufficiale.

### MQ-ABBFE080C0 - pipelining - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 8.

Si descrivano degli esempi di "data hazards" e si accenni a come questi si potrebbero affrontare, potendo intervenire sull'hardware della cpu

Stato soluzione: pending conferma KB ufficiale.

### MQ-A8F001B882 - pipelining - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 9.

Si descrivano i vantaggi e gli svantaggi di avere cache di primo livello separate per istruzioni e dati in una architettura di cpu con pipelining.

Stato soluzione: pending conferma KB ufficiale.

### MQ-0E122144F6 - pipelining - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 10.

Si descriva cosa si intende per pipeline stall.

Stato soluzione: pending conferma KB ufficiale.

### MQ-530291CD71 - pipelining - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 11.

Si commenti la correttezza della seguente affermazione: "Il pipelining consente ad un maggiore numero di istruzioni di raggiungere il completamento, per unità di tempo, ma non diminuisce il tempo perché una istruzione venga completata".

Stato soluzione: pending conferma KB ufficiale.

### MQ-D8AFEE3FAB - pipelining - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 12.

Si chiarisca se una lunga sequenza di istruzioni, priva di salti condizionati, dia luogo ad una migliore o peggiore performance in una cpu con pipelining  I/O

Stato soluzione: pending conferma KB ufficiale.

### MQ-1B1786BD46 - io_dma_interrupt - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 13.

Si discuta la correttezza dell'affermazione "la gestione delle periferiche a controllo di programma consente di gestire periferiche più critiche in termini di latenza e capacità di trasferimento dati (banda passante) di quelle gestibili con la tecnica interruzione di programma".

Stato soluzione: pending conferma KB ufficiale.

### MQ-586868360A - io_dma_interrupt - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 14.

Si spieghi per quali aspetti la tecnica di ingresso/uscita chiamata accesso diretto alla memoria (DMA)è migliorativa rispetto alle tecniche di controllo di programma ed interruzione di programma.

Stato soluzione: pending conferma KB ufficiale.

### MQ-7E25860682 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 15.

Ha senso ipotizzare una architettura di I/O che utilizzi esclusivamente il DMA e non preveda la possibilità di interrupt?

Stato soluzione: pending conferma KB ufficiale.

### MQ-81CC04C633 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 16.

Come devono essere gestiti i registri della CPU in caso di interrupt?  ECCEZIONI

Stato soluzione: pending conferma KB ufficiale.

### MQ-A2C185D805 - eccezioni - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 17.

Descrivere quali operazioni effettua l'hardware nella attivazione di un gestore di eccezioni.

Stato soluzione: pending conferma KB ufficiale.

### MQ-829045358C - cache_memoria - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 18.

Si descrivano i vantaggi e gli svantaggi di avere più gestori delle eccezioni, a indirizzi predeterminati, dedicati a specifiche classi di eccezioni o interrupt.  CACHE

Stato soluzione: pending conferma KB ufficiale.

### MQ-BAEDD2F034 - cache_memoria - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 19.

Si descrivano i vantaggi e gli svantaggi di avere una cache di primo livello molto grande, ad esempio di alcuni megabyte.

Stato soluzione: pending conferma KB ufficiale.

### MQ-802223B55A - cache_memoria - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 20.

Si descrivano gli approcci chiamati write-through e write-back per la gestione delle scritture in memoria, chiarendo i vantaggi che ciascun approccio fornisce.

Stato soluzione: pending conferma KB ufficiale.

### MQ-8468A285C3 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 21.

Si motivi la scelta, comune in molti processori, di selezionare il blocco di cache da sostituire in modo casuale

Stato soluzione: pending conferma KB ufficiale.

### MQ-E79A1D22CD - cache_memoria - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 22.

Si descriva il funzionamento di una gerarchia di memoria che preveda più livelli di cache.

Stato soluzione: pending conferma KB ufficiale.

### MQ-1BFDD8D4B8 - cache_memoria - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 23.

Si descrivano gli approcci chiamati write-through e write-back per la gestione delle scritture in memoria, chiarendo i vantaggi che ciascun approccio fornisce.

Stato soluzione: pending conferma KB ufficiale.

### MQ-358A51CAF3 - cache_memoria - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 24.

Si descrivano i vantaggi e gli svantaggi di avere una cache di primo livello molto grande, ad esempio di alcuni megabyte.  DOMANDE CHIUSE SECONDA PARTE  I/O

Stato soluzione: pending conferma KB ufficiale.

### MQ-D7BB4373F8 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 1.

Con riferimento ai principi di funzionamento dell'I/O visti a lezione, rispetto all'I/O a controllo di programma e su Interruzione, la modalita' di I/O in DMA e', tra le altre cose:  ● un'alternativa del tutto comparabile in termini di efficienza, economia e prestazioni  alle altre tecniche di I/O  ● piu' efficiente in termini di uso del processore principale  ● piu' veloce in termini di tempo effettivo impiegato per il trasferimento dati  ● piu' economica in termini di componenti elettronici...

Stato soluzione: pending conferma KB ufficiale.

### MQ-A3CFB7590C - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 2.

Con riferimento ai principi di funzionamento dell'I/O visti a lezione, si indichi un motivo plausibile per cui la modalità di I/O in DMA e' piu' efficiente rispetto all'I/O a controllo di programma e ad Interruzione:  ● perchè il DMA è migliaia di volte più veloce della CPU nel trasferire i dati tra  Periferiche e Memoria  ● perche', a differenza della CPU, il DMA non deve effettuare busy wait  ● perche' il DMA e' migliaia di volte piu' veloce delle altre tecniche nel completare l'I/O  ● perc...

Stato soluzione: pending conferma KB ufficiale.

### MQ-79E93E1618 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 3.

Con riferimento ai principi di funzionamento dell'I/O, il DMA richiede una circuiteria apposita, con capacita' di accesso al bus e alle periferiche e per questo e' tipicamente realizzata da:  ● un circuito dedicato all'interno della CPU  ● un pezzo di codice situato nel gestore delle Eccezioni di sistema e attivato dalle  Interruzioni delle periferiche  ● un circuito dedicato all'interno della Memoria principale  ● un circuito dedicato, concettualmente pensabile interno alla Periferica

Stato soluzione: pending conferma KB ufficiale.

### MQ-054959A1DD - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 4.

Con riferimento ai principi di funzionamento dell'I/O, il processore dopo aver avviato il DMA:  ● e' libero di proseguire l'esecuzione di programmi  ● e' costretto a fare polling sulla periferica per verificare se e' pronta, e di conseguenza  abilitare e disabilitare il DMA  ● e' costretto a fare busy wait finche' i dati non sono stati trasferiti  ● e' costretto a controllare il DMA finche' il trasferimento non e' terminato

Stato soluzione: pending conferma KB ufficiale.

### MQ-746BFC41F3 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 5.

Con riferimento ai principi di funzionamento dell'I/O, il DMA richiede l'utilizzo di:   ● piu' tempo di CPU per poter completare il trasferimento dei dati  ● un set di istruzioni apposite per essere eseguito  ● meno registri periferica rispetto al controllo di programma  ● piu' registri periferica rispetto al controllo di programma

Stato soluzione: pending conferma KB ufficiale.

### MQ-D2B663CD77 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 6.

Con riferimento ai principi di funzionamento dell'I/O, nel caso di I/O Memory Mapped il bit di Ready di una periferica,fisicamente e' realizzato:  ● nel registro Status del coprocessore 0  ● nel registro Cause del coprocessore 0  ● nei circuiti di una periferica di I/O, ma appare come uno dei bit di una specifica  locazione dello spazio di indirizzamento di memoria  ● da una word di memoria RAM del sistema e quindi appare come uno dei bit di una  normale locazione di memoria  ● in un registro...

Stato soluzione: pending conferma KB ufficiale.

### MQ-9C2B740544 - io_dma_interrupt - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 7.

Con riferimento ai principi di funzionamento dell'I/O, nel caso di I/O Memory Mapped, la CPU puo' fare I/O:  ● solo con istruzioni del processore riservate all'I/O  ● solo nel gestore eccezioni  ● solo con il DMA  ● accedendo ai registi dati e controllo della periferica come se fossero normali  locazioni di memoria

Stato soluzione: pending conferma KB ufficiale.

### MQ-765AB3B54F - io_dma_interrupt - aperta
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 8.

Con riferimento ai principi di funzionamento dell'I/O, qual e' il vantaggio principale dell'I/O Memory Mapped?  ● Il set di istruzioni della CPU non deve essere esteso con istruzioni specifiche per  accedere ai dispositivi di I/O  ● Semplifica la circuiteria delle periferiche, che quindi sono piu' economiche  ● Permette l'I/O su Interruzione, altrimenti impossibile  ● E' piu' efficiente in termini di velocita' di trasferimento dati con le periferiche  ECCEZIONI

Stato soluzione: pending conferma KB ufficiale.

### MQ-672DEA4237 - eccezioni - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 9.

Quali registri generali deve preservare un gestore delle eccezioni MIPS?  ● tutti i registri generali utilizzati, compreso $at, ma esclusi $k1 e $k0  ● solo i registri $k1 e $k0  ● solo i registri del Coprocessore 0  ● i registri generali utilizzati e tutti i registri del Coprocessore 0

Stato soluzione: pending conferma KB ufficiale.

### MQ-87C6872CA9 - eccezioni - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 10.

Se il registro Cause assume il valore x, quale eccezione si e' verificata? x=0x00000100, 0x00000018, 0x00000200, 0x00000000, 0x00000020, 0x00000014, 0x00000030

Stato soluzione: pending conferma KB ufficiale.

### MQ-A9A747D670 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 11.

Nell'architettura di riferimento MIPS, secondo le convenzioni software utilizzate da PC SPIM, il gestore delle eccezioni puo' essere collocato:  ● solo a partire dalla locazione 0x80000180   ● ovunque nel segmento text  ● ovunque nel segmento data  ● ovunque in memoria  CACHE

Stato soluzione: pending conferma KB ufficiale.

### MQ-7BE9CD1647 - non_classificato - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 12.

Un segnale periodico ha periodo 5*10-5 s. Qual e' la frequenza ad esso associata?

Stato soluzione: pending conferma KB ufficiale.

### MQ-B1CA56CC4C - non_classificato - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 13.

Un segnale periodico ha frequenza di 33MHz. Qual e' il suo periodo?

Stato soluzione: pending conferma KB ufficiale.

### MQ-CB0E1ED7A2 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 14.

Considerando di avere una cache di x blocchi di y words, a che numero di blocco viene mappato l'indirizzo z(indirizzamento al byte) ? x= 16, 16, 4, 8, 8, 8 y= 4, 8, 8, 16, 4, 8 z= 64, 128, 128, 256, 64, 128

Stato soluzione: pending conferma KB ufficiale.

### MQ-E8D7AF5F2B - cache_memoria - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 15.

Data una macchina con 10 CPI per accessi solo in cache, 15 cicli di miss penalty (intesa come tempo di trasferimento blocco + accesso) e hit probability 0,8, qual e' il numero medio di CPI ?

Stato soluzione: pending conferma KB ufficiale.

### MQ-037B786795 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 16.

Data una macchina con 2.2 GHz di frequenza di clock, 10 CPI per accessi solo in cache,

Stato soluzione: pending conferma KB ufficiale.

### MQ-F9846A3B3F - cache_memoria - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 15.

cicli di miss penalty(intesa come tempo di trasferimento blocco + accesso) e hit probability 0,8, qual e' velocità media in istruzioni/sec?

Stato soluzione: pending conferma KB ufficiale.

### MQ-8A0F4BF241 - cache_memoria - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 17.

Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 2 word. Se la cache parte vuota e si esegue 2volte un loop che utilizza le locazioni di memoria 5, 2, 3, 4, 4, quanti miss ci saranno?

Stato soluzione: pending conferma KB ufficiale.

### MQ-D4D1DB3C3A - cache_memoria - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 18.

Si supponga di avere una cache a mappaggio diretto con 4 blocchi da 2 word. Se la cache parte vuota e si esegue 6 volte un loop che utilizza le locazioni di memoria 7, 5, 6, 4, 7 (indirizzamento alla word, non al byte), quanti miss ci saranno ?

Stato soluzione: pending conferma KB ufficiale.

### MQ-D22200AE3C - cache_memoria - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 19.

Si supponga di scrivere dati in maniera sequenziale in un vettore posizionato in memoria da 0x00100000 a0x0010007FF (estremi inclusi, indirizzamento al byte). Vi sia una cache a mappaggio diretto con 16 blocchi da 4 word; se la cache, inizialmente vuota, alloca sulla scrittura e adotta una politica di write-back, quanti write-back ci saranno dopo aver scritto tutto il vettore?  DATAPATH

Stato soluzione: pending conferma KB ufficiale.

### MQ-1FE15C74B5 - pipelining - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 20.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di controllo per la implementazione delle istruzioni add, and, beq, j, lw, or, slt, sub, sw, si chiede la lista di tutte le istruzioni in cui x  avviene una scrittura nel register file:  ● tutte le istruzioni R-type (add, and, or, slt, sub)  ● add, and, lw, or, slt, sub   ● add, lw, or, sub, sw  ● tutte meno beq e j la ALU usa il registro A come sorgente di una delle sue operazio...

Stato soluzione: pending conferma KB ufficiale.

### MQ-248DA49BC8 - eccezioni - esercizio
Fonte: `ARCHI-RAC-2223_DomandeQuiz`, domanda 21.

Facendo riferimento alla CPU multiciclo vista a lezione, riportata per comodita' in figura, e alla relativa logica di controllo, si supponga di affrontare in modo diverso da quanto visto a lezione il problema di salvare il PC in EPC per la gestione delle eccezioni. Si supponga di salvare all'inizio di ogni istruzione (fase di fetch) il valore del PC in EPC,utilizzando hardware apposito, in modo da evitare la sottrazione di 4 necessaria se il salvataggio avviene nelle fasi successive. Tale sol...

Stato soluzione: pending conferma KB ufficiale.

