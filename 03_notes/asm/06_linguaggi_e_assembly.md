# Linguaggio macchina, Assembly e linguaggi ad alto livello

Fonte: `Lezione4-ASM-2025.pdf`, slide 2-3. Affidabilita: alta.

## Linguaggio macchina

Il linguaggio macchina e' il linguaggio direttamente comprensibile dal calcolatore.

Caratteristiche:

- e' in binario;
- e' direttamente eseguibile dal processore;
- e' lungo da scrivere;
- e' facile commettere errori;
- e' poco leggibile per un programmatore.

## Linguaggio Assembly

Il linguaggio Assembly e' una rappresentazione simbolica del linguaggio macchina.

Caratteristiche:

- usa simboli e mnemonici invece di sequenze di bit;
- e' piu' comprensibile del linguaggio macchina;
- viene tradotto dall'assemblatore in linguaggio macchina;
- dipende dall'architettura.

## Linguaggi ad alto livello

I linguaggi ad alto livello sono piu' vicini al linguaggio umano e alla notazione matematica.

Vantaggi:

- maggiore espressivita';
- maggiore leggibilita';
- maggiore produttivita';
- portabilita';
- riuso tramite librerie;
- indipendenza dai dettagli architetturali.

## Rapporto tra i livelli

Schema generale:

```text
linguaggio alto livello
        -> compilatore
linguaggio assembly
        -> assemblatore
linguaggio macchina
        -> esecuzione
processore
```

