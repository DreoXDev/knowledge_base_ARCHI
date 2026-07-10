# Esercizio - Flusso di gestione interrupt

Fonte: `IOinterruptSel.pdf`.

## Domanda tipo

Descrivi cosa succede quando una periferica genera un interrupt.

## Risposta

1. La periferica attiva la linea di richiesta interrupt.
2. La CPU interrompe il normale flusso di esecuzione.
3. Il controllo passa automaticamente alla routine di gestione interrupt nel kernel.
4. La routine salva lo stato della computazione.
5. Identifica la periferica interrompente.
6. Gestisce la periferica, per esempio trasferendo dati.
7. Ripristina lo stato della computazione.
8. Ritorna dall'interrupt con apposita istruzione, indicata nelle slide come `rfe`.
9. Il programma riprende dall'istruzione successiva all'ultima eseguita prima dell'interrupt.

