# Registri MIPS principali

Fonte: `Lezione1-ISA1-2025.pdf`, slide 14 e riferimento ad Appendice A. Affidabilita: alta.

| Nome | Numero | Uso |
|---|---:|---|
| `$zero` | 0 | costante 0 |
| `$at` | 1 | riservato assembler |
| `$v0-$v1` | 2-3 | risultati di funzione / expression evaluation |
| `$a0-$a3` | 4-7 | argomenti |
| `$t0-$t7` | 8-15 | temporanei non preservati |
| `$s0-$s7` | 16-23 | saved, preservati |
| `$t8-$t9` | 24-25 | temporanei non preservati |
| `$k0-$k1` | 26-27 | riservati kernel |
| `$gp` | 28 | global pointer |
| `$sp` | 29 | stack pointer |
| `$fp` | 30 | frame pointer |
| `$ra` | 31 | return address |

Negli esercizi di codifica spesso vengono usati direttamente i numeri dei registri. Per esempio:

| Numero | Nome |
|---:|---|
| `$8` | `$t0` |
| `$9` | `$t1` |
| `$10` | `$t2` |

