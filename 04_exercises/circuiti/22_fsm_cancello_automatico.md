# Esercizio FSM - Cancello automatico

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`, esercizio 13.

## Traccia

Disegnare la FSM per un cancello automatico scorrevole.

## Stati

La soluzione ufficiale indica 4 stati:

```text
Chiuso
Apertura
Aperto
Chiusura
```

## Input principali

```text
pulsante
FCA = finecorsa apertura
FCC = finecorsa chiusura
timer_scaduto
fotocellula
```

## Output

| Stato | Output |
|---|---|
| Chiusura | Motore_indietro + segnalatore_luminoso |
| Chiuso | nessuno |
| Apertura | Motore_avanti + segnalatore_luminoso |
| Aperto | Avvio_timer |

## Transizioni ufficiali

| Stato corrente | Input | Stato successivo |
|---|---|---|
| Chiuso | pulsante | Apertura |
| Apertura | FCA | Aperto |
| Aperto | timer_scaduto | Chiusura |
| Chiusura | fotocellula | Apertura |
| Chiusura | FCC | Chiuso |

## Nota

Il segnalatore luminoso e' acceso durante il movimento, quindi negli stati `Apertura` e `Chiusura`.
