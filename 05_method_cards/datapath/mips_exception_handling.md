# Method card - Gestione eccezione MIPS

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Sequenza da ricordare

```text
Cause <- codice causa
EPC   <- PC - 4
PC    <- 0x80000180
```

## Perche'

- `Cause` dice cosa e' successo.
- `EPC` dice dove e' successo.
- `PC` viene caricato con l'indirizzo dell'handler.

## Segnali datapath

Da citare se la domanda parla di datapath:

- `CauseWrite`;
- `EPCWrite`;
- `IntCause`;
- `PCSource=11`.

## Due casi della lezione

| Caso | Dove nasce | Causa |
|---|---|---|
| Istruzione non valida | control unit / decode | opcode non riconosciuto |
| Overflow | ALU / execute | risultato non rappresentabile |

