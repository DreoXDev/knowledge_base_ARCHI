# Datapath multi-ciclo con eccezioni

Fonti: `Cap5_Datapath.pdf`, `Lezione6-Eccezioni-2025.pdf`.

Il datapath multi-ciclo deve essere esteso per gestire eventi che interrompono il normale flusso di istruzione.

## Casi trattati nella lezione

La lezione considera due eccezioni:

- istruzione non valida;
- overflow aritmetico.

L'istruzione non valida viene riconosciuta dalla control unit in base all'`opcode`.

L'overflow viene segnalato dalla ALU durante l'esecuzione di una operazione aritmetica.

## Nuovi registri

| Registro | Scopo |
|---|---|
| `EPC` | salva l'indirizzo dell'istruzione che ha causato l'eccezione |
| `Cause` | salva il motivo dell'eccezione |

Nel modello della lezione:

```text
EPC <- PC - 4
```

`PC - 4` recupera l'indirizzo dell'istruzione corrente perche' il fetch ha gia' portato il `PC` alla prossima istruzione.

## Nuovi segnali di controllo

| Segnale | Funzione |
|---|---|
| `EPCWrite` | abilita la scrittura di `EPC` |
| `CauseWrite` | abilita la scrittura di `Cause` |
| `IntCause` | seleziona il codice causa nel modello semplificato |
| `PCSource=11` | seleziona l'indirizzo fisso dell'handler |

L'indirizzo dell'handler nel modello MIPS e':

```text
PC = 0x80000180
```

## Nuovo percorso per il PC

Prima delle eccezioni, `PCSource` selezionava:

- `00`: output ALU;
- `01`: `ALUOut`, cioe' branch target;
- `10`: jump target.

Con le eccezioni si aggiunge:

- `11`: indirizzo fisso `0x80000180`.

## Stati della FSM

La FSM di controllo viene estesa con stati specifici:

- stato per istruzione non valida;
- stato per overflow.

Entrambi gli stati devono:

1. scrivere `EPC`;
2. scrivere `Cause`;
3. scrivere il `PC` con l'indirizzo dell'handler.

Forma sintetica:

```text
EPC <- PC - 4
Cause <- codice causa
PC <- 0x80000180
```

## Lettura da esame

Se una domanda chiede "cosa serve per gestire eccezioni nel datapath", la risposta minima e':

- registro `EPC`;
- registro `Cause`;
- segnali `EPCWrite`, `CauseWrite`, `IntCause`;
- nuova scelta del mux del PC con `PCSource=11`;
- stati aggiuntivi nella FSM di controllo.

