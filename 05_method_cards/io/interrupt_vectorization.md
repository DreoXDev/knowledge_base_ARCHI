# Method card - Vettorizzazione interrupt

Fonte: `IOinterruptSel.pdf`.

## Idea

La periferica invia un codice identificativo.

La CPU usa:

```text
base_vettore + codice_periferica
```

per trovare il gestore corretto.

## Vettore interrupt

Contiene gli indirizzi di inizio dei diversi gestori.

## MIPS32

MIPS32 ha un unico gestore, ma usa i bit del `Cause` register per analizzare le linee di interrupt.

