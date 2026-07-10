# Control unit multicycle come FSM

Fonte: `Cap5_Datapath.pdf`, sezione 5.5.

## Idea

Nel multicycle, la control unit e' una macchina a stati finiti.

Ogni stato corrisponde a un passo dell'esecuzione.

## Stati tipici

### Instruction fetch

- legge istruzione;
- aggiorna PC a `PC + 4`.

### Instruction decode / register fetch

- decodifica istruzione;
- legge registri;
- puo' calcolare in anticipo branch target.

### Execution

Dipende dall'istruzione:

- R-type: ALU operation;
- `lw`/`sw`: calcolo indirizzo;
- `beq`: confronto;
- `j`: aggiornamento PC.

### Memory access

- `lw`: legge data memory;
- `sw`: scrive data memory.

### Write-back

- R-type: scrive ALU result;
- `lw`: scrive dato letto da memoria.

## Segnali multicycle principali

| Segnale | Funzione |
|---|---|
| `IorD` | sceglie se la memoria riceve PC o ALUOut come indirizzo |
| `IRWrite` | abilita scrittura dell'Instruction Register |
| `ALUSrcA` | sceglie primo input ALU |
| `ALUSrcB` | sceglie secondo input ALU |
| `PCSource` | sceglie nuovo valore del PC |
| `PCWrite` | scrittura PC incondizionata |
| `PCWriteCond` | scrittura PC condizionata dal segnale `Zero` |

## Moore FSM

La FSM del capitolo e' presentata come Moore machine: gli output di controllo dipendono dallo stato corrente.

## FSM di controllo del datapath multi-ciclo

Fonte aggiuntiva: `Lezione5-Datapath-2025.pdf`, slide 22-23.

Nel datapath multi-ciclo la control unit e' una FSM.

Ogni stato rappresenta uno step dell'esecuzione dell'istruzione.

## Stati principali della FSM

| Stato | Nome | Azione |
|---:|---|---|
| 0 | Instruction fetch | legge istruzione e incrementa PC |
| 1 | Instruction decode / register fetch | legge registri e calcola branch target |
| 2 | Memory address computation | calcola indirizzo per `lw`/`sw` |
| 3 | Memory access for load | legge memoria per `lw` |
| 4 | Memory read completion | scrive nel register file per `lw` |
| 5 | Memory access for store | scrive memoria per `sw` |
| 6 | Execution | esegue operazione R-Type |
| 7 | R-Type completion | scrive risultato R-Type |
| 8 | Branch completion | completa `beq` |
| 9 | Jump completion | completa `j` |

## Transizioni

Dopo lo stato 0 si passa sempre allo stato 1.

Dallo stato 1 si sceglie in base all'opcode:

- `lw` o `sw` -> stato 2;
- R-Type -> stato 6;
- `beq` -> stato 8;
- `j` -> stato 9.

Dopo il completamento di una istruzione si torna allo stato 0 per fare fetch della prossima istruzione.

## Controllo a due livelli

Il controllo e' a due livelli:

1. si usa l'opcode per determinare il tipo dell'istruzione;
2. per R-Type si usa anche il funct code.

## Circuito sequenziale per il controllo

La control unit contiene:

- state register, che memorizza lo stato corrente;
- blocco combinatorio / PLA, che calcola:
  - next-state;
  - output di controllo;
- opcode come input;
- eventualmente funct code per ALU control.

## Nota su ROM

La slide dice che next-state e output possono essere memorizzate in ROM.
Nella KB questo e' descritto come possibile implementazione del controllo.
