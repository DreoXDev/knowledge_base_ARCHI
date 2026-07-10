# Ingestion report - Lezione5 Procedure

## Fonte

- File: `01_sources/official_lectures/Lezione5-Procedure-2025.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta, con alcuni refusi di sintassi corretti nelle note operative
- Argomenti principali: Assembly MIPS, procedure, passaggio parametri, `jal`, `jr`, `$ra`, syscall, stringhe

## Concetti estratti

- Flusso di controllo tra chiamante e procedura chiamata.
- `jal` come jump and link.
- `jr` come jump register.
- `$ra` come registro return address.
- `$a0-$a3` come registri argomento.
- `$v0-$v1` come registri risultato.
- Parametro per valore e parametro per indirizzo.
- Procedura come meccanismo di organizzazione e riuso del codice.
- Sei passi concettuali di una procedura.
- Problemi aperti: procedure annidate, ricorsione, stack, convenzioni `$s`/`$t`, variabili locali e stack frame.
- Syscall come meccanismo simulato di chiamata al sistema operativo.
- Stringhe `.asciiz`, terminatore `\0`, lettura byte con `lb`.

## Istruzioni e registri rilevanti

- Istruzioni: `jal`, `jr`, `add`, `lw`, `sw`, `li`, `la`, `syscall`, `lb`, `beq`, `addi`, `j`, `move`.
- Registri: `$ra`, `$a0-$a3`, `$v0-$v1`, `$t0`, `$t1`, `$t2`, `$t7`, `$s1`, `$s5`, `$s7`.

## Syscall rilevanti

| Servizio | Codice | Nota |
|---|---:|---|
| `print_int` | 1 | parametro per valore in `$a0` |
| `print_string` | 4 | parametro per indirizzo in `$a0` |
| `read_int` | 5 | risultato in `$v0` |
| `read_string` | 8 | buffer in `$a0`, length in `$a1` |
| `exit` | 10 | terminazione |
| `exit2` | 17 | terminazione con risultato in `$a0` |

## Esercizi ufficiali presenti

- Procedura `somma`, chiamata due volte dal main.
- Syscall per stampare stringa e intero.
- Calcolo lunghezza stringa senza procedura.
- Calcolo lunghezza stringa con procedura `calcola_dim_stringa`.

## Regole operative salvate nella KB

- `jal` salva in `$ra` l'indirizzo dell'istruzione successiva alla `jal`.
- `jr $ra` ritorna al chiamante.
- Parametri in `$a0-$a3`, risultati in `$v0-$v1`.
- `print_int` riceve il valore intero in `$a0`.
- `print_string` riceve l'indirizzo della stringa in `$a0`.
- Le stringhe `.asciiz` terminano con `\0`.
- Per scorrere una stringa si usa `lb` e si incrementa il puntatore di 1.
- `move` e' pseudoistruzione e puo' essere tradotta con `add`.

## Domande chiuse aggiunte

Sono state aggiunte domande su:

- comportamento di `jal`;
- indirizzo salvato in `$ra`;
- ritorno con `jr $ra`;
- registri argomento e risultato;
- codice syscall in `$v0`;
- codici `print_int` e `print_string`;
- parametro per valore/indirizzo;
- terminatore `\0`;
- uso di `lb` e incremento di 1 byte.

## Domande aperte aggiunte

Sono state aggiunte tracce su:

- spiegare `jal` e `jr`;
- passaggio parametri in MIPS;
- sei passi di una procedura;
- syscall MIPS;
- procedura che somma due interi;
- calcolare lunghezza di una stringa.

## Ambiguita / refusi verificati

- Nel main dell'esempio `somma` compare `sw $v0, 8(4t0)`: corretto in `sw $v0, 8($t0)`.
- Nell'esempio syscall compare `lw $a0, 0(4t0)`: corretto in `lw $a0, 0($t0)`.
- La slide evidenzia `exit2` codice 17; nella KB sono salvati sia `exit = 10` sia `exit2 = 17`.
- La procedura `calcola_dim_stringa` modifica `$a0`; se il chiamante avesse bisogno dell'indirizzo originale dovrebbe salvarlo.

## Collegamenti con esercitazioni precedenti

- Esercitazione 3 ASM: procedure foglia, procedure annidate e stack.
- Lezione 4 ASM1: pseudoistruzioni, direttive e `la`/`lw`.
- Esercitazione 2 ISA: istruzioni native vs pseudoistruzioni.

## Checklist

- [x] PDF salvato in `01_sources/official_lectures/`.
- [x] Creato ingestion report.
- [x] Aggiornata nota procedure `jal`/`jr`/`$ra`.
- [x] Creata nota passaggio parametri.
- [x] Creata nota syscall.
- [x] Creata nota stringhe ASM.
- [x] Creata scheda procedura `somma`.
- [x] Creata scheda syscall print.
- [x] Creata scheda lunghezza stringa con/senza procedura.
- [x] Aggiornata method card procedure stack.
- [x] Creata method card convenzioni chiamata.
- [x] Creata method card syscall.
- [x] Creata method card string length.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornati RAG_RETRIEVAL_INDEX e RAG_PATTERN_MAP.

