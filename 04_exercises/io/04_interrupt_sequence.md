# Esercizio - Sequenza Interrupt Driven I/O

Fonte: `dispensaIO.pdf`.

## Sequenza

1. La periferica deve comunicare.
2. Invia interrupt alla CPU.
3. La CPU rileva l'interrupt.
4. La CPU invia interrupt acknowledge.
5. Il sistema salva il contesto del programma corrente.
6. Viene eseguito il gestore dell'interrupt/eccezione.
7. Il gestore trasferisce i dati.
8. La CPU riprende il programma interrotto.

## Perche' serve il salvataggio del contesto

L'interrupt interrompe il normale flusso del programma.

Per poter riprendere correttamente l'esecuzione, bisogna salvare lo stato necessario prima di eseguire l'handler.

