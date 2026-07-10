# Multicycle datapath

Fonte: `Cap5_Datapath.pdf`, sezione 5.5.

## Idea

Nel multicycle datapath, una istruzione viene spezzata in piu' passi.

Ogni passo usa alcune risorse del datapath.

## Registri intermedi

Servono registri per conservare valori tra cicli:

- `IR` = Instruction Register;
- `MDR` = Memory Data Register;
- `A`;
- `B`;
- `ALUOut`.

## Perche servono

Nel single-cycle i dati passano direttamente da un blocco all'altro.

Nel multicycle, invece, il risultato di un ciclo deve essere conservato per il ciclo successivo.

## Esempi

- `IR` conserva l'istruzione letta dalla memoria;
- `MDR` conserva il dato letto dalla memoria;
- `A` e `B` conservano i registri letti;
- `ALUOut` conserva il risultato della ALU.

## PCWrite e PCWriteCond

Nel multicycle il PC non viene aggiornato sempre allo stesso modo.

Si usano:

```text
PCWrite
PCWriteCond
Zero
```

La scrittura condizionata del PC per branch e':

```text
PCWriteCond AND Zero
```

Il segnale finale di scrittura PC e':

```text
PCWrite OR (PCWriteCond AND Zero)
```

## Registri aggiuntivi del datapath multi-ciclo

Fonte aggiuntiva: `Lezione5-Datapath-2025.pdf`, slide 5.

Nel datapath multi-ciclo servono registri aggiuntivi per memorizzare valori intermedi tra un ciclo e il successivo.

| Registro | Significato | Cosa contiene |
|---|---|---|
| `IR` | Instruction Register | istruzione letta dalla memoria |
| `MDR` | Memory Data Register | dato letto dalla memoria |
| `A` | registro intermedio | valore letto da `Read data 1` del register file |
| `B` | registro intermedio | valore letto da `Read data 2` del register file |
| `ALUOut` | ALU output register | risultato prodotto dalla ALU |

## Riuso delle unita funzionali

Nel multi-ciclo si riusano le stesse unita funzionali:

- la ALU viene usata:
  - per operazioni aritmetico-logiche;
  - per calcolare indirizzi di memoria;
  - per incrementare il PC;
  - per calcolare indirizzi di branch;
- la memoria viene usata:
  - per leggere istruzioni;
  - per leggere dati;
  - per scrivere dati.

## Conseguenza

Serve meno replicazione rispetto al single-cycle, ma il controllo diventa piu' complesso.
