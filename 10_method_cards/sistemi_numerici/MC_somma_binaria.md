# MC - Somma binaria

Fonte: `3 - NumeriConSegno.pdf`, slide 2-8.

## Quando usarla

Quando devi sommare due numeri binari puri.

## Procedura

1. Allinea gli addendi a destra.
2. Somma bit di pari ordine.
3. Propaga il carry verso sinistra.
4. Controlla se il risultato richiede piu bit di quelli disponibili.

## Errori tipici

- Dimenticare il carry.
- Interpretare overflow unsigned come overflow CA2.

## Esempio svolto

```text
010011 + 010001 = 100100
19 + 17 = 36
```

## Domande chiuse probabili

- Cosa significa carry?
- Quando una somma binaria pura non e' rappresentabile?

## Domande aperte probabili

- Spiega come si esegue una somma binaria bit a bit.

## Collegamenti

[[../../02_notes/02_sistemi_numerici/02_operazioni_binarie]]

