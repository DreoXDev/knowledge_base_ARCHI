# Esercizi - Segnali di controllo ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 22-25.

## Obiettivo

Data un'operazione, indicare quali segnali servono.

## Tabella base

| Operazione | Idea hardware |
|---|---|
| AND | selezionare porta AND |
| OR | selezionare porta OR |
| ADD | selezionare full-adder |
| SUB | invertire B + CarryIn=1 + full-adder |
| NOR | invertire A e B + usare AND |
| SLT | sottrarre + usare Less sul bit 0 |
| BEQ | sottrarre + controllare Zero |

## Nota

La codifica binaria esatta dei segnali va verificata sulle slide finali o nella tabella di controllo usata nella repo.

