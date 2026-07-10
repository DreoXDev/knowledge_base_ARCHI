# Method card - Syscall MIPS

Fonte: `Lezione5-Procedure-2025.pdf`, slide 12-15.

## Procedura

1. Metti in `$v0` il codice della syscall.
2. Metti i parametri in `$a0-$a3`.
3. Scrivi:

```mips
syscall
```

## Codici essenziali

| Servizio | Codice | Parametri | Risultato |
|---|---:|---|---|
| `print_int` | 1 | `$a0 = valore intero` | - |
| `print_string` | 4 | `$a0 = indirizzo stringa` | - |
| `read_int` | 5 | - | `$v0 = intero letto` |
| `read_string` | 8 | `$a0 = buffer`, `$a1 = length` | - |
| `exit` | 10 | - | - |
| `exit2` | 17 | `$a0 = result` | - |

## Trappole

- `print_int`: parametro per valore.
- `print_string`: parametro per indirizzo.
- Per stampare una stringa si usa `la`.
- Per stampare un intero salvato in memoria si usa prima `lw`.

