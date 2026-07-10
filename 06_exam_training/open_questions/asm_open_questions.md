# Domande aperte - ASM MIPS

Fonte: `Esercitazione3-ASM.pdf`. Affidabilita: alta.

## Tracciare l'esecuzione di istruzioni aritmetiche

Data una sequenza di `add`/`sub` e valori iniziali nei registri, calcolare i valori finali.

Metodo:

- eseguire una istruzione alla volta;
- aggiornare solo il registro destinazione;
- usare valori gia' aggiornati nelle istruzioni successive.

---

## Spiegare differenza tra `lw` e `la`

Punti:

- label = indirizzo;
- `la` carica indirizzo;
- `lw` carica contenuto in memoria;
- offset in byte.

---

## Scrivere un ciclo su array di word

Punti:

- inizializzare puntatore;
- inizializzare contatore;
- leggere con `lw`;
- aggiornare valore;
- salvare con `sw`;
- avanzare puntatore di 4;
- branch per ripetere.

---

## Tradurre un if-then-else in MIPS

Punti:

- usare branch per casi positivi/negativi/zero;
- usare label `then`, `else`, `fine`;
- usare `j fine` per non eseguire piu' rami;
- salvare risultato con `sw`.

---

## Spiegare procedure foglia e non foglia

Punti:

- `jal` salva return address in `$ra`;
- `jr $ra` ritorna;
- procedura foglia non chiama altre procedure;
- procedura non foglia deve salvare `$ra`;
- stack pointer cresce verso indirizzi piu' bassi;
- usare `addi $sp, $sp, -4`, `sw`, `lw`, `addi $sp, $sp, 4`.

---

## Spiega la catena programmativa

Punti da includere:

- linguaggio alto livello;
- compilatore;
- assembly;
- assembler;
- file oggetto;
- linker;
- file eseguibile;
- loader;
- programma caricato in memoria.

---

## Spiega il ruolo dell'assembler

Punti:

- traduce assembly in linguaggio macchina;
- gestisce mnemonici;
- gestisce registri simbolici;
- gestisce label;
- costruisce tabella dei simboli;
- gestisce pseudoistruzioni;
- lavora in due passi per risolvere riferimenti in avanti.

---

## Spiega il ruolo del linker

Punti:

- unisce file oggetto e librerie;
- risolve riferimenti interni ed esterni;
- corregge riferimenti in sospeso;
- genera il file eseguibile.

---

## Spiega il ruolo del loader

Punti:

- legge intestazione dell'eseguibile;
- crea spazio di indirizzamento;
- copia testo e dati in memoria;
- inizializza registri e stack pointer;
- chiama startup;
- startup chiama main;
- alla fine termina il programma.

---

## Spiega le direttive dell'assemblatore

Punti:

- non sono istruzioni macchina;
- danno indicazioni all'assembler;
- `.data`;
- `.text`;
- `.word`;
- `.byte`;
- `.globl`;
- servono per segmenti, dati e simboli.

---

## Spiega pseudoistruzioni e fai esempi

Punti:

- pseudoistruzione = assembly senza istruzione macchina corrispondente diretta;
- tradotta dall'assembler in una sequenza;
- `li $s0, 4000000` -> `lui` + `ori`;
- `move $t0, $t1` -> `add $t0, $zero, $t1`.

---

## Come si carica una costante di 32 bit in MIPS?

Punti:

- immediato da 16 bit;
- dividere costante in parte alta e bassa;
- `lui` carica parte alta;
- `ori` completa parte bassa;
- esempio `4000000 = 0x003D0900`.

---

## Spiega `jal` e `jr`

Punti:

- `jal` significa jump and link;
- salta alla procedura;
- salva in `$ra` l'indirizzo dell'istruzione successiva;
- `$ra` e' registro 31;
- `jr registro` salta all'indirizzo contenuto nel registro;
- `jr $ra` torna al chiamante.

---

## Spiega il passaggio parametri in MIPS

Punti:

- `$a0-$a3` per parametri;
- `$v0-$v1` per risultati;
- e' una convenzione software;
- dal punto di vista hardware sono registri normali;
- parametri possono essere dati o indirizzi;
- collegamento con `lw` e `la`.

---

## Spiega i sei passi di una procedura

Punti:

1. impostare parametri;
2. trasferire controllo;
3. acquisire risorse;
4. eseguire compito;
5. mettere risultato in luogo accessibile al chiamante;
6. restituire controllo.

---

## Spiega syscall MIPS

Punti:

- simula chiamate al sistema operativo;
- analoga a chiamata a procedura;
- codice syscall in `$v0`;
- parametri in `$a0-$a3`;
- eseguire `syscall`;
- esempio `print_int` codice 1 per valore;
- esempio `print_string` codice 4 per indirizzo.

---

## Scrivere una procedura che somma due interi

Punti:

- parametri in `$a0`, `$a1`;
- risultato in `$v0`;
- `add $v0, $a0, $a1`;
- ritorno con `jr $ra`.

---

## Calcolare lunghezza di una stringa

Punti:

- stringa termina con `\0`;
- passare indirizzo in `$a0`;
- usare `lb`;
- incrementare puntatore di 1;
- contare caratteri fino al terminatore;
- restituire risultato in `$v0`.

---

## Spiega la differenza tra registri `$t` e `$s`

Punti:

- `$t` sono temporary;
- procedura chiamata puo' modificarli;
- se il chiamante vuole conservarli, li salva prima della chiamata;
- `$s` sono saved temporaries;
- la procedura chiamata deve preservarli se li usa;
- si salvano sullo stack.

---

## Spiega procedure foglia e non foglia

Punti:

- foglia = non chiama altre procedure;
- non foglia = chiama altre procedure;
- ogni `jal` sovrascrive `$ra`;
- procedura non foglia deve salvare `$ra`;
- salvare e ripristinare avviene sullo stack.

---

## Spiega uso dello stack nelle procedure

Punti:

- parametri oltre i primi 4;
- registri salvati;
- return address;
- frame pointer;
- variabili locali;
- dati con lifetime limitato alla procedura;
- stack cresce verso indirizzi piu' bassi;
- `$sp` decrementato all'inizio e incrementato alla fine.

---

## Spiega stack frame, `$sp` e `$fp`

Punti:

- stack frame = blocco di memoria associato a una procedura;
- `$sp` punta alla prima parola del frame;
- `$fp` punta all'ultima parola del frame;
- frame spesso multiplo di 8 byte;
- esempio frame da 32 byte:
  - `addi $sp, $sp, -32`;
  - `addi $fp, $sp, 28`;
  - `sw $ra, 0($fp)`.

---

## Descrivi prologo ed epilogo di procedura

Punti:

- prologo:
  - allocare frame;
  - salvare registri da preservare;
  - impostare `$fp`;
- epilogo:
  - mettere risultato in `$v0/$v1`;
  - ripristinare registri;
  - liberare frame;
  - `jr $ra`.

---

## Spiega l'esercizio `min_array`

Punti:

- `main` passa indirizzo array in `$a0`;
- passa dimensione in `$a1`;
- chiama `min_array`;
- `min_array` e' non foglia perche' chiama `min2numeri`;
- salva `$ra` e registri necessari sullo stack;
- `min2numeri` confronta due numeri con `slt`;
- il minimo finale rimane in `$v0`;
- `main` stampa `$v0` tramite syscall `print_int`.
