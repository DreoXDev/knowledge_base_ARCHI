# Periferiche e interfaccia

Fonte: `IOmemContrPr.pdf`.

## Cos'e' una periferica

Una periferica e' un componente generalmente elettromeccanico.

E' composta da:

- parte elettronica;
- spesso anche parte elettromeccanica.

Esempio: stampante a getto d'inchiostro.

La stampante ha:

- una parte elettronica che comunica con la CPU;
- una parte meccanica che muove testine, spruzza inchiostro, sposta carta, ecc.

## Interfaccia con la CPU

La CPU comunica con le periferiche tramite un'interfaccia costituita da registri della periferica.

La CPU specifica quale periferica e' coinvolta nel trasferimento tramite un indirizzo.

La parte di selezione della periferica si attiva solo nella periferica coinvolta.

## Struttura vista nelle slide

Una periferica contiene:

- parte elettromeccanica;
- parte elettronica;
- interfaccia;
- selezione.

La periferica si collega al sistema tramite:

- Data Bus;
- Address Bus;
- Control Bus.

## Selezione della periferica

La selezione attiva la periferica se sul bus indirizzi si presenta la combinazione di bit corrispondente al suo indirizzo.

In pratica:

```text
indirizzo sul bus = indirizzo periferica -> selezione attiva
indirizzo sul bus != indirizzo periferica -> selezione non attiva
```

## Periferiche nella lezione 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

Le periferiche sono dispositivi per l'I/O di informazioni.

Sono collegate alla CPU tramite:

- bus di sistema;
- interfacce.

Le interfacce sono standardizzate per la comunicazione.

Ogni interfaccia ha:

- componente hardware, per esempio controllore della periferica;
- componente software, per esempio driver.

Una interfaccia puo' essere descritta tramite i registri della periferica.

Contiene:

- registri di dati oppure buffer;
- registri di stato associati.
