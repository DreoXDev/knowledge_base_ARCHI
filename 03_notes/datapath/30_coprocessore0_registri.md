# Coprocessore 0 e registri per eccezioni

Fonte: `Lezione6-Eccezioni-2025.pdf`.

In MIPS i registri usati per la gestione di eccezioni e interruzioni appartengono al coprocessore 0, spesso indicato come `CP0`.

## Istruzioni di accesso

| Istruzione | Significato |
|---|---|
| `mfc0` | move from coprocessor 0 |
| `mtc0` | move to coprocessor 0 |

`mfc0` copia un valore da un registro del coprocessore 0 a un registro generale.

`mtc0` copia un valore da un registro generale a un registro del coprocessore 0.

## Registri principali

| Registro CP0 | Numero | Uso |
|---|---:|---|
| `BadVAddr` | 8 | indirizzo virtuale non valido o problematico |
| `Status` | 12 | stato del processore e maschere |
| `Cause` | 13 | causa dell'eccezione o interruzione |
| `EPC` | 14 | indirizzo dell'istruzione coinvolta |

## Uso tipico nell'handler

L'handler puo':

1. leggere `Cause` per capire il tipo di evento;
2. leggere `EPC` per sapere dove e' avvenuto;
3. leggere `BadVAddr` se l'evento riguarda un indirizzo di memoria;
4. usare `Status` per informazioni di stato e controllo.

