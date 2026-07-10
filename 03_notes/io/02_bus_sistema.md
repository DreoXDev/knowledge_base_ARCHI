# Bus di sistema

Fonte: `dispensaIO.pdf`.

## Common bus

Il common bus e' il bus che collega:

- processore;
- memoria;
- periferiche.

Nel modello della dispensa, tutti i dispositivi condividono lo stesso canale.

## Componenti

### Data Bus

Bus bidirezionale che trasferisce dati e istruzioni da e verso i dispositivi.

### Control Bus

Bus bidirezionale che trasporta:

- tipo di operazione;
- segnali di controllo;
- segnali di sincronizzazione.

### Address Bus

Bus unidirezionale che trasporta gli indirizzi dei dati o delle istruzioni coinvolti nel trasferimento.

## Vantaggi

- basso costo;
- semplicita;
- flessibilita;
- periferiche diverse possono usare lo stesso canale.

## Svantaggi

- il bus e' condiviso;
- solo un dispositivo puo' usarlo alla volta;
- puo' diventare un collo di bottiglia;
- serve un protocollo per gestire l'accesso;
- senza protocollo possono esserci conflitti e perdita di dati.

## Modello accademico con unico bus

Fonte aggiuntiva: `IOmemContrPr.pdf`.

Nel modello didattico usato nel corso si considera un'architettura con un unico bus.

Questo bus viene usato sia per:

- accesso in memoria;
- comunicazione con le periferiche.

Il bus di sistema e' composto da:

- bus dati;
- bus di controllo;
- bus degli indirizzi.

## Nota sulle architetture reali

Le architetture reali possono differire da questo modello.

Spesso implementano gerarchie di bus o bus distinti.

Nel corso pero' si usa il modello semplificato con unico bus.

## Bus comune nella lezione 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

Esistono vari tipi di bus nei computer reali.

Nel corso si considera un bus comune, detto bus di sistema, che collega la CPU con:

- memoria;
- periferiche.

Il bus include:

- bus dati;
- bus di controllo;
- bus degli indirizzi.

### Bus dati

Linee per trasferire dati e istruzioni da e verso dispositivi.

### Bus di controllo

Trasporta informazioni per:

- definire le operazioni da compiere;
- sincronizzare i dispositivi.

### Bus degli indirizzi

La CPU trasmette indirizzi di memoria o di periferica che identificano i dati da leggere o scrivere.

## Vantaggi ufficiali

- elevata flessibilita;
- semplicita;
- basso costo.

## Svantaggio ufficiale

La gestione del canale condiviso e' complessa.
