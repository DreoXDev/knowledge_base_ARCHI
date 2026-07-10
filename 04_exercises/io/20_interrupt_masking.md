# Esercizio - Mascheramento interrupt

Fonte: `IOinterruptSel.pdf`.

## Domanda tipo

Cos'e' il mascheramento degli interrupt?

## Risposta

Il mascheramento permette di disabilitare temporaneamente uno o piu' interrupt.

Serve quando non si vuole essere interrotti, per esempio:

- durante la gestione di un altro interrupt;
- in una sezione critica;
- per precise necessita del programmatore.

## Mascheramento globale

Un bit globale abilita o disabilita la generazione dell'interrupt della CPU.

```text
bit globale = 1 -> interrupt abilitati
bit globale = 0 -> interrupt disabilitati
```

## Mascheramento per linea

Alcune architetture permettono un bit di maschera per ogni bit del `Cause` register.

Ogni coppia:

```text
Cause bit AND mask bit
```

decide se quella linea puo' generare interrupt.

## Caso MIPS

MIPS non ha un vero `RMI` separato.

Usa i bit dall'8 al 15 dello `Status` register.

