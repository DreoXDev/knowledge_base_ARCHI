# Ingestion report - Cap5 Datapath and Control

## Fonte

- File: `Cap5_Datapath.pdf`
- Copia KB: `01_sources/official_lectures/Cap5_Datapath.pdf`
- Tipo fonte: capitolo libro / materiale ufficiale di supporto
- Affidabilita: alta; figure complesse trasformate in note testuali
- Argomenti principali: MIPS datapath, control unit, single-cycle, multicycle, eccezioni

## Sezioni rilevanti

- 5.1 Introduction: subset MIPS e overview.
- 5.2 Logic Design Conventions: combinational logic, state elements, clocking.
- 5.3 Building a Datapath: fetch, R-type, load/store, branch, jump.
- 5.4 A Simple Implementation Scheme: control signals, ALU control, single-cycle.
- 5.5 Multicycle Implementation: registri intermedi, FSM di controllo.
- 5.6 Exceptions: EPC, Cause, overflow e undefined instruction.

## Figure fondamentali

Da verificare visivamente in caso di dubbi:

- Figure 5.1 / 5.2: overview datapath e control lines.
- Figure 5.6: instruction fetch e PC+4.
- Figure 5.7 / 5.8 / 5.9: register file, data memory, branch.
- Figure 5.17 / 5.22: single-cycle completo e tabella control signals.
- Figure 5.28 / 5.38: multicycle datapath e FSM.
- Figure 5.39 / 5.40: eccezioni.

## Datapath elements estratti

- PC;
- instruction memory;
- register file;
- ALU;
- data memory;
- sign extend;
- shift left 2;
- adders;
- mux;
- control unit.

## Segnali di controllo estratti

- `RegDst`;
- `ALUSrc`;
- `MemtoReg`;
- `RegWrite`;
- `MemRead`;
- `MemWrite`;
- `Branch`;
- `PCSrc`;
- `ALUOp`;
- `PCWrite`;
- `PCWriteCond`;
- `IorD`;
- `IRWrite`;
- `ALUSrcA`;
- `ALUSrcB`;
- `PCSource`.

## Pattern di istruzione

- R-type: register file -> ALU -> register file.
- `lw`: base + offset -> data memory read -> register file.
- `sw`: base + offset -> data memory write.
- `beq`: register subtract -> Zero -> `Branch AND Zero`.
- `j`: `{PC+4[31:28], instruction[25:0], 00}`.

## Single-cycle implementation

Ogni istruzione completa in un ciclo. Il ciclo deve essere lungo abbastanza per l'istruzione piu' lenta. Servono instruction memory e data memory separate per evitare due accessi a una sola memoria single-ported nello stesso ciclo.

## Multicycle implementation

L'istruzione viene divisa in passi. Sono stati salvati registri intermedi `IR`, `MDR`, `A`, `B`, `ALUOut` e segnali di controllo specifici del multicycle.

## Eccezioni / microprogramming

Creata nota leggera sulle eccezioni con `EPC`, `Cause`, `EPCWrite`, `CauseWrite`, `IntCause` e handler `0x80000180`. Microprogramming non approfondito in questa ingestion.

## Domande derivate

Create domande chiuse e aperte su:

- PC e PC+4;
- register file e 5 bit registro;
- single-cycle vs multicycle;
- control signals;
- branch target;
- ALU Zero;
- registri intermedi multicycle.

## Note da verificare manualmente

Il PDF e' lungo e molte figure sono essenziali. Questa ingestion salva il contenuto operativo in forma testuale; in caso di domanda su una connessione grafica specifica, verificare la figura originale indicata nel report.
