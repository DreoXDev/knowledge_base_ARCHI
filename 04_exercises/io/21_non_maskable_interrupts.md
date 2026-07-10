# Esercizio - Interrupt non mascherabili

Fonte: `IOinterruptSel.pdf`.

## Domanda tipo

Cosa sono le interruzioni non mascherabili?

## Risposta

Sono interrupt che non possono essere disabilitati tramite mascheramento.

Servono per situazioni di emergenza.

## Esempio

Se manca improvvisamente l'alimentazione, puo' essere generata una interruzione non mascherabile.

Il gestore salva il salvabile nei pochi millisecondi prima che si esaurisca la carica residua nei condensatori dell'alimentazione.

