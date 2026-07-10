# Assembly vs linguaggio macchina

Fonte: `Lezione1-ISA1-2025.pdf`, slide 13. Affidabilita: alta.

Il linguaggio macchina e' la sequenza di bit caricata in memoria ed eseguita dal processore. L'assembly e' un formato simbolico piu comodo per chi programma.

## Assembly

- Programma come testo sorgente.
- Codici operativi simbolici, per esempio `add`.
- Nomi simbolici di registri, per esempio `$10` o `$t2`.
- Nomi simbolici di variabili, che diventeranno indirizzi.

## Codice macchina

- Sequenza di bit effettivamente caricata in memoria.
- Eseguita dalla CPU.
- Interpretata dall'unita di controllo secondo il formato dell'istruzione.

## Assemblatore

Un programma assemblatore traduce il sorgente assembly in codice macchina eseguibile. Il simulatore puo gestire questi passaggi, ma non bisogna confondere linguaggio sorgente e linguaggio macchina.

