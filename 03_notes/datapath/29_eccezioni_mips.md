# Gestione delle eccezioni in MIPS

Fonte: `Lezione6-Eccezioni-2025.pdf`.

Nel modello MIPS della lezione, la gestione delle eccezioni usa un indirizzo fisso e alcuni registri speciali.

## Registri coinvolti

- `Cause`: contiene il motivo dell'eccezione.
- `EPC`: contiene l'indirizzo dell'istruzione che ha causato l'eccezione.

`EPC` significa Exception Program Counter.

## Passi MIPS

1. Individuare l'evento.
2. Individuare la causa.
3. Salvare la causa in `Cause`.
4. Interrompere il programma corrente.
5. Salvare in `EPC` l'indirizzo dell'istruzione corrente.
6. Saltare al gestore di eccezioni a indirizzo fisso.

Nel datapath multi-ciclo della lezione:

```text
EPC <- PC - 4
PC <- 0x80000180
```

Si usa `PC - 4` perche', durante il fetch, il `PC` e' gia' stato incrementato a `PC+4`.

## Esempi di cause

- istruzione non valida: riconosciuta dalla control unit durante il decode;
- overflow aritmetico: segnalato dalla ALU durante l'execute di una R-Type.

## Stato salvato automaticamente

Nel modello MIPS della lezione viene salvato automaticamente il `PC` tramite `EPC`.

Altri registri non sono salvati dal processore. Se servono, l'handler deve salvarli esplicitamente.

