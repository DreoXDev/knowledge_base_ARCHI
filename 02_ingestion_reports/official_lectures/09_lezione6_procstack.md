# Ingestion report - Lezione6 ProcStack

## Fonte

- File: `01_sources/official_lectures/Lezione6-ProcStack-2025.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta, con alcune formule/sintassi normalizzate nelle note
- Argomenti principali: procedure MIPS, convenzioni registri, procedure innestate, stack, stack frame, `$sp`, `$fp`, `$ra`

## Concetti estratti

- Convenzioni d'uso dei registri MIPS.
- Differenza tra registri `$t` e `$s`.
- Registri `$t` come caller-saved.
- Registri `$s` come callee-saved.
- Procedure foglia e procedure non foglia.
- Necessita' di salvare `$ra` nelle procedure non foglia.
- Uso dello stack per registri salvati, return address, frame pointer, variabili locali, parametri oltre i primi 4.
- Stack frame / procedure frame.
- Ruolo di `$sp` e `$fp`.
- Prologo ed epilogo di procedura.
- Esercizio completo con `main`, `min_array` e `min2numeri`.

## Convenzioni registri

| Registro | Convenzione |
|---|---|
| `$t0-$t9` | caller-saved |
| `$a0-$a3` | caller-saved se il chiamante vuole preservarli |
| `$s0-$s7` | callee-saved |
| `$ra` | salvato dalla procedura chiamata se non foglia |
| `$sp` | stack pointer, da ripristinare |
| `$fp` | frame pointer, da salvare/ripristinare se usato |

## Stack frame e procedure non foglia

- Lo stack cresce verso indirizzi piu' bassi.
- Allocare stack = decrementare `$sp`.
- Liberare stack = incrementare `$sp`.
- `$sp` punta alla prima parola del frame.
- `$fp` punta all'ultima parola del frame.
- Una procedura non foglia deve salvare `$ra` perche' una nuova `jal` lo sovrascrive.

## Esercizi ufficiali presenti

- `min2numeri`: procedura foglia che ritorna il minimo tra due interi.
- `min_array`: procedura non foglia che trova il minimo in un array e chiama `min2numeri`.
- `main`: trattato come procedura, frame da 40 byte, chiama `min_array` e stampa il risultato con syscall `print_int`.

## Regole operative salvate nella KB

- `$t`: il chiamante salva se vuole conservare.
- `$s`: la procedura chiamata salva se usa.
- Procedura foglia = non chiama altre procedure.
- Procedura non foglia = chiama altre procedure e deve salvare `$ra`.
- Frame spesso multiplo di 8 byte.
- Dopo `addi $sp, $sp, -N`, negli esempi si usa `$fp = $sp + N - 4`.
- `min_array` assume array con almeno 2 elementi.

## Possibili domande chiuse

Sono state aggiunte domande su:

- registri `$t` e `$s`;
- caller-saved e callee-saved;
- procedure foglia/non foglia;
- crescita stack;
- allocazione/liberazione stack;
- ruolo di `$sp` e `$fp`;
- `min_array` e `min2numeri`.

## Possibili domande aperte

Sono state aggiunte tracce su:

- differenza tra registri `$t` e `$s`;
- procedure foglia e non foglia;
- uso dello stack nelle procedure;
- stack frame, `$sp`, `$fp`;
- prologo ed epilogo;
- esercizio `min_array`.

## Ambiguita / refusi verificati

- La slide con frame da 32 byte contiene `addi $sp, $sp. -32`; nella KB e' corretto in `addi $sp, $sp, -32`.
- La formula testuale per `$fp` contiene un segno meno ambiguo. Gli esempi usano la forma coerente `$fp = $sp + frame_size - 4` dopo la decrementazione di `$sp`.
- `move` e' pseudoistruzione; nelle note e' segnalata come traducibile in `add dest, src, $zero`.
- L'esercizio assume array con piu' di un elemento.

## Verifiche

- Per l'array `-1, 10, 3, 57, -100, 7, 9, -10, 9, 0`, il minimo atteso e' `-100`.
- `min_array` e' non foglia perche' chiama `min2numeri`.
- `min2numeri` e' foglia.

## Collegamenti con lezioni precedenti

- Lezione5 Procedure: `jal`, `jr`, `$ra`, passaggio parametri.
- Lezione4 ASM1: pseudoistruzioni, direttive, stack nel layout memoria.
- Esercitazione3 ASM: procedure foglia, procedure annidate, stack.

## Checklist

- [x] PDF salvato in `01_sources/official_lectures/`.
- [x] Creato ingestion report.
- [x] Aggiornata nota registri simbolici.
- [x] Creata nota `$t` vs `$s`.
- [x] Aggiornata nota procedure foglia/non foglia.
- [x] Creata nota stack frame `$sp`/`$fp`.
- [x] Creata nota prologo/epilogo.
- [x] Creata scheda esercizio `min_array` / `min2numeri`.
- [x] Aggiornata method card procedure stack.
- [x] Creata method card caller/callee saved.
- [x] Creata method card stack frame.
- [x] Creata method card procedure non foglia.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornati RAG_RETRIEVAL_INDEX e RAG_PATTERN_MAP.

