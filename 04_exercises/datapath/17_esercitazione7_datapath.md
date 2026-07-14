# Esercitazione 7 - Datapath multiciclo

Fonte: `Esercitazione7-Datapath.pdf`. Affidabilita: alta.

## Checklist esame

- Spiegare il ruolo di ogni unita' funzionale del datapath multiciclo.
- Spiegare il ruolo dei registri temporanei: `IR`, `MDR`, `A`, `B`, `ALUOut`.
- Associare ogni mux alla scelta che controlla.
- Ricostruire fetch e decode con i segnali corretti.
- Descrivere come la FSM sceglie gli stati successivi in base a opcode e stato corrente.
- Motivare quali segnali cambiano per R-type, `lw`, `sw`, branch e jump.

## Unita' funzionali

- Memoria: legge istruzioni o dati dall'indirizzo selezionato; per `sw` scrive `WriteData`.
- Register file: legge due registri e scrive il dato prodotto da memoria o ALU.
- ALU: calcola `PC + 4`, target di branch, indirizzi per `lw/sw`, risultato R-type e confronto branch.
- Sign extend: estende l'immediato da 16 a 32 bit.
- Shift left 2: trasforma offset e target in indirizzi allineati a word.

## Registri

- `PC`: indirizzo dell'istruzione corrente.
- `IR`: istruzione prelevata da memoria.
- `MDR`: dato letto dalla memoria prima della scrittura nel register file.
- `A`, `B`: valori letti dai due registri sorgente.
- `ALUOut`: risultato temporaneo dell'ALU.

## Stati comuni

### Fetch

Segnali essenziali:

- `MemRead = 1`
- `IorD = 0`
- `IRWrite = 1`
- `ALUSrcA = 0`
- `ALUSrcB = 01`
- `ALUOp = 00`
- `PCWrite = 1`
- `PCSource = 00`

Effetto: legge l'istruzione all'indirizzo `PC`, la salva in `IR` e aggiorna `PC <- PC + 4`.

### Decode

Segnali essenziali:

- `ALUSrcA = 0`
- `ALUSrcB = 11`
- `ALUOp = 00`

Effetto: legge i registri sorgente in `A` e `B` e pre-calcola il target di branch.

## Collegamenti

- [[03_notes/datapath/15_multicycle_datapath]]
- [[03_notes/datapath/16_multicycle_control_fsm]]
- [[03_notes/datapath/20_multicycle_passi_istruzioni]]
- [[05_method_cards/datapath/multicycle_overview]]
- [[05_method_cards/datapath/multicycle_steps]]
- [[05_method_cards/datapath/multicycle_control_signals]]
