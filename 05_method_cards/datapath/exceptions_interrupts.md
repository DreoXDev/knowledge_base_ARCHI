# Method card - Eccezioni e interruzioni

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Come distinguerle

Chiediti da dove nasce l'evento.

| Domanda | Risposta | Tipo |
|---|---|---|
| Nasce dentro il processore? | si | eccezione |
| Nasce fuori dal processore? | si | interruzione |
| E' legato a una istruzione precisa? | si | eccezione |
| Puo' arrivare tra due istruzioni? | si | interruzione |

## Parole chiave

Eccezione:

- overflow;
- istruzione non valida;
- errore accesso memoria;
- pagina non presente.

Interruzione:

- I/O;
- periferica;
- evento esterno;
- asincrono.

## Risposta breve da esame

Una eccezione e' un evento sincrono interno, generato dall'esecuzione di una istruzione. Una interruzione e' un evento asincrono esterno, tipicamente generato da un dispositivo di I/O.

