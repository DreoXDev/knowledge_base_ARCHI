# Eccezioni e interruzioni

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Eccezione

Un'eccezione e' un evento sincrono, generato all'interno del processore, provocato da un problema durante l'esecuzione di una istruzione.

Esempi tipici:

- overflow aritmetico;
- istruzione non valida;
- errore di accesso in memoria;
- page fault, cioe' pagina virtuale non caricata in memoria fisica.

L'eccezione e' sincrona rispetto al programma perche' e' collegata a una specifica istruzione.

## Interruzione

Una interruzione e' un evento asincrono, esterno al processore, spesso generato da un dispositivo di I/O.

Esempio tipico:

- completamento di una operazione di input/output richiesta dalla CPU.

L'interruzione non e' legata a una specifica istruzione del programma. Per questo viene gestita tra due istruzioni consecutive.

## Differenza operativa

| Aspetto | Eccezione | Interruzione |
|---|---|---|
| Origine | Interna al processore | Esterna al processore |
| Tempo | Sincrona | Asincrona |
| Collegamento | Istruzione corrente | Evento esterno |
| Esempio | Overflow, istruzione illegale | Fine I/O |
| Gestione | Handler di eccezione | Handler di interruzione |

## Ripresa del programma

Se l'evento e' risolvibile, il sistema operativo puo' ripristinare lo stato e far riprendere il programma.

Se non e' risolvibile, il programma viene terminato.
