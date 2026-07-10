# Method card - Ciclo su array di word

Fonte: `Esercitazione3-ASM.pdf`, esercizi 3, 4 e 6.

## Schema

```mips
    la/add puntatore, array
    inizializza contatore
    inizializza accumulatore

ciclo:
    lw   temp, 0(puntatore)
    ...
    addi puntatore, puntatore, 4
    aggiorna contatore
    branch ciclo

fine:
    ...
```

## Regole

- word = 4 byte;
- per avanzare di un elemento: `+4`;
- l'offset di `lw`/`sw` e' immediato, non registro;
- scegliere se usare:
  - puntatore che si aggiorna;
  - offset costanti diversi.

## Branch di uscita

Per scrivere i valori da 8 a 0 inclusi, bisogna uscire solo quando il contatore diventa negativo:

```mips
bltz $t2, fine_ciclo
```

