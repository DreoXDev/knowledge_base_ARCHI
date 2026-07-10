# Setup time e hold time

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 21-22. Affidabilita: alta.

## Periodo del ciclo di clock

Il periodo `T` del clock deve essere scelto abbastanza lungo affinche' l'output del circuito combinatorio si stabilizzi.

## Setup time

Il setup time e' l'intervallo di tempo prima del momento di memorizzazione durante il quale l'ingresso deve essere gia' stabile.

```text
D stabile prima del fronte di clock
```

## Hold time

Il hold time e' l'intervallo di tempo dopo il momento di memorizzazione durante il quale l'ingresso deve rimanere stabile.

```text
D stabile dopo il fronte di clock
```

## Regola da esame

Per memorizzare correttamente:

- il dato deve essere stabile un po' prima del fronte attivo;
- deve rimanere stabile un po' dopo il fronte attivo.

## Collegamento con periodo del clock

Il clock non puo' essere arbitrariamente veloce: il periodo deve tenere conto dei ritardi dei circuiti combinatori e dei vincoli di setup/hold.

