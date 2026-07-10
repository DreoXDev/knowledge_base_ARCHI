# Method card - Valori dei registri in eccezione

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Overflow aritmetico

Esempio della lezione:

```text
PC       = 0x80000180
EPC      = 0x00400030
Cause    = 0x00000030
BadVAddr = 0x00000000
```

Interpretazione:

- `PC`: handler;
- `EPC`: istruzione `add` che ha causato overflow;
- `Cause`: overflow;
- `BadVAddr`: nullo, perche' non e' un errore di indirizzo.

## Accesso non allineato

Se:

```mips
lw $t2, 3($t0)
```

e:

```text
$t0 = 0x10010000
```

allora:

```text
BadVAddr = 0x10010003
Cause    = AdEL
```

Se l'esercizio conta `la` come singola istruzione e il programma parte da `0x00400024`:

```text
EPC = 0x0040002c
```

## Attenzione

`la` e' una pseudoistruzione. In simulatore puo' espandersi in piu' istruzioni e cambiare gli indirizzi effettivi.

