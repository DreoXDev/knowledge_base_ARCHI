# Method card - Registri CP0 per eccezioni

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Tabella minima

| Registro | Numero | Ricorda |
|---|---:|---|
| `BadVAddr` | 8 | indirizzo problematico |
| `Status` | 12 | stato e maschere |
| `Cause` | 13 | causa |
| `EPC` | 14 | instruction address |

## Istruzioni

- `mfc0`: move from coprocessor 0.
- `mtc0`: move to coprocessor 0.

## Come usarli in un esercizio

1. Se la domanda chiede la causa, guarda `Cause`.
2. Se chiede l'istruzione che ha generato l'evento, guarda `EPC`.
3. Se chiede l'indirizzo di memoria problematico, guarda `BadVAddr`.

