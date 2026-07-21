# Domanda — Ingressi della Control Unit multiciclo MIPS32

## Testo della domanda

> **Si descrivano gli ingressi della rete Control Unit nel datapath multi-ciclo MIPS32.**

## Risposta concisa

La Control Unit riceve soprattutto:

- l'**opcode** dell'istruzione nel registro IR, che identifica la classe dell'operazione;
- per le istruzioni R-type, anche il campo **funct**, se la scelta dell'ALU non è delegata interamente a un segnale ALUOp;
- lo **stato corrente** della FSM, memorizzato nel registro di stato.

Da questi ingressi genera i segnali di controllo del datapath e lo stato successivo: abilitazioni dei registri (IRWrite, PCWrite, RegWrite), selettori dei mux, lettura/scrittura memoria, operazione ALU e scelta della sorgente del PC.

## Fonti

- raw_assets/Mega/1 - Esami/[21-22] Foto Esami/ARCHI-Q-2122_3.jpg
- 06_exam_training/open_questions/mips_control_unit_domande_aperte.md

## Appendice

**Stato:** verificata da fotografia.
