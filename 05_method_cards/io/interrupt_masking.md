# Method card - Mascheramento interrupt

Fonte: `IOinterruptSel.pdf`.

## Perche'

Serve quando non si vuole essere interrotti.

## Globale

Un bit abilita/disabilita tutti gli interrupt.

## Per linea

Un bit di maschera per ogni bit del `Cause` register.

```text
interrupt_linea = Cause_bit AND Mask_bit
```

## MIPS

Non ha un vero `RMI` separato.

Usa i bit 8-15 dello `Status` register.

## Non mascherabili

Interrupt di emergenza, per esempio mancanza alimentazione.

