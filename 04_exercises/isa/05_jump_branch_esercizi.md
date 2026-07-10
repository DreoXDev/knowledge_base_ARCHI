# Esercitazione 2 ISA - Jump e branch

Fonte: `Esercitazione2-ISA.pdf`, esercizi 9-12. Affidabilita: alta, calcoli verificati.

## Esercizio 9 - Campo target di `j`

### Traccia

Trovare il campo target di una istruzione `j target` affinche la prossima istruzione eseguita sia quella all'indirizzo `0x00400008`.

### Soluzione

Per J-type:

```text
indirizzo_effettivo = { PC[31:28], target[25:0], 00 }
```

Per ottenere:

```text
0x00400008
```

si tolgono:

- i primi 4 bit, se coincidono con quelli del PC;
- gli ultimi 2 bit, perche le istruzioni sono allineate a word.

Campo target:

```text
0000 0100 0000 0000 0000 0000 10
```

Nota: se i primi 4 bit dell'indirizzo target non coincidono con i primi 4 bit del PC, quel salto non e' rappresentabile con una singola istruzione J-type.

## Esercizio 10 - Indirizzo piu lontano raggiungibile con jump

### Traccia

```text
PC = 00110010010010110010000100011000
```

Il jump piu lontano in avanti si ottiene con:

```text
target = 11111111111111111111111111
```

Indirizzo massimo:

```text
PC[31:28] target 00
```

Quindi:

```text
0011 1111 1111 1111 1111 1111 1111 1100
```

Esadecimale:

```text
0x3FFFFFFC
```

## Esercizio 11 - `beq` che salta 12 istruzioni

### Traccia

Scrivere in linguaggio macchina l'istruzione assembly MIPS che salta 12 istruzioni se i contenuti dei registri `$12` e `$15` sono uguali.

Assembly:

```mips
beq $12, $15, dodicidopo
```

Campi:

```text
op = 000100 = beq
rs = $12 = 01100
rt = $15 = 01111
offset = 12 = 0000000000001100
```

Binario:

```text
000100 01100 01111 0000000000001100
```

Senza spazi:

```text
00010001100011110000000000001100
```

## Esercizio 12 - Indirizzo piu lontano in avanti con `bne`

### Traccia

```text
PC = 00100010110000110110001001000000
```

Massimo offset positivo su 16 bit in CA2:

```text
0111111111111111
```

Come offset in byte:

```text
0111111111111111 << 2 = 00000000000000011111111111111100
```

Somma:

```text
PC      = 00100010110000110110001001000000
offset  = 00000000000000011111111111111100
target  = 00100010110001010110001000111100
```

Esadecimale:

```text
target = 0x22C5623C
```

### Nota di attenzione

Nel materiale teorico il branch target viene spiegato come:

```text
target = CA + 4 + offset*4
```

In questa esercitazione la soluzione somma direttamente al contenuto del PC il massimo `offset*4`. Dipende da cosa l'esercizio intende per PC:

- se PC e' gia incrementato, si somma `offset*4`;
- se PC indica l'indirizzo dell'istruzione corrente, si usa `CA + 4 + offset*4`.

