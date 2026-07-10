# Overflow nella ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 21-22. Affidabilita: alta per il principio; figura OCR rumorosa.

## Idea

Nelle operazioni aritmetiche su numeri con segno in complemento a 2 puo' verificarsi overflow.

L'overflow indica che il risultato matematico non e' rappresentabile con il numero di bit disponibili.

## Collegamento con ALU

La ALU a 32 bit puo' produrre un segnale di overflow, specialmente per:

- addizione;
- sottrazione.

## Regola pratica CA2

Per l'addizione con segno:

- due positivi che danno negativo -> overflow;
- due negativi che danno positivo -> overflow.

Per la sottrazione:

```text
a - b = a + (-b)
```

quindi si ragiona sull'addizione in complemento a 2.

## Collegamento con SLT

Per SLT firmata, il confronto basato solo sul bit di segno della sottrazione puo' essere influenzato da overflow.

## Formula indicata dalla slide

La slide mostra il controllo per il caso di sottrazione:

```text
overflow = a' * b * output + a * b' * output'
```

dove `output` indica il bit di segno del risultato della sottrazione.

## TODO verifica figura

La figura della correzione `SLT + overflow` va verificata manualmente se serve riprodurre il circuito completo.

