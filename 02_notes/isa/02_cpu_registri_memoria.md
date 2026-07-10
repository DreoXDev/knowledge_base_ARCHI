# CPU, registri, memoria

Fonte: `Lezione1-ISA1-2025.pdf`, slide 7-9. Affidabilita: alta.

La CPU, Central Processing Unit, esegue istruzioni codificate come bit. La control unit decodifica l'istruzione corrente e genera segnali di controllo; l'ALU elabora i dati; i registri contengono operandi e risultati vicini al processore.

## Componenti

| Componente | Dove si trova | Dimensione | Velocita | Note |
|---|---|---:|---:|---|
| Registri CPU | Dentro processore | pochi, es. 32 | molto veloci | coincidono con clock |
| Memoria | Esterna alla CPU | grande, es. GB | piu lenta | celle/locazioni |
| Storage | Periferica | molto grande | molto lento | persistente |

## Macchina di Von Neumann

A livello ISA si vedono principalmente registri e memoria. La memoria contiene bit che possono essere interpretati come dati o come istruzioni: questo e' un aspetto fondamentale della macchina di Von Neumann e del programma memorizzato.

Collegamenti:

- fetch/decode/execute;
- programma memorizzato;
- distinzione dati/istruzioni.

## Ordini di grandezza

Le istruzioni sono eseguite da circuiti pilotati dal clock. Il tempo di esecuzione di una istruzione richiede almeno un ciclo di clock; le slide citano l'ordine di grandezza di circa 1 GHz.

