# Esercizio - Eccezioni vs interruzioni

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Testo

Classifica i seguenti eventi come eccezione o interruzione:

1. overflow aritmetico durante una `add`;
2. fine di una operazione di I/O;
3. istruzione non valida;
4. errore di accesso in memoria;
5. richiesta asincrona di una periferica.

## Soluzione

| Evento | Tipo | Perche' |
|---|---|---|
| Overflow aritmetico | Eccezione | nasce dall'esecuzione di una istruzione |
| Fine I/O | Interruzione | evento esterno e asincrono |
| Istruzione non valida | Eccezione | riconosciuta durante il decode |
| Errore di accesso memoria | Eccezione | causato da una istruzione load/store/fetch |
| Richiesta periferica | Interruzione | arriva dall'esterno del processore |

## Regola rapida

- interna e sincrona: eccezione;
- esterna e asincrona: interruzione.

