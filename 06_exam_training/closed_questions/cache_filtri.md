# Domande chiuse - Cache

Fonte: `Esercitazione10-Cache.pdf`. Affidabilita: alta.

## Direct-mapped

### Domanda
In una cache direct-mapped con blocchi da 1 word e indirizzi alla word, l'indice si calcola come:

- [x] `indirizzo % numero_blocchi_cache`
- [ ] `indirizzo / numero_blocchi_cache` senza resto
- [ ] `tag + offset`
- [ ] sempre 0

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
In una cache direct-mapped con 32 blocchi da 1 word, quanti bit servono per l'indice?

- [ ] 3
- [ ] 4
- [x] 5
- [ ] 32

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
In una cache direct-mapped da 32 blocchi, gli indirizzi mappati nel blocco 13 soddisfano:

- [x] `indirizzo % 32 = 13`
- [ ] `indirizzo % 13 = 32`
- [ ] `indirizzo / 32 = 13`
- [ ] `tag = 32`

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
L'indirizzo 301 e' mappato nel blocco 13 di una cache direct-mapped da 32 blocchi?

- [x] si', perche' `301 % 32 = 13`
- [ ] no, perche' `301 % 32 = 45`
- [ ] si', perche' `301 % 64 = 13`
- [ ] no, perche' non e' binario

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
L'indirizzo 301 e' mappato nel blocco 13 di una cache direct-mapped da 64 blocchi?

- [ ] si'
- [x] no, perche' `301 % 64 = 45`
- [ ] si', perche' `301 % 32 = 13`
- [ ] sempre si'

Fonte: `Esercitazione10-Cache.pdf`

---

## TAG / INDEX / OFFSET

### Domanda
In un indirizzo cache, il TAG e':

- [x] la parte alta non usata per indice e offset
- [ ] sempre l'ultimo bit
- [ ] il bit di validita
- [ ] il contenuto del dato

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Con blocchi da 4 word e indirizzi al byte, quanti bit di offset servono?

- [ ] 2
- [ ] 3
- [x] 4
- [ ] 8

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Con blocchi da 4 word e indirizzi alla word, quanti bit servono per selezionare la parola nel blocco?

- [ ] 1
- [x] 2
- [ ] 4
- [ ] 8

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Cache direct-mapped da 16 blocchi, blocchi da 2 word, indirizzo alla word `301 = 100101101`: il TAG e':

- [x] `1001`
- [ ] `0110`
- [ ] `1`
- [ ] `301`

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Cache direct-mapped, 32 word totali, blocchi da 4 word, indirizzi da 16 bit: i bit del TAG sono:

- [ ] 3
- [ ] 8
- [x] 11
- [ ] 16

Fonte: `Esercitazione10-Cache.pdf`

---

## Simulazioni hit/miss

### Domanda
Nell'esercizio con cache da 8 blocchi e sequenza `22,26,22,26,16,3,16,18,16`, la sequenza hit/miss e':

- [x] `M, M, H, H, M, M, H, M, H`
- [ ] `M, H, M, H, M, H, M, H, M`
- [ ] sempre miss
- [ ] sempre hit

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Nell'esercizio con blocchi da 4 word e sequenza `1,4,8,5,33,66,32,56,9,11,4,43,88,6,32`, il risultato e':

- [x] `9 miss` e `6 hit`
- [ ] `6 miss` e `9 hit`
- [ ] solo hit
- [ ] solo miss

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Nell'esercizio con ciclo ripetuto 10 volte sugli indirizzi `0,1,2,3,4`, con cache direct-mapped da 4 blocchi di 2 word, i miss totali sono:

- [ ] 1
- [ ] 2
- [x] 3
- [ ] 10

Fonte: `Esercitazione10-Cache.pdf`

---

## Dimensione cache

### Domanda
In MIPS, una cache direct-mapped da 64 KiB con blocchi da 4 word ha quanti bit di TAG?

- [ ] 12
- [x] 16
- [ ] 18
- [ ] 32

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
In MIPS, una cache direct-mapped da 16 KiB di dati con blocchi da 4 word ha quanti bit di TAG?

- [ ] 10
- [ ] 16
- [x] 18
- [ ] 32

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Per calcolare la dimensione totale della cache bisogna includere:

- [x] dati, tag e valid bit
- [ ] solo i dati
- [ ] solo il tag
- [ ] solo l'indice

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Nell'esercizio 9, la dimensione totale della cache e':

- [ ] 16 KiB esatti
- [x] 147 Kibit circa 18 KiByte
- [ ] 64 KiB
- [ ] 32 bit

Fonte: `Esercitazione10-Cache.pdf`

---

## Fully-associative e LRU

### Domanda
In una cache fully-associative un blocco puo' essere caricato:

- [x] in qualunque riga della cache
- [ ] solo nella riga con stesso indice
- [ ] solo nella riga zero
- [ ] solo se il tag e' nullo

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
LRU significa:

- [x] Least Recently Used
- [ ] Last Register Used
- [ ] Load Recently Updated
- [ ] Least Random Unit

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Nell'esercizio 12, la cache direct-mapped C1 produce:

- [x] 9 miss e 0 hit
- [ ] 6 miss e 3 hit
- [ ] 3 miss e 6 hit
- [ ] solo hit

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Nell'esercizio 12, la cache fully-associative con LRU produce:

- [ ] 9 miss e 0 hit
- [x] 6 miss e 3 hit
- [ ] 3 miss e 6 hit
- [ ] solo miss

Fonte: `Esercitazione10-Cache.pdf`

---

## Prestazioni

### Domanda
Se `P(hit)=0,75`, allora `P(miss)` e':

- [ ] 0,75
- [x] 0,25
- [ ] 1,75
- [ ] 15

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Nell'esercizio 10, il numero medio di cicli per accesso alla memoria e':

- [ ] 5
- [x] 7,5
- [ ] 15
- [ ] 20

Fonte: `Esercitazione10-Cache.pdf`

---

### Domanda
Nell'esercizio 11, la velocita media e':

- [ ] 100 milioni istr/sec
- [x] 200 milioni istr/sec
- [ ] 600 milioni istr/sec
- [ ] 3 istr/sec

Fonte: `Esercitazione10-Cache.pdf`

---

## Gerarchie di memoria e cache 2025-2026

### Domanda
Una gerarchia di memoria serve per:

- [x] combinare livelli con velocita, dimensione e costo diversi
- [ ] eliminare completamente la memoria centrale
- [ ] sostituire i registri con il disco
- [ ] rendere tutte le memorie identiche

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
Avvicinandosi alla CPU, in una gerarchia di memoria:

- [x] aumenta la velocita e diminuisce la capacita
- [ ] diminuisce la velocita e aumenta la capacita
- [ ] aumenta sempre la capacita
- [ ] il costo per bit diventa nullo

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
La localita temporale indica che:

- [x] un elemento usato ora tende a essere riusato dopo poco
- [ ] si accedono solo indirizzi lontani
- [ ] la cache non serve
- [ ] ogni accesso e' casuale

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
La localita spaziale indica che:

- [x] dopo un accesso si tende ad accedere a indirizzi vicini
- [ ] lo stesso dato non viene mai riusato
- [ ] i dati sono sempre sul disco
- [ ] il tag viene ignorato

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
Il miss rate e':

- [x] `1 - hit rate`
- [ ] sempre uguale a hit rate
- [ ] sempre 0
- [ ] il numero di bit del tag

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
In una cache direct mapped:

- [x] ogni blocco di memoria corrisponde a una specifica locazione in cache
- [ ] ogni blocco puo' stare ovunque
- [ ] non esiste index
- [ ] non si usa il tag

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
In una cache fully associative:

- [x] ogni blocco puo' essere collocato in qualsiasi locazione della cache
- [ ] ogni blocco ha una sola locazione obbligata
- [ ] non serve cercare il blocco
- [ ] si usa sempre solo un comparatore

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
In una cache set associative:

- [x] ogni blocco ha un numero fisso di possibili locazioni in un set
- [ ] ogni blocco puo' stare solo in una linea
- [ ] non esistono set
- [ ] non si usa mai LRU

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
Il tag serve a:

- [x] verificare se il blocco in cache corrisponde al blocco richiesto
- [ ] selezionare il byte nella word
- [ ] indicare solo il valid bit
- [ ] contare i miss

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
L'index serve a:

- [x] selezionare il blocco o la linea della cache
- [ ] selezionare il byte nella word
- [ ] indicare se il dato e' dirty
- [ ] calcolare il CPI

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
L'offset serve a:

- [x] selezionare byte o word specifica nel blocco
- [ ] scegliere la politica di sostituzione
- [ ] indicare il miss rate
- [ ] sostituire il tag

Fonte: `GerarchieDiMemorieCache_1.pdf`

---

### Domanda
In direct mapped, se c'e' un conflict miss:

- [x] si rimpiazza la linea corrispondente
- [ ] si sceglie tra tutte le linee
- [ ] si applica sempre LFU globale
- [ ] non si puo' caricare il blocco

Fonte: `GerarchieDiMemorieCache_2.pdf`

---

### Domanda
LRU sostituisce:

- [x] il blocco usato meno recentemente
- [ ] il blocco piu' recentemente usato
- [ ] un blocco casuale
- [ ] il blocco piu' frequentemente usato

Fonte: `GerarchieDiMemorieCache_2.pdf`

---

### Domanda
FIFO sostituisce:

- [x] il blocco piu' vecchio, caricato per primo
- [ ] il blocco meno frequentemente usato
- [ ] il blocco piu' recente
- [ ] sempre il blocco con tag piu' alto

Fonte: `GerarchieDiMemorieCache_2.pdf`

---

### Domanda
LFU sostituisce:

- [x] il blocco meno frequentemente usato
- [ ] il blocco piu' recente
- [ ] il blocco caricato per primo
- [ ] un blocco casuale

Fonte: `GerarchieDiMemorieCache_2.pdf`

---

### Domanda
MRU sostituisce:

- [x] il blocco piu' recentemente usato
- [ ] il blocco meno recentemente usato
- [ ] il blocco meno frequente
- [ ] il blocco con valid bit a 1

Fonte: `GerarchieDiMemorieCache_2.pdf`

---

### Domanda
Write-through significa che:

- [x] si scrive sia in cache sia nel livello inferiore
- [ ] si scrive solo in cache
- [ ] non si scrive mai
- [ ] si elimina il tag

Fonte: `GerarchieDiMemorieCache_2.pdf`

---

### Domanda
Write-back richiede tipicamente:

- [x] un dirty bit
- [ ] solo il Program Counter
- [ ] nessun bit aggiuntivo
- [ ] il registro Cause

Fonte: `GerarchieDiMemorieCache_2.pdf`

---

### Domanda
Write allocate significa che in caso di write miss:

- [x] il blocco viene caricato in cache e poi scritto
- [ ] si scrive solo in memoria inferiore senza caricare in cache
- [ ] si ignora la scrittura
- [ ] si usa sempre MRU

Fonte: `GerarchieDiMemorieCache_2.pdf`

---

### Domanda
No-write allocate significa che in caso di write miss:

- [x] si scrive direttamente nel livello inferiore senza trasferire il blocco in cache
- [ ] si carica sempre il blocco in cache
- [ ] si applica sempre LRU
- [ ] si aggiorna solo il valid bit

Fonte: `GerarchieDiMemorieCache_2.pdf`
