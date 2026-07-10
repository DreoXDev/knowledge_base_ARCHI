# Interrupt Driven I/O

Fonte: `dispensaIO.pdf`.

## Definizione

Nell'I/O ad interrupt, la periferica segnala alla CPU quando vuole comunicare.

La CPU non deve restare in polling continuo.

## Interrupt

Un interrupt e' un evento asincrono che interrompe il normale flusso di esecuzione della CPU.

## Sequenza

1. La periferica deve comunicare.
2. Invia un interrupt alla CPU.
3. La CPU rileva l'interrupt, nella dispensa in fase di fetch.
4. La CPU invia un segnale di interrupt acknowledge.
5. Il sistema salva il contesto del programma corrente.
6. Parte il gestore dell'interrupt/eccezione.
7. Il gestore trasferisce i dati.
8. La CPU riprende il programma interrotto.

## Vantaggio

La CPU non resta in busy waiting.

La periferica avvisa la CPU quando deve comunicare.

## Svantaggio

La risposta a interrupt e' piu' complessa rispetto al polling.

Introduce overhead:

- rilevazione interrupt;
- acknowledge;
- salvataggio contesto;
- handler;
- ripristino del programma.

Per questo, secondo la dispensa, la latenza puo' essere maggiore rispetto al Programmed I/O.

## Perche' servono gli interrupt

Fonte aggiuntiva: `IOinterruptSel.pdf`.

Gli interrupt servono a liberare la CPU dal busy wait.

Invece di far controllare continuamente alla CPU se una periferica e' pronta, si aggiunge un meccanismo di sincronizzazione tra mondo esterno e CPU che non richiede intervento attivo continuo della CPU.

La CPU puo' quindi fare altro, per esempio altri calcoli, finche' la periferica non segnala la necessita di attenzione.

## Linea di richiesta interrupt

Sul fronte del bus e delle periferiche bisogna aggiungere una linea di controllo per trasmettere alla CPU l'informazione di pronto/richiesta della periferica.

Questa linea e' chiamata:

```text
linea di richiesta dell'interruzione
```

oppure:

```text
interrupt request line
```

## Complicazione hardware

Il meccanismo di interrupt richiede una leggera complicazione dell'hardware:

- lato CPU;
- lato bus;
- lato periferiche.

## Sequenza ufficiale 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

1. La periferica segnala alla CPU di aver bisogno di attenzione tramite un segnale sul bus di controllo.
2. La periferica attiva un segnale di interrupt request.
3. Quando il processore se ne accorge, per esempio in una fase di fetch, informa la periferica con un segnale di interrupt acknowledge.
4. La CPU interrompe l'esecuzione del programma corrente.
5. La CPU salva il contesto dell'esecuzione del programma per poter riprendere successivamente.
6. La CPU esegue la procedura di risposta all'interrupt.
7. Terminata la procedura di interrupt, la CPU riprende l'esecuzione del programma interrotto.
8. Il programma utente continua la sua esecuzione.

## Confronto ufficiale con Programmed I/O

Vantaggio:

- la CPU non fa piu' busy waiting.

Svantaggio:

- la CPU deve comunque gestire le operazioni di trasferimento.

Per evitare l'intervento della CPU nella fase di trasferimento dati e' stato introdotto il DMA.
