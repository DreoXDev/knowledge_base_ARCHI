# Passi comuni nell'esecuzione delle istruzioni MIPS

Fonte: `Cap5_Datapath.pdf`, sezione 5.1.

## Primi due passi comuni

Per ogni istruzione, i primi due passi sono uguali.

### 1. Instruction fetch

Il PC viene mandato alla instruction memory.

```text
Instruction = Mem[PC]
```

### 2. Register read

Si leggono uno o due registri usando i campi dell'istruzione.

Esempi:

- `lw`: serve leggere il registro base;
- R-type: servono due registri sorgente;
- `beq`: servono due registri da confrontare.

## Dopo i passi comuni

Le azioni dipendono dal tipo di istruzione:

| Classe | Uso ALU | Dopo ALU |
|---|---|---|
| R-type | operazione aritmetico/logica | scrive risultato in registro |
| `lw`/`sw` | calcolo indirizzo | accesso a data memory |
| `beq` | confronto tramite sottrazione | possibile aggiornamento PC |
| `j` | costruzione nuovo PC | salto incondizionato |
