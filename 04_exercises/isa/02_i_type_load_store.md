# Lezione 2 ISA2 - I-type, load/store

Fonte: `Lezione2-ISA2-2025.pdf`, slide 11-13, 21-23. Affidabilita: alta con refusi segnalati.

## Esercizio A - Aggiungere 10 a quattro variabili consecutive

### Testo

Le variabili `a`, `b`, `c`, `d` sono word consecutive a partire dall'indirizzo contenuto in `$s0`. Aggiungere 10 a ciascuna variabile e salvare il risultato nella stessa locazione.

### Soluzione pulita

```mips
lw   $t0, 0($s0)
addi $t0, $t0, 10
sw   $t0, 0($s0)

lw   $t0, 4($s0)
addi $t0, $t0, 10
sw   $t0, 4($s0)

lw   $t0, 8($s0)
addi $t0, $t0, 10
sw   $t0, 8($s0)

lw   $t0, 12($s0)
addi $t0, $t0, 10
sw   $t0, 12($s0)
```

### Spiegazione

- Ogni variabile e' una word = 4 byte.
- Gli offset sono quindi `0, 4, 8, 12`.
- `$s0` contiene l'indirizzo base.
- `$t0` e' usato come registro temporaneo.
- Non bisogna sovrascrivere `$s0` con `lw $s0, 0($s0)`, perche si perderebbe l'indirizzo base.

### Nota di controllo

Nella slide 11, dopo `lw $s1, 4($s0)`, compare una riga `sw $s1, 0($s0)`, che salverebbe il secondo valore nella locazione della prima variabile. La slide 12 fornisce la versione corretta con `sw $t0, 4($s0)`.

## Variante: aggiornare il registro base

La slide 13 mostra una variante in cui si aggiorna `$s0`:

```mips
addi $s0, $s0, 4
```

Questo permette di usare offset 0 per la variabile successiva, ma bisogna ricordarsi che `$s0` e' cambiato. Per tornare all'indirizzo iniziale, si puo sottrarre l'offset accumulato o usare offset negativi.

> Nota di controllo
> Nel PDF compare `addi $s0, Ss0, 4`; la forma corretta e' `addi $s0, $s0, 4`.

## Esercizio B - Somma tra registro e memoria con salvataggio 3 word dopo

### Testo

Calcolare la somma del valore 10 memorizzato in `$s1` e del valore 20 memorizzato nella locazione di memoria specificata da `$s0 + 56`. Il risultato va memorizzato 3 word piu avanti rispetto alla locazione del secondo operando.

### Soluzione

```mips
lw  $t0, 56($s0)
add $t1, $s1, $t0
sw  $t1, 68($s0)
```

### Spiegazione

```text
secondo operando: offset 56
3 word piu avanti = 3 * 4 byte = 12 byte
offset finale = 56 + 12 = 68
```

## Esercizio C - Tradurre `lw $9, 8($10)`

### Campi

```text
opcode lw = 100011
rs = $10 = 01010
rt = $9 = 01001
offset = 8 = 0000000000001000
```

### Binario

```text
100011 01010 01001 0000000000001000
```

Raggruppamento:

```text
1000 1101 0100 1001 0000 0000 0000 1000
```

### Esadecimale

```text
0x8D490008
```

## Esercizio D - Decodificare `0x2149FFFF`

### Binario

```text
0x2149FFFF =
0010 0001 0100 1001 1111 1111 1111 1111
```

Campi I-type:

```text
op = 001000 = 0x08 = addi
rs = 01010 = 10
rt = 01001 = 9
imm = 1111111111111111 = -1 in CA2 su 16 bit
```

### Assembly

```mips
addi $9, $10, -1
```

