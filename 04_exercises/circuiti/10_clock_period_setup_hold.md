# Esercizi - Clock, setup time e hold time

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 16-22.

## Traccia tipo

Spiegare perche' il periodo di clock non puo' essere scelto arbitrariamente piccolo.

## Risposta

Il periodo di clock deve permettere al circuito combinatorio di stabilizzare i suoi output prima che vengano memorizzati.

Il dato deve rispettare:

- setup time: stabile prima del fronte attivo;
- hold time: stabile dopo il fronte attivo.

Se questi vincoli non sono rispettati, puo' essere memorizzato un valore errato o instabile.

