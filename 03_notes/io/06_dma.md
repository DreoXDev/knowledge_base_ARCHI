# DMA - Direct Memory Access

Fonte: `dispensaIO.pdf`.

## Definizione

DMA significa Direct Memory Access.

Permette alla periferica o al controller DMA di trasferire dati direttamente da o verso memoria senza far passare ogni dato dalla CPU.

Richiede hardware dedicato.

## Ruolo della CPU

La CPU configura il trasferimento:

- indirizzo di memoria da cui leggere o in cui scrivere;
- quantita di dati da trasferire;
- comando di avvio.

Poi puo' eseguire altro.

## Registri aggiuntivi

Oltre a registro di stato e registro dati, servono registri per:

- indirizzo di memoria;
- volume di dati da trasferire.

Anche questi registri sono generalmente mappati in memoria.

## Coordinamento con la memoria

Sia CPU sia periferica/controller DMA possono aver bisogno di accedere alla memoria.

Serve quindi un coordinamento degli accessi: questo rende gli accessi non immediati, ma evita che la CPU debba trasferire ogni dato istruzione per istruzione.

## Fine trasferimento

Alla fine del trasferimento, la periferica invia un interrupt alla CPU.

## Nota QTSPIM

QTSPIM non supporta DMA perche' non simula l'hardware necessario.

## Perche' si usa DMA

Fonte aggiuntiva: `IO_DMA.pdf`.

Il DMA permette di superare due limiti principali della gestione tramite interrupt:

- bassa banda passante;
- latenza eccessiva per trasferimenti frequenti o voluminosi.

Inoltre evita il busy wait della gestione a controllo di programma.

## Quando conviene

Il DMA e' utile quando bisogna eseguire sequenze di trasferimenti elementari.

Si usa generalmente per periferiche critiche, cioe' periferiche che richiedono trasferimenti veloci di grandi quantita di dati.

Per periferiche meno critiche puo' bastare la modalita a interrupt.

## Idea centrale

Con DMA si vuole rendere la periferica autonoma nell'accesso alla memoria.

La periferica gestisce i trasferimenti senza coinvolgere la CPU per ogni singolo dato.

La CPU viene liberata:

- dal busy wait;
- dall'esecuzione di istruzioni per ogni trasferimento elementare.

## Passi sintetici

```text
CPU configura -> CPU attiva -> periferica trasferisce -> interrupt finale
```

## Versione ufficiale 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

DMA significa Direct Memory Access.

E' usato quando si trasferiscono velocemente grandi quantita di dati.

Con DMA la periferica diventa autonoma nell'accesso alla memoria.

E' la periferica che gestisce i trasferimenti: la CPU non interviene nel trasferimento dei dati.

## Registri aggiuntivi ufficiali

Per usare DMA servono due registri in piu' per ogni periferica, oltre a:

- registro di stato;
- registro dati.

I due registri aggiuntivi sono:

1. registro che indica l'indirizzo di memoria da/dove trasferire i dati;
2. registro che indica la quantita dei dati da trasferire.

Anche questi registri aggiuntivi sono mappati in memoria.

## Fine trasferimento ufficiale

Alla fine del trasferimento, la periferica invia un interrupt alla CPU per segnalare il completamento.
