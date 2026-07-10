# Fetch, Decode, Execute

Fonte: `Lezione4-Datapath-2025.pdf`, slide 6-12. Affidabilita: alta.

## Fetch

Nel passo di fetch il processore:

1. legge l'istruzione dalla memoria;
2. salva l'istruzione in un registro dedicato, detto Instruction Register;
3. usa il PC per sapere quale indirizzo leggere;
4. incrementa il PC di 4 per puntare alla prossima istruzione.

Schema:

```text
Instruction Register = Memory[PC]
PC = PC + 4
```

## Decode

Nel passo di decode il processore:

1. legge i vari campi dell'istruzione;
2. identifica il tipo di istruzione usando l'opcode;
3. se necessario, usa anche il funct code;
4. decide quali passi servono per l'esecuzione.

## Execute

Nel passo di execute il processore esegue i passi necessari per completare l'istruzione.

Il comportamento dipende dalla classe:

- R-Type;
- `lw`;
- `sw`;
- `beq`;
- `j`.

## Nota

Questa divisione e' particolarmente naturale nel datapath multi-ciclo, ma e' utile anche per spiegare il single-cycle a livello concettuale.
