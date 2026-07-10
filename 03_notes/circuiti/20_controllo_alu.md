# Segnali di controllo della ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 22-25. Affidabilita: alta; codifica binaria precisa di `Operation` non fissata se non esplicita.

## Segnali principali

Nella costruzione della ALU compaiono segnali come:

```text
Operation
Ainvert
Binvert
CarryIn
Bnegate
Less
Zero
```

## Operation

Seleziona quale risultato interno mandare in uscita tramite multiplexer.

Esempio concettuale:

| Operation | Operazione |
|---|---|
| 0 | AND |
| 1 | OR |
| 2 | ADD |
| 3 | LESS / SLT |

La codifica esatta va allineata con la tabella del corso quando viene dichiarata esplicitamente.

## Ainvert

Se vale 1, inverte `a`.

## Binvert

Se vale 1, inverte `b`.

## CarryIn

E' il riporto in ingresso del full-adder.

## Bnegate

Unifica `Binvert` e `CarryIn` nei casi in cui entrambi devono valere 1, come nella sottrazione.

## Less

Serve per SLT: porta al bit 0 il risultato del confronto.

## Zero

Serve per BEQ/BNE.

## Regola da salvare

- add: `Binvert/Bnegate = 0`, `CarryIn = 0`, Operation = ADD;
- sub: `Binvert/Bnegate = 1`, `CarryIn = 1`, Operation = ADD;
- and/or: Operation seleziona AND/OR;
- nor: usare inversioni e De Morgan;
- slt: sottrazione + Less sul bit 0;
- beq: sottrazione + controllo Zero.

