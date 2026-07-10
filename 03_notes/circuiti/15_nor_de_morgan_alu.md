# Implementare NOR nella ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 13. Affidabilita: alta.

## Operazione NOR

```text
NOR(a,b) = NOT(a OR b)
```

## De Morgan

```text
NOT(a OR b) = NOT a AND NOT b
```

cioe':

```text
(a + b)' = a' * b'
```

e:

```text
NOT(a AND b) = NOT a OR NOT b
```

cioe':

```text
(a * b)' = a' + b'
```

## Nella ALU

Per implementare NOR, la ALU puo' usare segnali di inversione sugli ingressi:

```text
Ainvert
Binvert
```

Se si invertono `a` e `b` e poi si seleziona AND, si ottiene:

```text
a' * b' = NOT(a + b)
```

quindi NOR.

## Regola

NOR puo' essere ottenuto sfruttando:

- inverter sugli ingressi;
- proprieta' di De Morgan;
- multiplexer di selezione dell'operazione.

