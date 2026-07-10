# Esercizio - Display a 7 segmenti

Fonte: `Esercitazione5_RetiCombinatorie.pdf`, esercizio 7. Affidabilita: alta.

## Traccia

Disegnare un circuito che, dato un input binario:

- se `input = 1`, accende solo i segmenti verticali;
- se `input = 0`, accende solo i segmenti orizzontali.

Il display ha 8 input:

```text
a, b, c, d, e, f, g, h
```

dove `h` e' il punto.

## Segmenti

Dalla figura dell'esercitazione:

- orizzontali: `a`, `d`, `g`;
- verticali: `b`, `c`, `e`, `f`;
- punto: `h`.

## Tabella di verita

| input | a | b | c | d | e | f | g | h |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |

## Funzioni

```text
a = d = g = not(input)
b = c = e = f = input
h = 0
```

## Circuito

Il circuito richiede:

- una porta NOT sull'input;
- collegamento diretto dell'input ai segmenti verticali;
- collegamento di `not(input)` ai segmenti orizzontali;
- `h` non collegato oppure fissato a 0.

## Regola da ricordare

Prima di disegnare il circuito, costruire la tabella di verita.
