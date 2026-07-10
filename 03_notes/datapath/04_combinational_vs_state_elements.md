# Elementi combinatori e state elements nel datapath

Fonte: `Cap5_Datapath.pdf`, sezione 5.2.

## Elementi combinatori

Un elemento combinatorio produce output che dipendono solo dagli input correnti.

Esempi nel datapath:

- ALU;
- adders;
- mux;
- sign extend;
- shift left 2.

## State elements

Uno state element contiene memoria/stato.

Esempi nel datapath:

- PC;
- instruction memory;
- data memory;
- register file;
- registri intermedi del multicycle datapath.

## Clock

Gli state elements vengono aggiornati sul fronte di clock.

Un elemento di stato puo' essere letto e scritto nello stesso ciclo se si usa una metodologia edge-triggered.

## Regola da esame

Il datapath alterna:

```text
state elements -> combinational logic -> state elements
```

Il clock cycle deve essere abbastanza lungo perche' i segnali si propaghino e siano stabili prima del fronte attivo.
