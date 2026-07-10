# Method card - Conversione da decimale a base r

Fonte: `2 - SistemiNumerici.pdf`, slide 26-29. Affidabilita: alta.

## Quando usarla

Quando un numero in base 10 deve essere scritto in base $r$.

## Procedura

1. Dividi il numero per la base $r$.
2. Annota il resto.
3. Ripeti sul quoziente finche il quoziente diventa 0.
4. Leggi i resti dal basso verso l'alto.

## Esempi

### $12_{10}$ in base 2

```text
12 : 2 = 6 resto 0
6  : 2 = 3 resto 0
3  : 2 = 1 resto 1
1  : 2 = 0 resto 1
```

Risultato:

$$
12_{10}=1100_2
$$

### $120_{10}$ in base 8

```text
120 : 8 = 15 resto 0
15  : 8 = 1  resto 7
1   : 8 = 0  resto 1
```

Risultato:

$$
120_{10}=170_8
$$

### $1253_{10}$ in base 16

```text
1253 : 16 = 78 resto 5
78   : 16 = 4  resto 14 = E
4    : 16 = 0  resto 4
```

Risultato:

$$
1253_{10}=4E5_{16}
$$

## Errori tipici

- Leggere i resti dall'alto verso il basso.
- Non convertire i resti 10-15 nelle lettere A-F in base 16.
- Fermarsi quando il quoziente e' minore della base ma dimenticare di includerlo.

