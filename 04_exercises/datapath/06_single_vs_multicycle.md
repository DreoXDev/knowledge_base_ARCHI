# Esercizio - Single-cycle vs multicycle

Fonte: `Cap5_Datapath.pdf`, sezioni 5.4-5.5.

## Confronto

| Aspetto | Single-cycle | Multicycle |
|---|---|---|
| Cicli per istruzione | 1 | variabile |
| Durata ciclo | lunga | piu' corta |
| Risorse | spesso duplicate | riusate |
| Controllo | combinatorio | FSM |
| Registri intermedi | pochi/non necessari | `IR`, `MDR`, `A`, `B`, `ALUOut` |

## Domanda tipica

Perche' il single-cycle richiede instruction memory e data memory separate?

Risposta:

```text
Perche' in un solo ciclo puo' servire sia fetch dell'istruzione sia accesso ai dati.
Una sola memoria single-ported non permetterebbe due accessi nello stesso ciclo.
```

## Confronto Lezione 5

Single-cycle:

- ciclo lungo quanto istruzione piu' lenta;
- istruzioni veloci rallentate;
- unita funzionali replicate.

Multi-cycle:

- ciclo piu' corto;
- piu' cicli per istruzione;
- numero di cicli diverso per istruzioni diverse;
- unita funzionali riusate;
- registri aggiuntivi per risultati parziali.
