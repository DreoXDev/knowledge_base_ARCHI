# Domande chiuse - ALU

Fonte: `6 - Reti Combinatorie (2).pdf`. Affidabilita: alta.

## Definizione

### Domanda
La ALU e':

- [x] la parte del processore che svolge operazioni aritmetico-logiche
- [ ] la memoria principale
- [ ] il registro del program counter
- [ ] il circuito che genera il clock

Fonte: `6 - Reti Combinatorie (2).pdf`

---

### Domanda
La ALU e' composta principalmente da:

- [x] circuiti combinatori
- [ ] soli circuiti sequenziali
- [ ] memoria RAM
- [ ] istruzioni assembly

Fonte: `6 - Reti Combinatorie (2).pdf`

---

## Full-adder

### Domanda
Un full-adder a 1 bit ha in ingresso:

- [ ] solo `a` e `b`
- [x] `a`, `b`, `CarryIn`
- [ ] solo `CarryOut`
- [ ] solo `Operation`

Fonte: `6 - Reti Combinatorie (2).pdf`

---

### Domanda
Il `CarryOut` di un full-adder vale 1 quando:

- [ ] esattamente un ingresso vale 1
- [x] almeno due tra `a`, `b`, `CarryIn` valgono 1
- [ ] tutti gli ingressi valgono 0
- [ ] il selettore vale 0

Fonte: `6 - Reti Combinatorie (2).pdf`

---

### Domanda
La formula semplificata del `CarryOut` e':

- [x] `a*b + a*CarryIn + b*CarryIn`
- [ ] `a + b + CarryIn`
- [ ] `a XOR b`
- [ ] `NOT(a+b)`

Fonte: `6 - Reti Combinatorie (2).pdf`

---

## Sottrazione

### Domanda
In complemento a 2, `a - b` puo' essere calcolato come:

- [x] `a + (b' + 1)`
- [ ] `a + b`
- [ ] `a OR b`
- [ ] `a AND b`

Fonte: `6 - Reti Combinatorie (2).pdf`

---

### Domanda
Per eseguire una sottrazione nella ALU bisogna tipicamente:

- [x] invertire `b` e porre `CarryIn = 1`
- [ ] invertire `a` e porre `CarryIn = 0`
- [ ] usare solo AND
- [ ] azzerare il CarryOut

Fonte: `6 - Reti Combinatorie (2).pdf`

---

## Ripple carry

### Domanda
In una ALU a 32 bit ripple carry:

- [x] il CarryOut di un bit diventa il CarryIn del bit successivo
- [ ] tutti i carry sono ignorati
- [ ] ogni bit usa una memoria separata
- [ ] il carry viene generato solo dal bit 31

Fonte: `6 - Reti Combinatorie (2).pdf`

---

## NOR

### Domanda
Per De Morgan, `NOT(a OR b)` e' equivalente a:

- [x] `NOT a AND NOT b`
- [ ] `NOT a OR NOT b`
- [ ] `a AND b`
- [ ] `a XOR b`

Fonte: `6 - Reti Combinatorie (2).pdf`

---

## SLT

### Domanda
L'istruzione `slt rd, rs, rt` pone `rd = 1` se:

- [x] `rs < rt`
- [ ] `rs = rt`
- [ ] `rs > rt`
- [ ] `rs OR rt = 1`

Fonte: `6 - Reti Combinatorie (2).pdf`

---

### Domanda
Per implementare `slt`, la ALU puo' calcolare:

- [x] `a - b`
- [ ] `a + b`
- [ ] `a AND b`
- [ ] `a XOR b`

Fonte: `6 - Reti Combinatorie (2).pdf`

---

## BEQ

### Domanda
Per implementare `beq`, la ALU controlla se:

- [x] il risultato di una sottrazione e' zero
- [ ] il risultato di una somma e' sempre positivo
- [ ] il CarryOut e' sempre 1
- [ ] il bit 0 e' uguale a 1

Fonte: `6 - Reti Combinatorie (2).pdf`

---

### Domanda
Il segnale `Zero` della ALU vale 1 quando:

- [x] tutti i bit del risultato sono 0
- [ ] almeno un bit del risultato e' 1
- [ ] il risultato e' negativo
- [ ] il CarryIn e' 1

Fonte: `6 - Reti Combinatorie (2).pdf`

