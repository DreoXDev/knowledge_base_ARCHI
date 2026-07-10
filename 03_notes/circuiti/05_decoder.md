# Decoder

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 16-17. Affidabilita: alta.

## Definizione

Un decoder ha:

```text
n ingressi
2^n uscite
```

## Funzionamento

Gli ingressi sono interpretati come un numero unsigned.

Se il valore rappresenta `i`:

```text
Out_i = 1
tutte le altre uscite = 0
```

## Esempio 3-to-8

| A | B | C | Out attiva |
|---|---|---|---|
| 0 | 0 | 0 | Out_0 |
| 0 | 0 | 1 | Out_1 |
| 0 | 1 | 0 | Out_2 |
| 0 | 1 | 1 | Out_3 |
| 1 | 0 | 0 | Out_4 |
| 1 | 0 | 1 | Out_5 |
| 1 | 1 | 0 | Out_6 |
| 1 | 1 | 1 | Out_7 |

## Formula per minterm

```text
Out_0 = A' * B' * C'
Out_1 = A' * B' * C
Out_7 = A * B * C
```

## Trappola

Il decoder ha molte uscite e ne attiva una sola. Non va confuso con il multiplexer.

