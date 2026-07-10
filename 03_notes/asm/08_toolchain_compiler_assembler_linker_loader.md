# Catena programmativa: compilatore, assembler, linker, loader

Fonte: `Lezione4-ASM-2025.pdf`, slide 5-13. Affidabilita: alta.

## Compilatore

Il compilatore traduce un programma scritto in linguaggio ad alto livello in linguaggio assembly.

Osservazione: spesso con "compilazione" si intende l'intero processo che porta dal linguaggio ad alto livello al linguaggio macchina, perche' assembler e linker possono essere integrati nel processo.

## Assembler

L'assembler traduce il programma assembly in linguaggio macchina, producendo un file oggetto.

Compiti:

- converte codici mnemonici in codici binari;
- gestisce etichette;
- gestisce pseudoistruzioni;
- gestisce numeri in basi diverse;
- costruisce la tabella dei simboli del modulo.

## Linker

Il linker combina file oggetto e librerie per produrre un eseguibile.

Compiti:

- inserisce in memoria in modo simbolico codice e moduli dati;
- determina indirizzi di dati ed etichette;
- corregge riferimenti interni ed esterni;
- risolve riferimenti sospesi a etichette esterne;
- genera il file eseguibile.

## Loader

Il loader carica l'eseguibile in memoria e prepara l'esecuzione.

Compiti:

- legge l'intestazione del file eseguibile;
- determina lunghezza dei segmenti testo e dati;
- crea spazio di indirizzamento;
- copia istruzioni e dati in memoria;
- copia eventuali parametri nello stack;
- inizializza registri e stack pointer;
- chiama la procedura di startup;
- la startup chiama `main`;
- quando `main` termina, la startup termina il programma con una system call `exit`.

## Schema complessivo

```text
source file
   -> assembler
object file
   -> linker + librerie
executable file
   -> loader
programma in memoria
```

