# Domande chiuse - Circuiti combinatori

Fonte: `5 - Reti Combinatorie (1).pdf`. Affidabilita: alta.

## Reti

### Domanda
Una rete combinatoria e' una rete in cui le uscite dipendono:

- [x] solo dagli ingressi attuali
- [ ] dagli ingressi attuali e dallo stato precedente
- [ ] solo dalla memoria
- [ ] dal clock

Fonte: `5 - Reti Combinatorie (1).pdf`

---

### Domanda
Una rete sequenziale dipende anche da:

- [ ] solo ingressi attuali
- [x] valori pregressi memorizzati
- [ ] solo porte AND
- [ ] solo segnali alti

Fonte: `5 - Reti Combinatorie (1).pdf`

---

## Porte

### Domanda
Quali sono le porte fondamentali?

- [x] AND, OR, NOT
- [ ] NAND, NOR, XOR
- [ ] Decoder, mux, PLA
- [ ] ALU, registri, memoria

Fonte: `5 - Reti Combinatorie (1).pdf`

---

### Domanda
La porta XOR produce 1 quando:

- [ ] gli ingressi sono uguali
- [x] gli ingressi sono diversi
- [ ] entrambi sono 0
- [ ] entrambi sono 1

Fonte: `5 - Reti Combinatorie (1).pdf`

---

### Domanda
Le porte universali indicate nella lezione sono:

- [ ] AND e OR
- [x] NAND e NOR
- [ ] XOR e NOT
- [ ] decoder e mux

Fonte: `5 - Reti Combinatorie (1).pdf`

---

## Decoder

### Domanda
Un decoder con `n` ingressi ha:

- [ ] `n` uscite
- [x] `2^n` uscite
- [ ] `log2(n)` uscite
- [ ] 1 uscita

Fonte: `5 - Reti Combinatorie (1).pdf`

---

### Domanda
Un decoder 3-to-8 con input `101` attiva:

- [ ] Out_1
- [ ] Out_3
- [x] Out_5
- [ ] Out_7

Fonte: `5 - Reti Combinatorie (1).pdf`

---

## Multiplexer

### Domanda
Un multiplexer con `2^n` ingressi principali ha:

- [x] `n` selettori
- [ ] `2^n` selettori
- [ ] nessun selettore
- [ ] una uscita per ingresso

Fonte: `5 - Reti Combinatorie (1).pdf`

---

### Domanda
Un multiplexer e' anche detto:

- [ ] decoder
- [x] selettore
- [ ] registro
- [ ] inverter

Fonte: `5 - Reti Combinatorie (1).pdf`

---

### Domanda
In un mux 2-to-1 con `C = A*S' + B*S`, se `S=0` allora:

- [x] C = A
- [ ] C = B
- [ ] C = 0
- [ ] C = 1

Fonte: `5 - Reti Combinatorie (1).pdf`

---

## PLA

### Domanda
Una somma di prodotti e':

- [x] OR di termini AND
- [ ] AND di termini OR
- [ ] XOR di decoder
- [ ] NOT di un mux

Fonte: `5 - Reti Combinatorie (1).pdf`

---

## Esercitazione reti combinatorie

### Domanda
Nella somma di prodotti, quali righe della tabella di verita si considerano?

- [ ] righe con uscita 0
- [x] righe con uscita 1
- [ ] solo la prima riga
- [ ] solo le righe con tutti gli input a 1

Fonte: `Esercitazione5_RetiCombinatorie.pdf`

---

## Register file, clock, FSM

### Domanda
Un register file che legge due valori e ne scrive uno ha quante uscite dati?

- [ ] 1
- [x] 2
- [ ] 3
- [ ] 5

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Nel register file dell'esercitazione, se `Write = 0`:

- [x] non viene scritto alcun registro
- [ ] viene sempre scritto `$0`
- [ ] viene scritto il registro indicato da `Write Register`
- [ ] vengono cancellati i registri letti

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Nel register file, il segnale `Write` serve a:

- [x] abilitare/disabilitare la scrittura
- [ ] scegliere l'ALU operation
- [ ] indicare il registro da leggere 1
- [ ] indicare la frequenza del clock

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Un segnale di clock e':

- [ ] onda sinusoidale con periodo costante
- [ ] onda quadra con periodo non costante
- [ ] onda sinusoidale con periodo non costante
- [x] onda quadra con periodo predeterminato e costante

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Cosa viene misurato in Hertz?

- [ ] periodo del clock
- [ ] tempo tra due picchi
- [ ] valore massimo del segnale
- [x] frequenza del clock

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Un clock con periodo `0,02 microsecondi` ha frequenza:

- [ ] 5 MHz
- [x] 50 MHz
- [ ] 100 MHz
- [ ] 500 MHz

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Un clock con periodo `10 ns` ha frequenza:

- [ ] 10 MHz
- [ ] 50 MHz
- [x] 100 MHz
- [ ] 1000 MHz

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Nel coin locker, se lo stato e' `Locked` e l'input e' `Coin`, lo stato successivo e':

- [ ] Locked
- [x] Unlocked
- [ ] Reset
- [ ] Coin

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Nel coin locker, se lo stato e' `Unlocked` e l'input e' `Push`, lo stato successivo e':

- [x] Locked
- [ ] Unlocked
- [ ] Push
- [ ] Coin

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Nel controllo motore dell'esercizio 14, se `A=1` e `S=1`:

- [ ] prevale A e il motore si accende
- [x] prevale S e il motore si spegne/resta spento
- [ ] lo stato e' indefinito
- [ ] il clock si ferma

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
Nella cassaforte dell'esercizio 15, la combinazione corretta e':

- [ ] `2 -> 5 -> 6`
- [x] `2 -> 6 -> 5`
- [ ] `6 -> 2 -> 5`
- [ ] `5 -> 6 -> 2`

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`

---

### Domanda
In un minterm, se una variabile vale 0 nella tabella, nella funzione si scrive:

- [x] negata
- [ ] diretta
- [ ] sempre esclusa
- [ ] sempre uguale a 1

Fonte: `Esercitazione5_RetiCombinatorie.pdf`

---

### Domanda
La porta NOT puo' essere realizzata con sole NAND come:

- [x] `NAND(x,x)`
- [ ] `NAND(x,0)`
- [ ] `NAND(0,0)`
- [ ] `NAND(x,y)`

Fonte: `Esercitazione5_RetiCombinatorie.pdf`

---

### Domanda
La porta AND puo' essere realizzata con sole NAND come:

- [x] `NAND(NAND(x,y), NAND(x,y))`
- [ ] `NAND(x,x)`
- [ ] `NAND(NAND(x,x), NAND(y,y))`
- [ ] `NAND(x,0)`

Fonte: `Esercitazione5_RetiCombinatorie.pdf`

---

### Domanda
La porta OR puo' essere realizzata con sole NAND come:

- [x] `NAND(NAND(x,x), NAND(y,y))`
- [ ] `NAND(x,y)`
- [ ] `NAND(NAND(x,y), NAND(x,y))`
- [ ] `NAND(0,0)`

Fonte: `Esercitazione5_RetiCombinatorie.pdf`

---

### Domanda
Nell'esercizio del display a 7 segmenti, se `input = 0` si accendono:

- [x] i segmenti orizzontali
- [ ] i segmenti verticali
- [ ] tutti i segmenti
- [ ] solo il punto `h`

Fonte: `Esercitazione5_RetiCombinatorie.pdf`

---

### Domanda
Nell'esercizio del display a 7 segmenti, il punto `h` e':

- [x] sempre spento
- [ ] sempre acceso
- [ ] uguale a input
- [ ] uguale a not(input)

Fonte: `Esercitazione5_RetiCombinatorie.pdf`

---

### Domanda
La sequenza di uscita dell'esercizio 3 e':

- [ ] `[0,0,0,1]`
- [x] `[0,1,1,1]`
- [ ] `[1,0,0,0]`
- [ ] `[1,1,1,0]`

Fonte: `Esercitazione5_RetiCombinatorie.pdf`

---

### Domanda
La sequenza di uscita dell'esercizio 4 e':

- [x] `[0,0,0,1,0,1,1,1]`
- [ ] `[0,1,1,1,0,0,0,1]`
- [ ] `[1,0,0,0,1,0,0,0]`
- [ ] `[0,0,1,0,1,0,1,0]`

Fonte: `Esercitazione5_RetiCombinatorie.pdf`
