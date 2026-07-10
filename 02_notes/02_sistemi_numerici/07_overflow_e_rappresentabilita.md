# Overflow e rappresentabilita nei numeri con segno

Fonte: `3 - NumeriConSegno.pdf`, slide 32, 38-46. Affidabilita: alta.

## Intervalli principali

Con $n$ bit:

| Codifica | Intervallo |
|---|---|
| Binario puro unsigned | $[0, 2^n-1]$ |
| Modulo e Segno | $[-(2^{n-1}-1), +(2^{n-1}-1)]$ |
| CA1 | $[-(2^{n-1}-1), +(2^{n-1}-1)]$ |
| CA2 | $[-2^{n-1}, +(2^{n-1}-1)]$ |

## Somma in CA2

Regole:

1. Si sommano tutti i bit, incluso il bit di segno.
2. Un eventuale carry oltre il MSB viene scartato.
3. Se gli operandi hanno segno concorde, si controlla overflow.

L'overflow non si presenta mai quando si sommano operandi di segno opposto.

L'overflow si presenta quando:

- positivo + positivo produce risultato negativo;
- negativo + negativo produce risultato positivo.

| Operando A | Operando B | Risultato | Overflow? |
|---|---|---|---|
| positivo | positivo | negativo | si |
| negativo | negativo | positivo | si |
| positivo | negativo | qualunque | no |
| negativo | positivo | qualunque | no |

## Sottrazione in CA2

La sottrazione si trasforma in somma:

$$
A - B = A + (-B)
$$

Procedura:

1. Rappresenta A e B con lo stesso numero di bit.
2. Calcola $-B$ applicando CA2 a B.
3. Somma $A + (-B)$.
4. Scarta eventuale carry oltre il MSB.
5. Verifica overflow con le regole della somma.

## Estensione del segno

Per passare da $n$ bit a $m$ bit con $m > n$, si replica il MSB negli $m-n$ bit piu a sinistra.

Esempi:

```text
+18 = 00010010
+18 su 16 bit = 00000000 00010010

-18 = 101110
-18 esteso = 1111 101110
```

Per numeri positivi si aggiungono 0 a sinistra. Per numeri negativi si aggiungono 1 a sinistra. L'estensione del segno preserva il valore numerico.

## Errori tipici

- Pensare che carry finale = overflow.
- Dimenticare di rappresentare gli operandi con lo stesso numero di bit.
- Estendere un negativo aggiungendo 0 invece di replicare 1.
- Confondere intervallo MS/CA1 con intervallo CA2.

