# SPIM Transmitter registers

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Transmitter Control register

Indirizzo:

```text
0xffff0008
```

## Bit 0 - ready bit

Caratteristiche:

- read-only;
- se vale 1, il Transmitter e' pronto ad accettare un nuovo carattere;
- se vale 0, il Transmitter sta ancora scrivendo il carattere precedente.

Interpretazione:

```text
Ready = 1 -> si puo' scrivere un nuovo carattere
Ready = 0 -> non scrivere, il dato verrebbe ignorato
```

## Bit 1 - interrupt enable bit

Caratteristiche:

- puo' essere letto e scritto;
- se vale 1, il terminale richiede un interrupt quando il Transmitter e' pronto, cioe' quando il ready bit vale 1.

## Transmitter Data register

Indirizzo:

```text
0xffff000c
```

Quando un valore e' scritto in questo registro:

- gli 8 bit meno significativi vengono trasmessi alla console come carattere ASCII;
- il ready bit del Transmitter Control viene messo a 0;
- dopo il tempo necessario per trasmettere il carattere, il ready bit torna a 1.

## Scrittura valida

Si puo' scrivere nel Transmitter Data solo quando:

```text
Transmitter Control ready bit = 1
```

Se il ready bit e' 0, i dati scritti nel Transmitter Data register sono ignorati.

## Regola da esame

Per stampare un carattere tramite Transmitter:

1. leggere `Transmitter Control`;
2. aspettare ready bit = 1;
3. scrivere il byte ASCII in `Transmitter Data`.

## Transmitter Control: primi due bit

Fonte aggiuntiva: `IOmemContrPr.pdf`.

Del Transmitter Control sono utilizzati solo i primi due bit:

| Bit | Nome | Significato |
|---:|---|---|
| 0 | Ready | indica se il Transmitter e' pronto |
| 1 | Interrupt Enable | abilita/disabilita interrupt del Transmitter |

Nel controllo di programma interessa soprattutto `Ready`; `Interrupt Enable` serve nella parte interrupt.

## Ready bit

```text
Ready = 1 -> Transmitter pronto a inviare il prossimo carattere
Ready = 0 -> Transmitter occupato a scrivere il carattere precedente
```

Il bit Ready e' a sola lettura.

Le scritture vengono ignorate.

## Transmitter Data: 8 bit ASCII

Il Transmitter Data utilizza solo i primi 8 bit.

In questi 8 bit il programma colloca il codice ASCII del carattere da stampare.

E' possibile stampare un carattere sulla console solo scrivendo nel Transmitter Data quando il bit Ready del Transmitter Control e' 1.

Se si scrive nel Transmitter Data quando Ready = 0:

```text
il carattere non viene visualizzato e va perso
```

La stampa del carattere richiede un'attesa del programma finche' il bit Ready non torna a 1.

