# Domanda — Memoria virtuale, protezione e kernel

## Testo della domanda

> **Si spieghi il ruolo della tabella delle pagine, la distinzione tra indirizzi virtuali e fisici e la protezione in lettura/scrittura delle pagine.**
>
> **Perché il kernel usa stack separati e registri/contesti propri?**
>
> **Come si possono distinguere più gestori di eccezione?**

## Risposta concisa

La CPU genera indirizzi virtuali; la MMU usa la tabella delle pagine per tradurli in indirizzi fisici e per controllare bit di validità, permessi di lettura/scrittura/esecuzione e privilegi. La RAM fisica può essere maggiore o minore dello spazio virtuale di un processo: sono concetti distinti e la mappatura non è necessariamente continua.

Il kernel usa uno stack protetto e un contesto separato per non dipendere dallo stack utente, che può essere invalido o non affidabile durante un'eccezione. La causa dell'eccezione e, secondo l'architettura, vettori o tabelle di dispatch consentono al gestore comune di selezionare il sottogestore corretto.

## Fonti

- raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-2223_DomandeQuiz.pdf
- raw_assets/Mega/2 - Raccolta domande/ARCHI-RAC-1920_DomandeQuiz.pdf

## Appendice

**Stato:** verificata; contenuto di contesto architetturale generale.
