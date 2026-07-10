# Stack frame, `$sp` e `$fp`

Fonte: `Lezione6-ProcStack-2025.pdf`, slide 6-11. Affidabilita: alta, con refuso/ambiguita segnalati.

## Stack

Lo stack e' usato per salvare dati temporanei legati all'esecuzione di una procedura.

Puo' contenere:

- parametri oltre i primi 4;
- registri salvati;
- return address `$ra`;
- frame pointer `$fp`;
- variabili locali;
- dati locali con lifetime limitato all'esecuzione della procedura.

## Crescita dello stack

Lo stack cresce verso indirizzi piu' bassi.

Per allocare spazio:

```mips
addi $sp, $sp, -N
```

Per liberare spazio:

```mips
addi $sp, $sp, N
```

## `$sp`

`$sp` e' lo stack pointer.

Nella lezione:

- viene modificato all'inizio della procedura;
- viene ripristinato alla fine;
- puo' essere usato come registro base per accedere ai dati locali.

## `$fp`

`$fp` e' il frame pointer.

La slide dice:

- `$sp` punta alla prima parola del frame;
- `$fp` punta all'ultima parola del frame.

Il frame e' il blocco di memoria associato alla chiamata della procedura.

## Dimensione del frame

Un frame di solito e' multiplo della parola doppia, quindi multiplo di 8 byte.

Esempio frame di 32 byte:

```mips
addi $sp, $sp, -32
addi $fp, $sp, 28
sw   $ra, 0($fp)
```

Nella slide compare:

```mips
addi $sp, $sp. -32
```

Nella KB si usa la forma corretta:

```mips
addi $sp, $sp, -32
```

## Nota sulla formula di `$fp`

La slide testuale riporta una formula con sottrazione, ma gli esempi usano:

```text
$fp = $sp + frame_size - 4
```

dopo aver gia' decrementato `$sp`.

Esempio:

```mips
addi $sp, $sp, -32
addi $fp, $sp, 28
```

Per coerenza con il codice, nelle schede operative si usa questa forma.

