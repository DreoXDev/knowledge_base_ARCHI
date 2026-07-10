# Method card - Flusso interrupt

Fonte: `IOinterruptSel.pdf`.

## Sequenza

1. Periferica genera interrupt.
2. CPU passa alla routine interrupt.
3. Save stato.
4. Identifica periferica.
5. Gestisce periferica.
6. Restore stato.
7. Ritorno dall'interrupt.
8. Ripresa del programma.

## Punto chiave

Il passaggio alla routine e' automatico, non e' una normale istruzione di salto del programma utente.

## Ritorno

Le slide indicano l'istruzione di ritorno come:

```text
rfe
```

