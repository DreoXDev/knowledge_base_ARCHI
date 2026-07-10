# Domande aperte - Reti sequenziali

Fonte: `8 - Reti Sequenziali (all).pdf`. Affidabilita: alta.

## Spiega la differenza tra circuiti combinatori e sequenziali

Punti:

- combinatori: dipendono solo dagli input;
- sequenziali: dipendono anche dallo stato;
- lo stato e' informazione memorizzata;
- circuiti sequenziali = elementi di memoria + rete combinatoria;
- esempi: latch, flip-flop, register file.

---

## Spiega cos'e' il clock

Punti:

- segnale periodico a onda quadra;
- periodo `T`;
- frequenza `F = 1/T`;
- rising edge e falling edge;
- sincronizza scrittura e aggiornamento dello stato;
- il periodo deve permettere stabilita' degli output.

---

## Spiega l'SR latch

Punti:

- circuito asincrono;
- composto da due NOR concatenate;
- memorizza un bit;
- `S = Set`, `R = Reset`;
- `S=R=0` mantiene;
- `S=1,R=0` set;
- `S=0,R=1` reset;
- `S=R=1` configurazione proibita/instabile.

---

## Spiega perche serve il clock nei circuiti sequenziali

Punti:

- gli ingressi del latch possono provenire da circuiti combinatori;
- gli output combinatori si stabilizzano dopo un certo ritardo;
- bisogna evitare di memorizzare valori intermedi;
- il clock abilita la scrittura solo in momenti controllati;
- il circuito diventa sincrono.

---

## Spiega D latch e D flip-flop

Punti:

- D latch elimina la combinazione proibita dell'SR latch;
- quando clock deasserted mantiene;
- quando clock asserted memorizza/segue D;
- D flip-flop = due D latch in serie, master e slave;
- flip-flop edge-triggered;
- nel PDF: falling triggered.

---

## Spiega setup time e hold time

Punti:

- setup time: dato stabile prima del fronte attivo;
- hold time: dato stabile dopo il fronte attivo;
- il periodo di clock deve essere sufficiente;
- se non rispettati, possibile memorizzazione errata/instabile.

---

## Spiega cos'e' un register file

Punti:

- memoria veloce dentro la CPU;
- contiene registri temporanei;
- ogni bit e' memorizzato in un D flip-flop;
- mux per leggere;
- decoder per scrivere;
- segnali di controllo e clock per gestire scrittura;
- collegamento con datapath e ALU.

---

## Spiega il funzionamento dell'S-R latch con NOR

Punti:

- e' composto da due porte NOR concatenate;
- ha input `S` e `R`;
- ha uscite `Q` e `Q'`;
- `S=0,R=0` mantiene il valore precedente;
- `S=0,R=1` resetta, quindi `Q=0`;
- `S=1,R=0` setta, quindi `Q=1`;
- `S=1,R=1` e' proibito perche' produce `Q=0,Q'=0`.

---

## Perche `S=1,R=1` e' proibito?

Punti:

- in un latch NOR entrambe le NOR ricevono almeno un ingresso a 1;
- quindi entrambe producono 0;
- si ottiene `Q=0` e `Q'=0`;
- questo viola la condizione `Q'=NOT(Q)`;
- percio' e' una configurazione non valida.

---

## Cosa significa che un S-R latch e' stabile?

Punti:

- il circuito ha retroazione;
- le uscite vengono reinserite come ingressi;
- uno stato e' stabile se, reinserendo le uscite, si ottengono gli stessi valori;
- esempi validi stabili: reset `Q=0,Q'=1`, set `Q=1,Q'=0`, hold;
- `S=1,R=1` puo' produrre un valore stabile ma non valido perche' non complementare.
