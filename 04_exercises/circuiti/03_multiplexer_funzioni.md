# Esercizi - Multiplexer e funzioni

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 18-26.

## 2-to-1

```text
C = A*S' + B*S
```

## Variante slide

```text
Y = A*P + B*P'
```

## 4-to-1

```text
Y = A*P1'*P2' + B*P1'*P2 + C*P1*P2' + D*P1*P2
```

## Metodo

1. Individua i selettori.
2. Capisci quale ingresso passa per ogni valore del selettore.
3. Scrivi i termini AND.
4. Somma con OR.

## Esempi

```text
C = A*S' + B*S
S=0 -> C=A
S=1 -> C=B
```

```text
Y = A*P + B*P'
P=0 -> Y=B
P=1 -> Y=A
```

