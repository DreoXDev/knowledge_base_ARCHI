# BEQ e segnale Zero nella ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 23-24. Affidabilita: alta, con principio Zero normalizzato.

## Istruzione BEQ

```mips
beq rs, rt, label
```

La branch viene presa se:

```text
rs == rt
```

## Idea hardware

Per verificare se due valori sono uguali, la ALU puo' sottrarre:

```text
rs - rt
```

Se il risultato e' 0, allora:

```text
rs == rt
```

## Segnale Zero

La ALU produce un segnale `Zero` che vale 1 se tutti i bit del risultato sono 0.

Formula concettuale:

```text
Zero = NOT(Result0 OR Result1 OR ... OR Result31)
```

## Collegamento con BEQ

Per `beq`:

1. la ALU esegue una sottrazione;
2. se `Zero = 1`, i due registri sono uguali;
3. l'unita' di controllo puo' scegliere di prendere il branch.

## Collegamento con BNE

Per `bne`, il branch viene preso quando:

```text
Zero = 0
```

## TODO verifica figura

La figura finale del segnale `Zero` va verificata visivamente se serve riprodurre lo schema, perche' il testo OCR non mostra chiaramente la negazione finale.

