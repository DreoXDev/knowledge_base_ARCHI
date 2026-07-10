# Method card - Tracciare valori dei registri

Fonte: `Esercitazione3-ASM.pdf`, esercizio 1.

## Procedura

1. Scrivi i valori iniziali dei registri.
2. Esegui una istruzione alla volta.
3. Per ogni istruzione identifica:
   - registri sorgente;
   - registro destinazione;
   - operazione.
4. Aggiorna solo il registro destinazione.
5. Non cambiare registri non toccati.

## Esempio

```mips
add $t0, $s0, $s1
```

Con:

```text
$s0 = 10
$s1 = 5
```

si ottiene:

```text
$t0 = 15
```

Se un'istruzione successiva usa `$t0`, usa il valore aggiornato.

