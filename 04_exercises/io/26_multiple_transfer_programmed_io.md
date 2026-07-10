# Esercizio - Trasferimento multiplo con controllo di programma

Fonte: `IOmemContrPr.pdf`.

## Domanda tipo

Spiega come trasferire molti dati con controllo di programma.

## Risposta

Si usano due cicli:

- ciclo interno: busy wait finche' la periferica non e' pronta;
- ciclo esterno: ripete il trasferimento per tutti i dati.

## Pseudocodice

```text
puntatore = inizio buffer
contatore = numero byte

while contatore > 0:
    while periferica non ready:
        attendi

    trasferisci *puntatore
    puntatore = puntatore + 1
    contatore = contatore - 1
```

## Costo

Il ciclo interno spreca CPU se la periferica e' lenta.

Il ciclo esterno aggiunge istruzioni per aggiornare puntatore e contatore.

## Nota dalla lezione 2025-2026

Se si trasferiscono piu' dati, per esempio:

```text
1 KB
```

si ha:

- un ciclo interno per il trasferimento di ogni byte;
- un ciclo esterno per il trasferimento di tutti i byte.
