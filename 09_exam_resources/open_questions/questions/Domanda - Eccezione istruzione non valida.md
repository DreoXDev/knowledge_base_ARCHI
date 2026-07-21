# Domanda — Eccezione: istruzione non valida

## Testo della domanda

> **In quale fase del ciclo di esecuzione di un'istruzione MIPS è rilevata una eccezione di tipo “nop-istruzione non valida”? Quali azioni a livello hardware sono necessarie per la sua gestione?**

## Risposta concisa

L'eccezione è riconosciuta quando l'unità di controllo decodifica l'istruzione e non trova un opcode, o una combinazione opcode/funct, valido. Nel datapath multiciclo ciò avviene nello stato di decode; in altre implementazioni il rilevamento può essere associato allo stadio di decode/esecuzione.

L'hardware deve evitare gli effetti dell'istruzione invalida, salvare in EPC l'indirizzo dell'istruzione che ha causato l'eccezione, registrare la causa, passare in modalità kernel e caricare il PC con il vettore del gestore. Il gestore può poi terminare il programma o ripristinare un contesto valido; il ritorno usa l'istruzione dedicata, come eret.

## Fonti

- raw_assets/Mega/1 - Esami/[21-22] Foto Esami/ARCHI-Q-2122_2.jpg
- 06_exam_training/open_questions/mips_control_unit_domande_aperte.md

## Appendice

**Stato:** verificata da fotografia. La dicitura “nop-istruzione non valida” è riportata come appare nella foto.
