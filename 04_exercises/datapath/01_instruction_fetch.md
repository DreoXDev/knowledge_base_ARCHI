# Esercizio - Instruction fetch

Fonte: `Cap5_Datapath.pdf`, sezione 5.3.

## Pattern

Dato un valore del PC, descrivere cosa succede nel fetch.

## Soluzione generale

1. Il PC contiene l'indirizzo dell'istruzione corrente.
2. L'indirizzo viene mandato alla instruction memory.
3. La instruction memory produce l'istruzione.
4. Un adder calcola `PC + 4`.
5. Se non ci sono branch/jump presi, il prossimo PC e' `PC + 4`.

## Formula

```text
Instruction = InstructionMemory[PC]
Next sequential PC = PC + 4
```

## Trappola

In MIPS non si usa `PC+1`: ogni istruzione occupa 4 byte.

## Versione Lezione 4

### Domanda

Cosa serve per implementare il fetch?

### Risposta

Servono:

- instruction memory;
- PC;
- adder.

### Passi

```text
Instruction Register = Memory[PC]
PC = PC + 4
```
