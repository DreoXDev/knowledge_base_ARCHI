# Operazioni binarie pure

Fonte: `3 - NumeriConSegno.pdf`, slide 2-24. Affidabilita: alta.

## Somma binaria

Regole elementari:

```text
0 + 0 = 0
0 + 1 = 1
1 + 0 = 1
1 + 1 = 0 con riporto 1
1 + 1 + 1 = 1 con riporto 1
```

La somma e' definita su tre elementi: primo addendo, secondo addendo e riporto, cioe carry. Il carry e' una unita trasferita al bit di ordine superiore.

Esempio:

```text
010011 + 010001 = 100100
19 + 17 = 36
```

## Sottrazione binaria

Regole elementari:

```text
0 - 0 = 0
1 - 0 = 1
1 - 1 = 0
0 - 1 = 1 con prestito dal bit di ordine superiore
```

La sottrazione opera su minuendo, sottraendo e prestito, cioe borrow. Se devo sottrarre 1 da 0, chiedo in prestito una unita al bit di ordine superiore; quel prestito vale due unita della cifra di ordine inferiore.

Esempio:

```text
11101 - 01110 = 01111
29 - 14 = 15
```

## Caso non rappresentabile in binario puro

Con 6 bit:

```text
010101 + 110100
```

Il risultato richiede 7 bit, quindi non e' rappresentabile con soli 6 bit: si ha overflow.

Anche:

```text
010101 - 110100 = 21 - 52 = -31
```

non e' rappresentabile in binario puro, perche il binario puro rappresenta solo valori non negativi.

## Errori tipici

- Confondere binario puro e CA2.
- Pensare che una sottrazione con risultato negativo sia sempre rappresentabile in binario puro.
- Dimenticare il carry nella somma o il borrow nella sottrazione.

