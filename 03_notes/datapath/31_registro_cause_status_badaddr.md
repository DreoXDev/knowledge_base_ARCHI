# Cause, Status e BadVAddr

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Cause

Il registro `Cause` contiene informazioni sull'evento.

Nella rappresentazione mostrata dalla lezione include:

- bit di pending interrupts;
- campo exception code.

Il campo exception code identifica il tipo di eccezione o interruzione.

## Status

Il registro `Status` contiene informazioni sullo stato del processore e sui permessi/maschere legate alla gestione delle interruzioni.

Per lo studio della lezione, e' importante riconoscerlo come registro CP0 numero `12`.

## BadVAddr

`BadVAddr` contiene l'indirizzo di memoria che ha causato una eccezione di accesso.

Esempio:

```text
lw $t2, 3($t0)
```

Se `$t0 = 0x10010000`, l'indirizzo effettivo e':

```text
0x10010000 + 3 = 0x10010003
```

Per una `lw`, questo indirizzo non e' allineato a 4 byte. Quindi:

```text
BadVAddr = 0x10010003
```

## Promemoria

| Registro | Numero CP0 | Da ricordare |
|---|---:|---|
| `BadVAddr` | 8 | indirizzo problematico |
| `Status` | 12 | stato e maschere |
| `Cause` | 13 | codice causa |
| `EPC` | 14 | indirizzo istruzione corrente |

