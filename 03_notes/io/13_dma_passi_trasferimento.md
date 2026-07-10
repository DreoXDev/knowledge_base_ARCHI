# DMA: passi del trasferimento

Fonte: `IO_DMA.pdf`.

## Passo 1 - Predisposizione

La CPU predispone il trasferimento.

Deve conoscere:

- luogo in memoria;
- quantita di dati da trasferire.

La CPU imposta i registri della periferica prima dell'inizio del trasferimento:

- registro indirizzo di memoria;
- registro quantita dati;
- eventuali bit di controllo.

## Passo 2 - Attivazione

La CPU fa partire il trasferimento.

Esempio:

```text
pone a 1 un bit nel registro stato/controllo della periferica
```

Questo bit e' diverso dagli altri bit gia' visti, come:

- ready;
- interrupt enable.

Dopo l'attivazione la CPU puo' fare altro.

La periferica aspetta il tempo tra un trasferimento elementare e il successivo.

## Passo 3 - Trasferimento elementare

Quando la periferica e' pronta:

1. accede alla memoria;
2. trasferisce il dato tramite il proprio registro dati;
3. aggiorna il puntatore alla memoria;
4. aggiorna il contatore dei dati trasferiti o restanti;
5. controlla se il trasferimento e' completo.

Regola:

```text
se Cont = 0 -> fine trasferimento
se Cont > 0 -> prossimo trasferimento elementare
```

## Passo 4 - Interruzione finale

Dopo l'attivazione, la CPU non sa a che punto e' il trasferimento.

Alla CPU interessa principalmente sapere quando il trasferimento e' terminato.

Il modo piu' efficace e' generare un interrupt finale quando:

```text
Cont = 0
```

In questo modo si evita di tornare a un controllo di programma con spreco di tempo CPU.

## Sintesi

```text
CPU configura -> CPU attiva -> periferica trasferisce autonomamente -> periferica interrompe a fine trasferimento
```

