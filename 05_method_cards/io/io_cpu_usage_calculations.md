# Method card - Calcoli uso CPU per I/O

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Programmed I/O

```text
cicli_utili = cicli_per_byte * numero_byte
tempo_periferica = numero_byte / velocita_periferica
cicli_totali = tempo_periferica * frequenza_clock
percentuale = cicli_utili / cicli_totali * 100
```

## Interrupt I/O

```text
interrupt_al_secondo = velocita / dimensione_blocco
cicli_interrupt = interrupt_al_secondo * cicli_per_interrupt
frazione_CPU = cicli_interrupt / frequenza_clock
```

## DMA

```text
cicli_per_DMA = cicli_setup + cicli_interrupt_finale
DMA_al_secondo = velocita / dimensione_blocco_DMA
cicli_CPU = DMA_al_secondo * cicli_per_DMA
frazione_CPU = cicli_CPU / frequenza_clock
```

## Rapporto DMA / Programmed I/O

```text
rapporto = tempo_CPU_DMA / tempo_CPU_programmed
```

## Risultati tipici dell'esercitazione

| Esercizio | Risultato |
|---|---|
| Programmed I/O tastiera | `0,00008%` |
| Interrupt I/O | `50%` |
| DMA | `0,3%` |
| Rapporto DMA / Programmed | `10^-11` |
| Floppy | `2%` |
| Hard disk | `80%` |

