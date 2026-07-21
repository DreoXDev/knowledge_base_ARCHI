# Flashcards - mega_real_confirmed

Formato: domanda sul fronte, risposta sul retro. Provenienza sempre esplicita.

## FC-0556 - cache_memoria - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Si descrivano write-through e write-back, con vantaggi e svantaggi.

### Retro

Write-through: ogni scrittura in cache aggiorna subito anche il livello inferiore; semplice e coerente, ma genera piu traffico e spesso richiede write buffer. Write-back: aggiorna solo la cache e marca la linea dirty; scrive in memoria al rimpiazzo; riduce traffico ma complica coerenza e gestione.

## FC-0557 - cache_memoria - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Perche una cache L1 molto grande non e sempre migliore?

### Retro

Riduce capacity miss, ma aumenta hit time, area, consumo e complessita. Poiche L1 e nel cammino critico della CPU, spesso conviene piccola e veloce, con L2/L3 piu grandi.

## FC-0558 - cache_memoria - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Perche molti processori usano replacement random in cache?

### Retro

Random e semplice, veloce ed economico in hardware. Evita contatori/timestamp di LRU; il guadagno di politiche piu precise spesso non giustifica costo e latenza.

## FC-0559 - pipelining - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Il pipelining diminuisce il tempo di completamento di una singola istruzione?

### Retro

No: aumenta il throughput sovrapponendo fasi di istruzioni diverse, ma una singola istruzione deve attraversare tutte le fasi e puo subire stall.

## FC-0560 - pipelining - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Una lunga sequenza senza salti condizionati migliora o peggiora una CPU pipeline?

### Retro

Migliora il rendimento: riduce control hazard e flush, consente alla pipeline di restare piena e completare piu istruzioni per unita di tempo.

## FC-0561 - pipelining - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Cos e un data hazard? Fai un esempio e una soluzione.

### Retro

Dipendenza da un risultato non ancora disponibile. Esempio: add $t0,$t1,$t2; sub $t3,$t0,$t4. Soluzioni: forwarding, stall, hazard detection, riordinamento del compilatore.

## FC-0562 - io_dma_interrupt - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Perche il DMA e migliorativo rispetto a programmed I/O e interrupt per grandi trasferimenti?

### Retro

La CPU configura il controller e poi prosegue; il DMA trasferisce direttamente periferica-memoria. Riduce busy waiting e overhead per dato, usando interrupt finale per completamento.

## FC-0563 - io_dma_interrupt - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Ha senso un sistema con DMA ma senza interrupt?

### Retro

Non in generale: senza interrupt la CPU dovrebbe fare polling sul controller per sapere fine/errori, perdendo parte del vantaggio. DMA e interrupt sono complementari.

## FC-0564 - io_dma_interrupt - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Nel Memory Mapped I/O come accede la CPU ai dispositivi?

### Retro

Accede a registri di stato/controllo/dati mappati nello spazio indirizzi usando normali istruzioni di load/store.

## FC-0565 - eccezioni - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Quali operazioni hardware avvengono quando si attiva un gestore di eccezioni MIPS?

### Retro

Salva l indirizzo in EPC, scrive il codice in Cause, imposta PC all handler 0x80000180, trasferisce controllo al gestore. Il software salva/ripristina registri e ritorna con eret.

## FC-0566 - isa_mips - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Relazione tra formato R, registri MIPS e numero di registri accessibili.

### Retro

Nel formato R ogni campo registro ha 5 bit, quindi indirizza 2^5=32 registri general purpose.

## FC-0567 - isa_mips - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Relazione tra formato J e finestra di salto MIPS.

### Retro

J ha campo address di 26 bit; si shiftano 2 bit a sinistra e si concatenano i 4 bit alti del PC, raggiungendo una regione da 2^28 byte = 256 MiB.

## FC-0568 - isa_mips - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

A una pseudoistruzione MIPS32 corrisponde cosa?

### Retro

Una o piu istruzioni macchina native generate dall assemblatore; non e implementata direttamente dall hardware.

## FC-0569 - assembly_catena - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Cosa fa il linker nella catena programmativa?

### Retro

Prende object file e librerie, risolve riferimenti esterni, riloca indirizzi, produce eseguibile senza unresolved references.

## FC-0570 - assembly_catena - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Cosa fa l assemblatore nella catena programmativa?

### Retro

Traduce assembly in object file, costruisce symbol table, codifica istruzioni, registra relocation info e unresolved references.

## FC-0571 - assembly_catena - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

In MIPS/SPIM cosa identifica un etichetta?

### Retro

Una locazione di memoria, gestita dall assemblatore tramite symbol table.

## FC-0572 - datapath - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Quali segnali si scambiano datapath e control unit?

### Retro

La control unit riceve opcode/funct e segnali di stato come Zero/Overflow; invia segnali a mux, ALU, registri e memoria: RegWrite, MemRead, MemWrite, ALUSrc, ALUOp, PCWrite, PCSource, IorD.

## FC-0573 - datapath - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Perche il register file fornisce due registri in uscita contemporaneamente?

### Retro

Molte istruzioni MIPS usano due operandi sorgente nello stesso ciclo/fase, per esempio R-type e branch; due porte di lettura evitano letture seriali.

## FC-0574 - numeri_codifica - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Si descriva il problema dell overflow.

### Retro

Overflow: il risultato matematico di un operazione non e rappresentabile nel numero di bit disponibili. In CA2, somma di due positivi che produce negativo o due negativi che produce positivo indica overflow.

## FC-0575 - numeri_codifica - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Come si ottiene -x in complemento a 2 su n bit?

### Retro

Rappresenti x su n bit, inverti tutti i bit e aggiungi 1. Valido se x e nel range rappresentabile.

## FC-0576 - circuiti - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Ingressi e uscite di un full-adder.

### Retro

Ingressi: A, B, CarryIn. Uscite: Sum e CarryOut. Somma tre bit e produce bit risultato piu riporto.

## FC-0577 - circuiti - aperta

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `06_exam_training/mega_question_bank/mega_high_frequency_solutions.md`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]], [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]].

### Fronte

Differenza tra macchina combinatoria e sequenziale.

### Retro

Combinatoria: uscita dipende solo dagli ingressi correnti. Sequenziale: uscita/stato futuro dipende da ingressi e stato precedente, quindi ha memoria.

## FC-0578 - isa_mips - chiusa

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_1.jpeg`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_image_transcriptions]], [[05_method_cards/isa/encode_decode_r_type]].

### Fronte

Codifica in binario `sub $s0,$s4,$s1`.

### Retro

R-type: `op=000000`, `rs=$s4=10100`, `rt=$s1=10001`, `rd=$s0=10000`, `shamt=00000`, `funct=sub=100010`. Risultato: `0000 0010 1001 0001 1000 0000 0010 0010`.

## FC-0579 - isa_mips - chiusa

Provenienza: `mega_asset_reale`. Stato: `confirmed_with_visual_uncertainty`.

Fonte: `raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_2.jpeg`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_image_transcriptions]], [[05_method_cards/isa/encode_decode_i_type]].

### Fronte

Decodifica `0011 0101 1010 1111 0000 0000 0001 1011`.

### Retro

`001101` e' `ori`; `rs=01101=$t5`; `rt=01111=$t7`; immediato `0x001B=27`. Risultato: `ori $t7,$t5,27`.

## FC-0580 - isa_mips - chiusa

Provenienza: `mega_asset_reale`. Stato: `confirmed`.

Fonte: `raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_3.jpeg`.

Riferimenti: [[06_exam_training/mega_question_bank/mega_image_transcriptions]], [[05_method_cards/isa/encode_decode_i_type]], [[03_notes/isa/04_load_store]].

### Fronte

Decodifica `0xACC90018`.

### Retro

`0xACC90018` = `sw $t1,24($a2)`: opcode `101011=sw`, `rs=$a2`, `rt=$t1`, immediato `24`. Se nelle opzioni compare solo `sw $t0,24($a2)`, la risposta corretta e' `nessuna delle altre risposte e' corretta`.
