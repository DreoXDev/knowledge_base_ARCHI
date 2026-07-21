# Domanda — Ripristino dopo un'interruzione

## Testo della domanda

> **Si spieghi il significato della frase “al termine di un trasferimento ad interruzione di programma viene ripristinato lo stato della computazione interrotta”.**

## Risposta concisa

Significa che il gestore deve lasciare il programma interrotto nella stessa situazione in cui era prima dell'interrupt. All'ingresso si salvano l'indirizzo di ripresa e tutti i registri che il gestore modifica; prima del ritorno tali valori vengono ripristinati. L'istruzione di ritorno ricarica il PC salvato e ripristina lo stato di esecuzione, così il programma utente continua dall'istruzione corretta senza accorgersi dell'interruzione, salvo gli effetti esterni attesi.

## Fonti

- raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_20.jpeg
- raw_assets/Mega/1 - Esami/[21-22] Foto Esami/ARCHI-Q-2122_6.jpg

## Appendice

**Stato:** verificata da fotografie; variante identica.
