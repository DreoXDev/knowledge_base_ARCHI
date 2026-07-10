# Shift

Fonte: `3 - NumeriConSegno.pdf`, slide 47-49. Affidabilita: alta.

## Definizione

Lo shift sposta le cifre di un numero verso sinistra o verso destra.

- Left shift: equivale a moltiplicare per la base.
- Right shift: equivale a dividere per la base.
- In binario, la base e' 2.

Quindi:

```text
left shift binario ~= moltiplicazione per 2
right shift binario ~= divisione per 2
```

## Shift in Modulo e Segno

- Il bit di segno va preservato.
- Nello shift right si mantiene il segno e si scarta un bit.
- Nello shift left puo esserci overflow se viene scartato un bit significativo.

## Shift in CA2

- Nello shift right aritmetico si replica il segno.
- Nello shift left, se il nuovo MSB e' diverso dal precedente, c'e' overflow.
- Il bit scartato va considerato per capire se l'operazione resta rappresentabile.

## Esempi

```text
0010 << 1 = 0100   (+2 -> +4)
0100 >> 1 = 0010   (+4 -> +2)
1110 >> 1 = 1111   (-2 -> -1 in CA2, replicando il segno)
```

## Errori tipici

- Fare right shift aritmetico di un negativo inserendo 0 a sinistra.
- Ignorare l'overflow nello shift left.
- Confondere shift logico e shift aritmetico.

