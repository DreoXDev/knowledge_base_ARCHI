# Esercizio - Registri del coprocessore 0

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Testo

Completa la tabella con numero e funzione dei registri CP0:

| Registro | Numero | Funzione |
|---|---:|---|
| `BadVAddr` | ? | ? |
| `Status` | ? | ? |
| `Cause` | ? | ? |
| `EPC` | ? | ? |

## Soluzione

| Registro | Numero | Funzione |
|---|---:|---|
| `BadVAddr` | 8 | indirizzo problematico |
| `Status` | 12 | stato del processore e maschere |
| `Cause` | 13 | causa dell'eccezione/interruzione |
| `EPC` | 14 | indirizzo dell'istruzione coinvolta |

## Extra

- `mfc0`: copia da CP0 a registro generale.
- `mtc0`: copia da registro generale a CP0.

