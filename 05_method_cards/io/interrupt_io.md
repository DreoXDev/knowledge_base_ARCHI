# Method card - Interrupt I/O

Fonte: `dispensaIO.pdf`.

## Idea

La periferica avvisa la CPU con un interrupt.

## Sequenza

1. Interrupt.
2. Interrupt acknowledge.
3. Salvataggio contesto.
4. Handler.
5. Trasferimento dati.
6. Ritorno al programma.

## Pro

- niente polling continuo;
- CPU libera finche' non arriva interrupt.

## Contro

- overhead;
- latenza maggiore rispetto al polling secondo la dispensa.

## Sequenza ufficiale 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

1. La periferica attiva interrupt request.
2. La CPU se ne accorge, per esempio in fetch.
3. La CPU invia interrupt acknowledge.
4. La CPU salva il contesto.
5. La CPU esegue la procedura di risposta.
6. La CPU riprende il programma interrotto.
