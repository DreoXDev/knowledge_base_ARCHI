# Codici di eccezione MIPS

Fonte: `Lezione6-Eccezioni-2025.pdf`.

Il registro `Cause` contiene un campo exception code. La tabella seguente raccoglie i codici evidenziati nella lezione.

| Mnemonico | Codice | Significato |
|---|---:|---|
| `Int` | 0 | interrupt hardware |
| `AdEL` | 4 | address error, load o instruction fetch |
| `AdES` | 5 | address error, store |
| `IBE` | 6 | bus error su instruction fetch |
| `DBE` | 7 | bus error su data access |
| `Sys` | 8 | syscall |
| `Bp` | 9 | breakpoint |
| `RI` | 10 | reserved instruction |
| `CpU` | 11 | coprocessor unusable |
| `Ov` | 12 | arithmetic overflow |
| `Tr` | 13 | trap |
| `FPE` | 15 | floating point exception |

## Due codici molto probabili in esercizio

- `AdEL = 4`: errore di indirizzo in load o fetch.
- `Ov = 12`: overflow aritmetico.

## Nota su `Cause = 0x00000030`

Nell'esempio di overflow della lezione, il registro completo vale:

```text
Cause = 0x00000030
```

Questo valore codifica l'overflow nel campo appropriato del registro, non va confuso con il solo codice numerico `Ov = 12`.

