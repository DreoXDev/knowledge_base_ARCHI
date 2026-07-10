# Domande aperte - Cache

Fonte: `Esercitazione10-Cache.pdf`. Affidabilita: alta.

## Spiega il mappaggio diretto

Punti:

- ogni blocco di memoria puo' andare in una sola posizione della cache;
- con blocchi da 1 word e indirizzi alla word: `index = indirizzo % numero_blocchi`;
- se il numero blocchi e' potenza di due, l'indice corrisponde agli ultimi bit;
- blocchi diversi possono avere stesso indice e causare conflitti;
- il tag serve a distinguere quale blocco e' davvero presente.

---

## Spiega TAG, INDEX e OFFSET

Punti:

- indirizzo diviso in `TAG | INDEX | OFFSET`;
- index seleziona riga cache;
- offset seleziona word/byte dentro il blocco;
- tag distingue i blocchi di memoria che mappano sulla stessa riga;
- con indirizzi al byte e blocchi da 4 word l'offset e' 4 bit;
- formula: `tag_bits = address_bits - index_bits - offset_bits`.

---

## Spiega come simulare hit/miss in una cache direct-mapped

Punti:

- calcola index e tag;
- controlla valid bit;
- se invalid, miss;
- se valid e tag uguale, hit;
- se valid e tag diverso, miss con sostituzione;
- su miss aggiorna riga con nuovo tag e dato;
- in cache inizialmente vuota i primi accessi a righe nuove sono miss.

---

## Spiega come calcolare la dimensione totale di una cache

Punti:

- non basta contare i dati;
- per ogni blocco servono dati, tag e valid bit;
- calcolare numero blocchi;
- calcolare bit dati per blocco;
- calcolare tag;
- aggiungere 1 valid bit;
- moltiplicare per numero blocchi.

---

## Spiega la differenza tra direct-mapped e fully-associative

Punti:

- direct-mapped: ogni blocco di memoria ha una sola riga possibile;
- fully-associative: un blocco puo' stare in qualunque riga;
- fully-associative riduce conflict miss;
- se cache piena serve politica di rimpiazzamento;
- LRU sostituisce il blocco usato meno recentemente.

---

## Spiega come si calcolano le prestazioni con hit probability e miss penalty

Punti:

- `P(miss)=1-P(hit)`;
- usare media pesata secondo la convenzione della traccia;
- esempio slide: `0,75*5 + 0,25*15 = 7,5`;
- per istruzioni/sec: `frequenza_clock / CPI_medio`;
- esempio: `600MHz / 3 = 200 milioni istr/sec`.

---

## Spiega perche' si usa una gerarchia di memoria

Punti:

- memoria ideale sarebbe grande, veloce ed economica;
- questo non e' possibile;
- memorie piu' veloci costano di piu' per bit;
- si usano piu' livelli;
- vicino alla CPU: veloce, piccolo, costoso;
- lontano dalla CPU: grande, lento, economico;
- i dati vengono trasferiti tra livelli adiacenti.

---

## Spiega il principio di localita

Punti:

- un programma accede solo a una piccola porzione dello spazio di indirizzamento;
- localita temporale: riuso dello stesso elemento dopo poco tempo;
- localita spaziale: accesso a elementi con indirizzi vicini;
- la cache sfrutta entrambe;
- i programmi non vedono la gerarchia.

---

## Spiega hit, miss, hit rate e miss rate

Punti:

- hit: dato trovato;
- miss: dato non trovato, serve livello sottostante;
- hit rate: frazione accessi trovati;
- miss rate: frazione accessi non trovati;
- `miss rate = 1 - hit rate`;
- tempo di hit;
- tempo di miss.

---

## Confronta direct mapped, fully associative e set associative

Punti:

- direct mapped: una sola possibile locazione, semplice e veloce, piu' conflict miss;
- fully associative: ogni blocco puo' stare ovunque, ricerca in tutte le linee, costosa perche' serve ricerca parallela;
- set associative: compromesso, un blocco puo' stare in N locazioni del suo set, richiede piu' comparatori e multiplexer.

---

## Spiega il valid bit e il dirty bit

Punti:

- valid bit indica se la linea contiene dati validi;
- a cache vuota `valid = 0`;
- hit richiede valid bit attivo e tag uguale;
- dirty bit indica se i dati sono stati modificati in cache;
- dirty bit serve con write-back;
- se dirty = 1, prima del rimpiazzo bisogna scrivere in RAM.

---

## Spiega la gestione di un miss in lettura

Punti:

- CPU in stallo;
- invio indirizzo a memoria;
- lettura dal livello inferiore;
- scrittura in cache di dato, tag e valid bit;
- riavvio dell'istruzione che ha causato il miss.

---

## Spiega le politiche di sostituzione

Punti:

- direct mapped: non c'e' scelta;
- fully associative: tutti i blocchi candidati;
- set associative: scelta dentro il set;
- Random;
- LRU;
- FIFO;
- LFU;
- MRU;
- LRU sfrutta localita temporale.

---

## Spiega LRU

Punti:

- Least Recently Used;
- sostituisce il blocco meno recentemente usato;
- usa lista ordinata, contatori o bit;
- contatore globale aumenta a ogni accesso;
- contatore locale aggiornato per il blocco acceduto;
- in set associative si applica solo dentro il set.

---

## Spiega write-through e write-back

Punti:

- scrivere solo in cache crea incoerenza;
- write-through: scrive cache e livello inferiore, semplice e coerente, lento e piu' traffico bus;
- write-back: scrive solo in cache, aggiorna livello inferiore quando blocco dirty viene sostituito, richiede dirty bit, meno traffico ma piu' complesso.

---

## Spiega write allocate e no-write allocate

Punti:

- write miss = scrittura su blocco non presente in cache;
- write allocate: carica blocco in cache e poi scrive, tipico con write-back;
- no-write allocate: scrive direttamente nel livello inferiore, tipico con write-through.

---

## Spiega perche' blocchi piu' grandi possono aumentare la miss penalty

Punti:

- blocchi grandi sfruttano localita spaziale;
- possono ridurre miss;
- pero' aumentano costo di ogni miss;
- se troppo grandi rispetto alla cache riducono il numero di blocchi disponibili;
- miss penalty = latenza prima parola + trasferimento resto blocco.
