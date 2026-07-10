# Method card - Identificazione periferica

Fonte: `IOinterruptSel.pdf`.

## Singola linea interrupt

Con una sola linea condivisa, la CPU sa solo che almeno una periferica ha richiesto interrupt.

Per identificare quale:

- controlla i registri di stato delle periferiche;
- cerca il bit di stato attivo.

## Problema

E' oneroso se le periferiche sono tante.

## Soluzione piu' efficiente

Vettorizzazione degli interrupt.

