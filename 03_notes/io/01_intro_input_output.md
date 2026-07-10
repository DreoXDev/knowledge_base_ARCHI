# Introduzione all'Input/Output

Fonte: `dispensaIO.pdf`.

## Definizione

L'Input/Output e' la capacita della CPU di interagire con periferiche esterne attraverso un canale di comunicazione.

## Perche' e' complesso

La comunicazione I/O deve coordinare entita molto diverse:

- CPU molto veloce;
- periferiche piu' lente;
- formati e modalita operative differenti;
- interfacce standard hardware;
- interfacce standard software.

## Problema da risolvere

Se si vuole trasferire un byte dalla periferica al processore, bisogna definire il meccanismo intermedio che permette la comunicazione tra le due entita.

La dispensa distingue due domande:

1. dove avviene la comunicazione?
2. come viene gestita la comunicazione?

## Idea chiave

Non esiste una tecnica perfetta per gestire l'I/O.

La soluzione migliore dipende da:

- quantita di dati;
- velocita della periferica;
- latenza accettabile;
- uso della CPU;
- disponibilita di hardware dedicato.

## Definizione ufficiale 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

L'I/O e' l'insieme di architetture e dispositivi per il trasferimento di informazioni da e verso l'elaboratore.

I dispositivi di I/O sono eterogenei per:

- velocita di trasferimento;
- latenze;
- sincronizzazione;
- modalita di interazione con l'uomo;
- modalita di interazione con la macchina.

Proprio perche' le periferiche sono eterogenee, servono tecniche diverse di gestione dell'I/O.
