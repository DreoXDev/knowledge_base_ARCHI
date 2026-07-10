# Domande chiuse - Datapath e control

Fonte: `Cap5_Datapath.pdf`. Affidabilita: alta.

## Datapath base

### Domanda
Il Program Counter contiene:

- [x] l'indirizzo dell'istruzione corrente
- [ ] il risultato della ALU
- [ ] il dato letto dalla memoria
- [ ] il codice operativo dell'istruzione

Fonte: `Cap5_Datapath.pdf`

---

## Lezione 5 - Datapath multi-ciclo

### Domanda
Nel datapath multi-ciclo, rispetto al single-cycle, il ciclo di clock e':

- [ ] sempre piu' lungo
- [x] piu' corto
- [ ] assente
- [ ] uguale al tempo dell'istruzione piu' lunga

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, istruzioni diverse possono richiedere:

- [ ] sempre 1 ciclo
- [x] numeri diversi di cicli
- [ ] solo 2 cicli
- [ ] nessun ciclo di clock

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel datapath multi-ciclo, i registri aggiuntivi servono a:

- [x] memorizzare risultati intermedi tra cicli
- [ ] sostituire completamente il register file
- [ ] eliminare il PC
- [ ] evitare il clock

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
`IR` significa:

- [x] Instruction Register
- [ ] Immediate Register
- [ ] Internal Result
- [ ] Instruction Reset

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
`MDR` significa:

- [ ] Main Datapath Register
- [x] Memory Data Register
- [ ] MIPS Decode Register
- [ ] Memory Destination Register

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, il registro `ALUOut` contiene:

- [ ] sempre l'istruzione corrente
- [x] l'output della ALU
- [ ] sempre il dato letto dalla memoria
- [ ] solo il valore del funct code

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel passo di fetch multi-ciclo si eseguono:

- [x] `IR <- M[PC]` e `PC <- PC + 4`
- [ ] `Reg[rd] <- ALUOut`
- [ ] `M[ALUOut] <- B`
- [ ] `PC <- IR[15:0]`

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel passo di decode/register fetch si esegue anche:

- [ ] scrittura in memoria
- [x] calcolo anticipato del branch target in `ALUOut`
- [ ] scrittura del risultato R-Type
- [ ] completamento del load

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, una istruzione `lw` richiede:

- [ ] 3 passi
- [ ] 4 passi
- [x] 5 passi
- [ ] 1 passo

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, una istruzione R-Type richiede:

- [ ] 3 passi
- [x] 4 passi
- [ ] 5 passi
- [ ] 1 passo

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, `beq` completa l'esecuzione in:

- [x] 3 passi
- [ ] 4 passi
- [ ] 5 passi
- [ ] 6 passi

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel passo 3 di una R-Type si esegue:

- [x] `ALUOut <- A op B`
- [ ] `MDR <- M[ALUOut]`
- [ ] `PC <- jump target`
- [ ] `IR <- M[PC]`

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel passo 4 di una R-Type si esegue:

- [ ] `IR <- M[PC]`
- [x] `Reg[IR[15:11]] <- ALUOut`
- [ ] `M[ALUOut] <- B`
- [ ] `PC <- ALUOut` sempre

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel passo 5 di `lw` si esegue:

- [ ] `M[ALUOut] <- B`
- [x] `Reg[IR[20:16]] <- MDR`
- [ ] `ALUOut <- A op B`
- [ ] `IR <- M[PC]`

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, `IorD=0` significa:

- [x] la memoria usa il PC come indirizzo
- [ ] la memoria usa ALUOut come indirizzo
- [ ] il PC viene scritto condizionatamente
- [ ] si scrive il register file

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, `IorD=1` significa:

- [ ] la memoria usa il PC come indirizzo
- [x] la memoria usa ALUOut come indirizzo
- [ ] l'ALU usa il registro B
- [ ] il register file scrive in rd

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, `ALUSrcA=0` seleziona come primo operando ALU:

- [x] PC
- [ ] A
- [ ] B
- [ ] MDR

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, `ALUSrcA=1` seleziona come primo operando ALU:

- [ ] PC
- [x] A
- [ ] costante 4
- [ ] ALUOut

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, `ALUSrcB=01` seleziona:

- [ ] B
- [x] costante 4
- [ ] immediato esteso
- [ ] immediato esteso shiftato

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, `PCSource=10` seleziona:

- [ ] ALU output
- [ ] ALUOut branch target
- [x] jump target
- [ ] MDR

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, `PCWriteCond` scrive il PC:

- [ ] sempre
- [x] solo se anche `Zero` e' attivo
- [ ] solo per `lw`
- [ ] solo se `RegWrite=1`

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
La control unit multi-ciclo puo' essere rappresentata come:

- [ ] un circuito puramente combinatorio senza stato
- [x] una FSM
- [ ] una ALU
- [ ] una data memory

Fonte: `Lezione5-Datapath-2025.pdf`

---

### Domanda
Nel circuito sequenziale per il controllo, lo state register memorizza:

- [x] lo stato corrente
- [ ] il dato letto dalla memoria
- [ ] il campo immediate
- [ ] il risultato della ALU

Fonte: `Lezione5-Datapath-2025.pdf`

---

## Lezione 4 - Datapath concetti base

### Domanda
Quale tra queste istruzioni e' aritmetico-logica nel subset considerato?

- [x] `add`
- [ ] `lw`
- [ ] `sw`
- [ ] `beq`

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Quale tra queste istruzioni e' memory-reference?

- [ ] `add`
- [x] `lw`
- [ ] `beq`
- [ ] `j`

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Quale tra queste istruzioni e' control-flow?

- [ ] `sub`
- [ ] `or`
- [ ] `lw`
- [x] `beq`

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Per realizzare un datapath, il primo passo e':

- [x] stabilire il set di istruzioni da implementare
- [ ] scegliere casualmente i mux
- [ ] scrivere direttamente il codice assembly
- [ ] eliminare la control unit

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Durante il fetch, l'indirizzo dell'istruzione da leggere si trova in:

- [x] PC
- [ ] ALUOut
- [ ] MDR
- [ ] RegWrite

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Durante il fetch, dopo la lettura dell'istruzione, il PC viene:

- [ ] decrementato di 4
- [x] incrementato di 4
- [ ] azzerato
- [ ] copiato nel register file

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Nel decode, il processore identifica il tipo di istruzione usando:

- [x] opcode
- [ ] solo il PC
- [ ] solo MemWrite
- [ ] solo il dato letto dalla memoria

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Se necessario, per identificare l'operazione specifica il processore usa anche:

- [ ] `PCSrc`
- [x] funct code
- [ ] `MemtoReg`
- [ ] `Write data`

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Per implementare il fetch servono:

- [x] instruction memory, PC e adder
- [ ] solo data memory
- [ ] solo register file
- [ ] solo multiplexer

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Per `lw` e `sw`, oltre a register file e ALU servono:

- [ ] solo il PC
- [x] data memory e sign-extension unit
- [ ] solo shift left 2
- [ ] solo jump address

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Per `beq`, il datapath usa la ALU per:

- [ ] scrivere sempre in memoria
- [x] valutare la condizione del branch
- [ ] incrementare sempre il registro destinazione
- [ ] scegliere il campo funct

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Nel single-cycle, ogni istruzione viene eseguita:

- [x] in un ciclo di clock
- [ ] in un numero variabile di cicli
- [ ] sempre in due cicli
- [ ] senza clock

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Lo svantaggio principale del single-cycle indicato nella lezione e':

- [ ] impossibilita di eseguire `lw`
- [x] spreco di tempo
- [ ] assenza di ALU
- [ ] impossibilita di usare il PC

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
Nel multi-ciclo, istruzioni di tipo diverso:

- [ ] devono durare sempre un ciclo
- [x] possono essere eseguite in un numero diverso di cicli
- [ ] non usano il clock
- [ ] non usano il datapath

Fonte: `Lezione4-Datapath-2025.pdf`

---

### Domanda
In MIPS, l'indirizzo sequenziale dell'istruzione successiva e':

- [ ] `PC + 1`
- [ ] `PC + 2`
- [x] `PC + 4`
- [ ] `PC << 2`

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Il register file MIPS ha numeri di registro larghi:

- [ ] 4 bit
- [x] 5 bit
- [ ] 16 bit
- [ ] 32 bit

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Perche' i numeri di registro sono larghi 5 bit?

- [ ] perche' le istruzioni sono lunghe 5 byte
- [x] perche' ci sono 32 registri, cioe' `2^5`
- [ ] perche' il PC e' di 5 bit
- [ ] perche' ogni registro contiene 5 parole

Fonte: `Cap5_Datapath.pdf`

---

## Single-cycle

### Domanda
Nel datapath single-cycle, una istruzione viene eseguita:

- [x] in un solo ciclo di clock
- [ ] sempre in cinque cicli
- [ ] solo in mezzo ciclo
- [ ] con una FSM di piu' stati

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Perche' il datapath single-cycle usa instruction memory e data memory separate?

- [ ] perche' istruzioni e dati hanno sempre formato diverso
- [ ] perche' e' sempre meno costoso
- [x] perche' in un ciclo puo' servire accedere sia all'istruzione sia ai dati
- [ ] perche' il register file non puo' essere letto

Fonte: `Cap5_Datapath.pdf`

---

## Control signals

### Domanda
Per una istruzione R-format, `RegDst` vale:

- [ ] 0
- [x] 1
- [ ] X sempre
- [ ] uguale a `Zero`

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Per una `lw`, `MemtoReg` deve selezionare:

- [ ] ALU result
- [x] dato letto da data memory
- [ ] branch target
- [ ] PC+4

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Per una `sw`, `RegWrite` vale:

- [x] 0
- [ ] 1
- [ ] X
- [ ] uguale a `MemRead`

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Per una `beq`, il segnale `Branch` vale:

- [ ] 0
- [x] 1
- [ ] X
- [ ] sempre uguale a `RegWrite`

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Il segnale `PCSrc` per `beq` viene ottenuto da:

- [ ] `RegWrite AND MemRead`
- [x] `Branch AND Zero`
- [ ] `ALUSrc OR MemtoReg`
- [ ] solo dal campo `funct`

Fonte: `Cap5_Datapath.pdf`

---

## Branch

### Domanda
Il branch target address in MIPS si calcola come:

- [ ] `PC + offset`
- [ ] `PC + 4 + offset`
- [x] `PC + 4 + (sign_extend(offset) << 2)`
- [ ] `PC << 2`

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Per confrontare i registri in `beq`, la ALU esegue tipicamente:

- [ ] addizione
- [x] sottrazione
- [ ] OR
- [ ] shift left 2

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Il segnale `Zero` della ALU e' usato in `beq` per capire se:

- [x] i due registri sono uguali
- [ ] il PC e' nullo
- [ ] la memoria e' vuota
- [ ] il registro destinazione e' `rd`

Fonte: `Cap5_Datapath.pdf`

---

## Multicycle

### Domanda
Nel datapath multicycle, `IR` indica:

- [x] Instruction Register
- [ ] Immediate Register
- [ ] Internal RAM
- [ ] Instruction Reset

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Nel datapath multicycle, `MDR` conserva:

- [ ] il valore del PC
- [x] il dato letto dalla memoria
- [ ] il codice ALUOp
- [ ] il branch target sempre

Fonte: `Cap5_Datapath.pdf`

---

### Domanda
Nel multicycle, la control unit e' spesso rappresentata come:

- [ ] una sola porta AND
- [x] una FSM
- [ ] una memoria dati
- [ ] un registro MIPS

Fonte: `Cap5_Datapath.pdf`

---

## Lezione 6 - Eccezioni

### Domanda
Una eccezione e':

- [x] un evento sincrono generato all'interno del processore
- [ ] un evento asincrono generato sempre da I/O
- [ ] una normale istruzione di salto
- [ ] un registro del coprocessore 0

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Una interruzione e':

- [ ] un evento sempre causato da overflow
- [x] un evento asincrono esterno al processore
- [ ] una istruzione non valida
- [ ] il contenuto del registro `EPC`

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Nel modello MIPS della lezione, la causa dell'eccezione viene salvata in:

- [ ] `EPC`
- [x] `Cause`
- [ ] `MDR`
- [ ] `ALUOut`

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Nel modello multi-ciclo della lezione, quando avviene una eccezione si salva:

- [ ] `EPC <- PC + 4`
- [x] `EPC <- PC - 4`
- [ ] `EPC <- MDR`
- [ ] `EPC <- ALUOut + 4`

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
L'indirizzo fisso dell'handler MIPS mostrato nella lezione e':

- [ ] `0x00400000`
- [ ] `0x10010000`
- [x] `0x80000180`
- [ ] `0x00000030`

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Nel datapath con eccezioni, `PCSource=11` seleziona:

- [ ] il branch target in `ALUOut`
- [ ] il jump target
- [ ] l'output diretto della ALU
- [x] l'indirizzo fisso dell'handler

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Il registro CP0 numero 14 e':

- [ ] `Cause`
- [ ] `Status`
- [x] `EPC`
- [ ] `BadVAddr`

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Il registro CP0 numero 13 e':

- [ ] `EPC`
- [ ] `BadVAddr`
- [x] `Cause`
- [ ] `MDR`

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Il codice `AdEL` indica:

- [x] address error in load o instruction fetch
- [ ] arithmetic overflow
- [ ] syscall
- [ ] breakpoint

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Il codice `Ov` indica:

- [ ] address error in store
- [x] arithmetic overflow
- [ ] reserved instruction
- [ ] hardware interrupt

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Nell'esempio di overflow della lezione, dopo l'eccezione il `PC` vale:

- [ ] `0x00400030`
- [x] `0x80000180`
- [ ] `0x10010003`
- [ ] `0x00000000`

Fonte: `Lezione6-Eccezioni-2025.pdf`

---

### Domanda
Nell'esercizio con `lw $t2, 3($t0)` e `$t0 = 0x10010000`, `BadVAddr` vale:

- [ ] `0x10010000`
- [ ] `0x10010004`
- [x] `0x10010003`
- [ ] `0x0040002c`

Fonte: `Lezione6-Eccezioni-2025.pdf`
