# Domande aperte - Reti combinatorie

Fonte: `5 - Reti Combinatorie (1).pdf`. Affidabilita: alta.

## Spiega la differenza tra rete combinatoria e sequenziale

Punti:

- combinatoria: output dipende solo dagli input correnti;
- non ha memoria;
- esempi: porte, decoder, mux;
- sequenziale: dipende anche da stato/valori precedenti;
- ha memoria.

---

## Spiega le porte logiche fondamentali e derivate

Punti:

- AND prodotto logico;
- OR somma logica;
- NOT negazione;
- NAND = NOT(AND);
- NOR = NOT(OR);
- XOR = disgiunzione esclusiva.

---

## Perche NAND e NOR sono universali?

Punti:

- qualunque funzione puo' essere costruita con AND/OR/NOT;
- NAND e NOR permettono di ottenere NOT e le altre operazioni;
- esempio `A NAND 1 = NOT(A)`.

---

## Spiega il decoder

Punti:

- n ingressi;
- `2^n` uscite;
- input unsigned;
- una sola uscita attiva;
- uscita attiva corrisponde al valore decimale dell'input.

---

## Spiega il multiplexer

Punti:

- detto selettore;
- `2^n` ingressi;
- `n` selettori;
- 1 uscita;
- formula 2-to-1;
- struttura con decoder, AND, OR.

---

## Spiega somma di prodotti e PLA

Punti:

- selezionare righe con uscita 1;
- costruire minterm;
- OR dei minterm;
- PLA implementa funzioni come somma di prodotti.

---

## Spiega bus e array di elementi logici

Punti:

- bus = insieme di linee trattate come segnale unico;
- operazioni a 32 bit richiedono array;
- mux 32 bit = 32 mux a 1 bit.

---

## Come si ricava una funzione logica da un circuito?

Punti:

- partire dagli ingressi;
- calcolare output intermedi;
- associare ogni porta alla relativa operazione;
- comporre la formula finale;
- semplificare solo se richiesto.

---

## Come si calcola la sequenza di output di un circuito?

Punti:

- usare l'ordine delle righe della tabella di input;
- per ogni riga calcolare le porte intermedie;
- valutare la porta finale;
- scrivere la sequenza nello stesso ordine.

---

## Come si ricava una somma di prodotti da una tabella?

Punti:

- prendere righe con uscita 1;
- per ogni riga costruire un prodotto;
- variabile negata se input 0;
- variabile diretta se input 1;
- fare OR di tutti i prodotti;
- esempio esercizio 5 o 6.

---

## Spiega l'universalita della porta NAND

Punti:

- `NAND(x,y)=NOT(x AND y)`;
- `NOT(x)=NAND(x,x)`;
- `AND(x,y)=NAND(NAND(x,y),NAND(x,y))`;
- `OR(x,y)=NAND(NAND(x,x),NAND(y,y))`;
- quindi NAND permette di costruire NOT, AND e OR.

---

## Spiega l'esercizio del display a 7 segmenti

Punti:

- costruire tabella di verita;
- input 0 accende orizzontali `a,d,g`;
- input 1 accende verticali `b,c,e,f`;
- punto `h` sempre spento;
- `a=d=g=not(input)`;
- `b=c=e=f=input`;
- `h=0`.

---

## Spiega il register file MIPS32

Punti:

- legge due registri e puo' scriverne uno;
- ingressi: due registri da leggere, registro da scrivere, dato da scrivere, segnale Write;
- uscite: Read Data 1, Read Data 2;
- se Write=0 non scrive;
- se Write=1 scrive al fronte attivo del clock;
- leggere `$8` e `$9` restituisce i valori contenuti in quei registri.

---

## Spiega cos'e' il clock e come si calcola la frequenza

Punti:

- onda quadra periodica;
- periodo predeterminato e costante;
- frequenza misurata in Hertz;
- `f=1/T`;
- esempi: `0,02 us -> 50 MHz`, `10 ns -> 100 MHz`.

---

## Spiega come costruire una FSM da una descrizione

Punti:

- identificare stati;
- identificare input;
- identificare output;
- disegnare transizioni;
- costruire tabella stato/input/next;
- ricavare next-state function;
- per FSM Moore, output dipende dallo stato.

---

## Spiega la FSM del coin locker

Punti:

- stati: Locked, Unlocked;
- input: Coin, Push;
- da Locked con Coin passa a Unlocked;
- da Locked con Push resta Locked;
- da Unlocked con Coin resta Unlocked;
- da Unlocked con Push passa a Locked.

---

## Spiega la FSM dell'ascensore a 2 piani

Punti:

- stati: piano 0, piano 1;
- input: chiamata piano 0, chiamata piano 1;
- se chiamato all'altro piano, si sposta;
- se chiamato a entrambi i piani, prevale la chiamata al piano dove non si trova;
- funzione semplificata: `Next_state(p,ch0,ch1)=p*not(ch0)+not(p)*ch1`.

---

## Spiega la FSM del motore con A/S

Punti:

- stati: spento/acceso;
- input A=accendi, S=spegni;
- S prevale su A;
- se spento si accende solo con A=1 e S=0;
- se acceso si spegne con S=1;
- funzione semplificata `next = not(S)*(A+state)`.

---

## Spiega la FSM della cassaforte

Punti:

- sequenza corretta `2 -> 6 -> 5`;
- stati: q0, q1, q2, q3;
- q0 iniziale;
- q1 dopo 2;
- q2 dopo `2 -> 6`;
- q3 dopo `2 -> 6 -> 5`;
- input sbagliato riporta a q0.

---

## Spiega la FSM delle lampadine

Punti:

- output SCD;
- input I;
- se I=0 sequenza `100 -> 010 -> 001 -> 100`;
- se I=1 sequenza `110 -> 011 -> 101 -> 110`;
- 6 stati ammissibili;
- output dello stato coincide con configurazione lampadine.
