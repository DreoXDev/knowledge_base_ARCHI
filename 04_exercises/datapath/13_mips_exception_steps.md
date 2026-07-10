# Esercizio - Passi di gestione eccezione MIPS

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Testo

Descrivi cosa fa il processore MIPS quando avviene una eccezione nel modello della lezione.

## Soluzione guidata

1. Rileva l'evento.
2. Determina la causa.
3. Scrive la causa in `Cause`.
4. Salva l'indirizzo dell'istruzione corrente in `EPC`.
5. Carica nel `PC` l'indirizzo dell'handler.

Nel datapath multi-ciclo della lezione:

```text
EPC <- PC - 4
PC <- 0x80000180
```

## Perche' `PC - 4`

Durante il fetch il `PC` viene incrementato a `PC+4`.

Quando l'eccezione viene gestita, per ottenere l'indirizzo dell'istruzione corrente si sottrae 4.

## Segnali da citare

- `EPCWrite`;
- `CauseWrite`;
- `IntCause`;
- `PCSource=11`.

