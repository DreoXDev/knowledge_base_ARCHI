# Esercizio - Memory Mapped I/O

Fonte: `dispensaIO.pdf`.

## Domanda tipo

Spiega cosa significa che una periferica e' mappata in memoria.

## Risposta

Significa che alcuni indirizzi dello spazio di indirizzamento non corrispondono a celle RAM, ma a registri della periferica.

La CPU puo' usare normali istruzioni load/store:

```mips
lw
sw
```

per leggere o scrivere quei registri.

## Registri

- registro di stato;
- registro dati.

## Nota QTSPIM

QTSPIM usa Memory Mapped I/O e non implementa la separazione tra indirizzi accessibili solo al sistema operativo e programmi utente.

