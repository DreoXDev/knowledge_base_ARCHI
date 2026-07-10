# Domande aperte - ALU

Fonte: `6 - Reti Combinatorie (2).pdf`. Affidabilita: alta.

## Spiega cos'e' la ALU

Punti:

- Arithmetic Logic Unit;
- parte del processore che svolge operazioni aritmetico-logiche;
- insieme di circuiti combinatori;
- operazioni aritmetiche: add, sub;
- operazioni logiche: and, or, nor;
- confronto: slt, beq/bne.

---

## Spiega come si costruisce una ALU a 1 bit

Punti:

- blocchi base: AND, OR, inverter, mux, full-adder;
- AND e OR calcolati in parallelo;
- full-adder calcola la somma;
- mux seleziona il risultato;
- `Operation` decide quale uscita usare.

---

## Spiega il full-adder

Punti:

- input: `a`, `b`, `CarryIn`;
- output: `Sum`, `CarryOut`;
- `CarryOut` vale 1 se almeno due ingressi valgono 1;
- formula `CarryOut = a*b + a*CarryIn + b*CarryIn`;
- `Sum = a XOR b XOR CarryIn`.

---

## Spiega come la ALU implementa la sottrazione

Punti:

- in CA2 `a - b = a + (b' + 1)`;
- si inverte `b`;
- si mette `CarryIn = 1`;
- si riusa lo stesso sommatore dell'addizione;
- `Bnegate` puo' unificare `Binvert` e `CarryIn`.

---

## Spiega ripple carry

Punti:

- ALU a 32 bit = 32 ALU a 1 bit;
- CarryOut di un bit va al CarryIn del successivo;
- semplice da implementare;
- possibile lentezza per propagazione del carry.

---

## Spiega come implementare NOR nella ALU

Punti:

- NOR = `NOT(a OR b)`;
- per De Morgan `NOT(a OR b) = NOT a AND NOT b`;
- invertendo `a` e `b` e selezionando AND si ottiene NOR;
- servono segnali `Ainvert` e `Binvert`.

---

## Spiega come la ALU implementa SLT

Punti:

- `slt rd, rs, rt`;
- produce 1 se `rs < rt`;
- si calcola `rs - rt`;
- se il risultato e' negativo, `rs < rt`;
- il bit 0 riceve il valore del confronto;
- gli altri bit vengono posti a 0;
- usare `Less`.

---

## Spiega come la ALU implementa BEQ

Punti:

- `beq rs, rt, label`;
- si calcola `rs - rt`;
- se il risultato e' zero, i registri sono uguali;
- la ALU produce segnale `Zero`;
- se `Zero = 1`, branch preso per BEQ;
- per BNE branch preso se `Zero = 0`.

