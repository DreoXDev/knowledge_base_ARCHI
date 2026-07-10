# Esercizi - Register file

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 29-35.

## Traccia tipo

Spiegare come e' costruito un register file.

## Risposta

Un register file e' composto da:

- registri realizzati con D flip-flop;
- mux per selezionare il registro da leggere;
- decoder per selezionare il registro da scrivere;
- segnali di controllo per abilitare la scrittura;
- clock per sincronizzare gli aggiornamenti.

## Write

Il segnale `Write` decide se il valore in ingresso viene memorizzato al fronte attivo del clock.

```text
Write = 1 -> scrivi
Write = 0 -> mantieni
```

