# Method card - DMA

Fonte: `dispensaIO.pdf`.

## Definizione

DMA = Direct Memory Access.

## Configurazione CPU

La CPU configura:

- indirizzo;
- quantita;
- avvio.

## Trasferimento

Il controller o la periferica trasferisce direttamente da o verso memoria.

Alla fine viene inviato un interrupt.

## Pro

- CPU libera;
- banda massima;
- adatto a blocchi grandi;
- latenza minima secondo la dispensa.

## Contro

- hardware dedicato;
- serve coordinamento degli accessi alla memoria.

## QTSPIM

QTSPIM non supporta DMA.

## Quando usare DMA

DMA e' utile per sequenze di trasferimenti elementari, specialmente con periferiche critiche che richiedono trasferimenti veloci di grandi quantita di dati.

Per periferiche meno critiche puo' bastare l'I/O a interrupt.

## Passi

1. CPU predispone indirizzo e quantita.
2. CPU attiva il trasferimento.
3. Periferica trasferisce autonomamente dati da o verso memoria.
4. Periferica genera interrupt finale.

## Registri aggiuntivi

- registro indirizzo memoria;
- registro quantita dati.

## Contatore

```text
Cont = 0 -> fine trasferimento
Cont > 0 -> prossimo trasferimento elementare
```

## Formula mentale da esame

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

```text
DMA = periferica autonoma nell'accesso alla memoria
```

Servono:

- registro indirizzo memoria;
- registro quantita dati.

Alla fine:

```text
interrupt alla CPU per completamento
```
