# Indirizzo fisso e interruzioni vettorizzate

Fonte: `Lezione6-Eccezioni-2025.pdf`.

Quando avviene un evento inatteso, il processore deve sapere dove saltare e come comunicare la causa.

## Soluzione 1: indirizzo fisso e registro Cause

Il processore salta sempre allo stesso indirizzo di handler.

La causa viene scritta in un registro dedicato, per esempio `Cause`.

L'handler:

1. legge `Cause`;
2. capisce quale evento e' avvenuto;
3. esegue il ramo di gestione corretto.

MIPS usa questa soluzione nella forma presentata dalla lezione.

## Soluzione 2: interruzioni vettorizzate

Il processore usa handler diversi per cause diverse.

Una tabella, detta vettore, associa ogni causa a un indirizzo di handler.

In questo caso la causa e' implicita nell'indirizzo a cui si salta.

## Confronto

| Soluzione | Dove si trova la causa | Dove si salta |
|---|---|---|
| Indirizzo fisso | Registro `Cause` | Sempre allo stesso handler |
| Vettorizzata | Posizione nel vettore | Handler diverso per causa |

