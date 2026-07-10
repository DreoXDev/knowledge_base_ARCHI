# Domande chiuse - Reti sequenziali

Fonte: `8 - Reti Sequenziali (all).pdf`. Affidabilita: alta.

## Combinatori vs sequenziali

### Domanda
Un circuito combinatorio calcola funzioni che dipendono:

- [x] solo dagli input correnti
- [ ] dallo stato precedente
- [ ] dal contenuto dei latch
- [ ] solo dal clock

Fonte: `8 - Reti Sequenziali (all).pdf`

---

## SR latch - casi animati

### Domanda
In un S-R latch con NOR, cosa succede con `S=0, R=0`?

- [x] mantiene il valore precedente
- [ ] forza `Q=1`
- [ ] forza `Q=0`
- [ ] produce sempre configurazione proibita

Fonte: `SR-Latch.ppsx`

---

### Domanda
In un S-R latch con NOR, cosa succede con `S=0, R=1`?

- [ ] set
- [x] reset
- [ ] hold
- [ ] configurazione proibita

Fonte: `SR-Latch.ppsx`

---

### Domanda
In un S-R latch con NOR, cosa succede con `S=1, R=0`?

- [x] set
- [ ] reset
- [ ] hold
- [ ] configurazione proibita

Fonte: `SR-Latch.ppsx`

---

### Domanda
In un S-R latch con NOR, la configurazione `S=1, R=1` produce:

- [ ] `Q=1, Q'=0`
- [ ] `Q=0, Q'=1`
- [x] `Q=0, Q'=0`
- [ ] mantiene sempre `Old_Q`

Fonte: `SR-Latch.ppsx`

---

### Domanda
Perche' `S=1, R=1` e' una configurazione non valida in un S-R latch con NOR?

- [ ] perche' produce `Q=1, Q'=1`
- [x] perche' produce `Q=0, Q'=0`, violando la complementarieta
- [ ] perche' mantiene il valore precedente
- [ ] perche' equivale a reset valido

Fonte: `SR-Latch.ppsx`

---

### Domanda
Nel caso `S=0, R=1, Old_Q=1`, il risultato finale e':

- [ ] `Q=1, Q'=0`
- [x] `Q=0, Q'=1`
- [ ] `Q=0, Q'=0`
- [ ] indefinito

Fonte: `SR-Latch.ppsx`

---

### Domanda
Nel caso `S=1, R=0, Old_Q=0`, il risultato finale e':

- [x] `Q=1, Q'=0`
- [ ] `Q=0, Q'=1`
- [ ] `Q=0, Q'=0`
- [ ] mantiene sempre `Old_Q=0`

Fonte: `SR-Latch.ppsx`

---

### Domanda
Un circuito sequenziale calcola funzioni che dipendono anche da:

- [ ] solo ingressi correnti
- [x] uno stato memorizzato
- [ ] solo porte AND
- [ ] solo segnali di reset

Fonte: `8 - Reti Sequenziali (all).pdf`

---

## Famiglie

### Domanda
Quale tra questi e' un esempio di circuito sequenziale asincrono?

- [x] SR latch
- [ ] D flip-flop
- [ ] ALU
- [ ] decoder

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Quale tra questi e' un esempio di circuito sequenziale sincrono?

- [ ] SR latch puro
- [x] Flip-flop
- [ ] porta OR
- [ ] decoder

Fonte: `8 - Reti Sequenziali (all).pdf`

---

## Clock

### Domanda
La frequenza del clock e':

- [ ] `T`
- [x] `1/T`
- [ ] `T^2`
- [ ] indipendente dal periodo

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Il clock e' tipicamente rappresentato come:

- [ ] una tensione costante
- [x] un'onda quadra periodica
- [ ] una porta NOR
- [ ] un indirizzo di memoria

Fonte: `8 - Reti Sequenziali (all).pdf`

---

## SR latch

### Domanda
Un SR latch con porte NOR e' composto da:

- [ ] due porte AND indipendenti
- [x] due porte NOR concatenate
- [ ] un solo mux
- [ ] una ALU a 1 bit

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Nel SR latch, `S` significa:

- [x] Set
- [ ] Store
- [ ] Shift
- [ ] Select

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Nel SR latch, `R` significa:

- [x] Reset
- [ ] Read
- [ ] Register
- [ ] Ripple

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Nel SR latch, la combinazione `S=0, R=0`:

- [x] mantiene il valore precedente
- [ ] forza Q=1
- [ ] forza Q=0
- [ ] e' sempre instabile

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Nel SR latch, la combinazione `S=1, R=0`:

- [x] forza Q=1
- [ ] forza Q=0
- [ ] mantiene il valore precedente
- [ ] produce Q=Q'=1

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Nel SR latch, la combinazione `S=0, R=1`:

- [ ] forza Q=1
- [x] forza Q=0
- [ ] mantiene il valore precedente
- [ ] e' il caso di set

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Nel SR latch con NOR, la combinazione `S=1, R=1`:

- [ ] mantiene il valore precedente
- [ ] e' sempre corretta
- [x] viola la complementarieta' tra Q e Q'
- [ ] equivale a clock deasserted

Fonte: `8 - Reti Sequenziali (all).pdf`

---

## D latch / flip-flop

### Domanda
Nel D latch, quando il clock e' deasserted:

- [x] viene mantenuto il valore precedente
- [ ] Q segue sempre D
- [ ] S e R sono entrambi 1
- [ ] il circuito diventa combinatorio puro

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Nel D latch, quando il clock e' asserted:

- [x] viene memorizzato un valore in funzione di D
- [ ] il valore D viene ignorato
- [ ] il latch e' sempre instabile
- [ ] il clock non ha effetto

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Un D flip-flop e' realizzato ponendo in serie:

- [x] due D latch, master e slave
- [ ] due ALU
- [ ] due decoder
- [ ] due porte XOR

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Un flip-flop e' tipicamente:

- [ ] level-sensitive
- [x] edge-triggered
- [ ] senza stato
- [ ] sempre asincrono

Fonte: `8 - Reti Sequenziali (all).pdf`

---

## Register file

### Domanda
Un registro a 32 bit puo' essere costruito con:

- [x] 32 D flip-flop
- [ ] 1 solo latch
- [ ] 32 ALU
- [ ] 1 decoder

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Nel register file, il decoder serve principalmente a:

- [x] selezionare il registro da scrivere
- [ ] sommare due registri
- [ ] invertire il clock
- [ ] generare il valore della ALU

Fonte: `8 - Reti Sequenziali (all).pdf`

---

### Domanda
Nel datapath, il segnale `Write` determina:

- [x] se al fronte di clock il valore D deve essere memorizzato
- [ ] quale operazione fa la ALU
- [ ] la frequenza del clock
- [ ] il valore di Q'

Fonte: `8 - Reti Sequenziali (all).pdf`
