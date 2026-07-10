# Instruction fetch e aggiornamento del PC

Fonte: `Cap5_Datapath.pdf`, sezioni 5.1 e 5.3.

## Componenti

Per fare instruction fetch servono:

- PC;
- instruction memory;
- adder per PC+4.

## PC

Il Program Counter contiene l'indirizzo dell'istruzione corrente.

```text
PC = address of current instruction
```

## Instruction memory

Riceve in input l'indirizzo dal PC e produce l'istruzione.

```text
Instruction = InstructionMemory[PC]
```

## PC + 4

In MIPS le istruzioni sono lunghe 4 byte.

Quindi l'indirizzo dell'istruzione successiva sequenziale e':

```text
PC + 4
```

## Nota

L'adder per PC+4 e' un'ALU fissata per fare sempre addizione.

Non serve una ALU generale per incrementare il PC.

## Componenti necessari per il fetch

Fonte aggiuntiva: `Lezione4-Datapath-2025.pdf`, slide 7-8.

Per implementare il fetch servono:

1. instruction memory;
2. program counter;
3. adder.

## Instruction memory

Riceve l'indirizzo dell'istruzione e produce l'istruzione letta.

```text
Instruction = InstructionMemory[PC]
```

## Adder per `PC+4`

Dopo il fetch, il PC viene incrementato di 4:

```text
PC = PC + 4
```

perche' le istruzioni MIPS occupano 4 byte.

## Dettaglio importante

La lezione dice che il calcolo `PC+4` puo' essere fatto usando la ALU/addizionatore.

Nel datapath disegnato spesso si usa un addizionatore dedicato.
