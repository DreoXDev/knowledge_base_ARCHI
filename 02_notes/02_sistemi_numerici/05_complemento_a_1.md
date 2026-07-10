# Complemento a 1

Fonte: `3 - NumeriConSegno.pdf`, slide 28-30. Affidabilita: alta.

## Operazione di complemento

Il complemento associa a ogni bit il suo opposto:

```text
0 -> 1
1 -> 0
```

Esempio:

```text
complemento di 1001 = 0110
```

## Rappresentazione in CA1

Per rappresentare un numero positivo in CA1:

- si usa la normale rappresentazione binaria.

Per rappresentare un numero negativo in CA1:

- si rappresenta il modulo in binario;
- si complementano tutti i bit.

Esempio con 4 bit:

```text
+7 = 0111
-7 in CA1 = 1000
```

Esempio dalle slide:

```text
+3 = 0011
-3 in CA1 = 1100
```

## Problema dello zero

CA1 ha doppia rappresentazione dello zero:

```text
+0 = 0000 0000
-0 = 1111 1111
```

Per questo viene introdotto il [[06_complemento_a_2|Complemento a 2]].

## Errori tipici

- Applicare il complemento anche ai positivi.
- Dimenticare che CA1 ha due zeri.
- Confondere CA1 con CA2, che aggiunge 1 dopo il complemento.

