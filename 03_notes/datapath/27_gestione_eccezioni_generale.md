# Gestione generale degli eventi inattesi

Fonte: `Lezione6-Eccezioni-2025.pdf`.

Quando avviene una eccezione o una interruzione, il processore deve trasferire il controllo al sistema operativo.

## Sequenza concettuale

1. Interrompere il programma corrente.
2. Salvare almeno una parte dello stato corrente.
3. Salvare l'indirizzo utile per poter riprendere o diagnosticare il problema.
4. Saltare a una routine del sistema operativo.
5. Eseguire la routine handler.
6. Se possibile, ripristinare lo stato e continuare.

## Stato minimo

Il caso minimo discusso nella lezione salva il `PC`, o un indirizzo derivato dal `PC`, per sapere dove si trovava il programma quando l'evento e' avvenuto.

Altri registri non sono sempre salvati automaticamente dal processore. In MIPS, se l'handler ha bisogno di usare altri registri, e' l'handler stesso a salvarli.

## Handler

L'handler e' codice del sistema operativo.

Serve a:

- capire la causa dell'evento;
- gestire il caso specifico;
- decidere se il programma puo' continuare;
- eventualmente terminare il programma.

