# Method card - Calcolo offset branch MIPS

Fonte: `Lezione3-ISA3-2025.pdf`, slide 6, 13. Affidabilita: alta.

## Formula

Se `CA` e' l'indirizzo dell'istruzione branch:

```text
target = CA + 4 + offset * 4
```

Quindi:

```text
offset = (target - (CA + 4)) / 4
```

## Procedura

1. Trova l'indirizzo dell'istruzione branch.
2. Somma 4: quello e' il PC gia incrementato.
3. Trova l'indirizzo della label target.
4. Fai la differenza.
5. Dividi per 4.

## Esempio

```mips
80000: bne $s3, $s4, ELSE
80004: add $s0, $s1, $s2
80008: j EXIT
80012: ELSE: sub $s0, $s1, $s2
80016: EXIT
```

Calcolo:

```text
CA = 80000
CA + 4 = 80004
target = 80012
offset = (80012 - 80004) / 4 = 2
```

## Trappole

- Non usare `target - CA`.
- Usare `target - (CA + 4)`.
- Dividere per 4 perche l'offset e' in word.
- Il branch offset puo essere negativo nei loop all'indietro.

## Esempio - beq che salta 12 istruzioni

```mips
beq $12, $15, dodicidopo
```

Campi:

```text
op = 000100
rs = 01100
rt = 01111
offset = 0000000000001100
```

Binario:

```text
00010001100011110000000000001100
```

## Esempio - massimo salto in avanti

Massimo offset positivo in CA2 su 16 bit:

```text
0111111111111111
```

Moltiplicato per 4:

```text
00000000000000011111111111111100
```

Nota: controllare sempre se il PC del testo e' gia incrementato o se bisogna usare `CA + 4`.

