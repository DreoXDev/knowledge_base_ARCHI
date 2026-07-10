# Passaggio parametri nelle procedure MIPS

Fonte: `Lezione5-Procedure-2025.pdf`, slide 5. Affidabilita: alta.

## Convenzioni base

MIPS usa convenzioni programmative per passare parametri e restituire risultati.

## Registri argomento

```text
$a0 - $a3
```

Sono usati per passare parametri alla procedura.

## Registri risultato

```text
$v0 - $v1
```

Sono usati per restituire risultati al chiamante.

## Sono solo convenzioni

Dal punto di vista hardware, questi registri sono registri normali.

Il loro uso per parametri e risultati e' una convenzione che permette di scrivere procedure:

- senza sapere come e' fatto il programma che le chiama;
- richiamabili senza sapere come sono fatte internamente.

## Parametro per valore e per indirizzo

Un parametro puo' essere:

- un dato;
- un indirizzo.

Esempio parametro dato:

```mips
lw $a0, 0($t0)
```

qui in `$a0` viene caricato il valore presente in memoria.

Esempio parametro indirizzo:

```mips
la $a0, stringa
```

qui in `$a0` viene caricato l'indirizzo della stringa.

## Collegamento con `lw` e `la`

- `lw` carica un contenuto;
- `la` carica un indirizzo.

Questa differenza e' fondamentale anche nelle syscall.

