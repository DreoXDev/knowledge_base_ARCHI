# Registri di interfaccia delle periferiche

Fonte: `IOmemContrPr.pdf`.

## Due registri principali

Nella comunicazione tra CPU e periferica si identificano due registri di interfaccia:

1. registro di stato;
2. registro dati.

## Registro di stato

Il registro di stato rappresenta lo stato della periferica.

Viene letto dalla CPU.

Esempi di stato:

```text
ready
busy
```

## Registro dati

Il registro dati e' un registro di input o di output per la CPU.

Dipende dal tipo di periferica:

- periferica di ingresso, come tastiera;
- periferica di uscita, come stampante.

## Interfaccia

Questi due registri costituiscono l'interfaccia della periferica.

## Versione ufficiale 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

Il registro di stato rappresenta lo stato della periferica.

Viene letto dalla CPU.

Esempi:

- periferica pronta per ricevere dati;
- dati richiesti disponibili per il trasferimento.

Il registro dati della periferica rappresenta i dati di input o di output in base al tipo della periferica.
