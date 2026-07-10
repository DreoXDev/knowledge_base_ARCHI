# Codifica dei caratteri

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 31-45. Affidabilita: primaria.

## Idea generale

Anche caratteri e stringhe sono rappresentati tramite sequenze di bit. Serve uno standard di codifica per associare bit a simboli. Questo riprende il problema introdotto in `2 - SistemiNumerici.pdf`: la stessa sequenza di bit puo rappresentare dati diversi, a seconda dello standard usato.

## ASCII standard

ASCII standard rappresenta un carattere con 7 bit, per un totale di 128 simboli.

Contiene:

- 26 lettere maiuscole;
- 26 lettere minuscole;
- 10 cifre decimali;
- segni di interpunzione;
- caratteri di controllo.

Intervalli principali:

| Intervallo decimale | Contenuto |
|---:|---|
| 0-31 | caratteri di controllo |
| 32-47 | vari caratteri |
| 48-57 | cifre decimali |
| 58-64 | vari caratteri |
| 65-90 | lettere maiuscole |
| 91-96 | vari caratteri |
| 97-122 | lettere minuscole |
| 123-127 | vari caratteri |

## ASCII esteso

ASCII esteso usa 8 bit, quindi permette fino a:

$$
2^8 = 256
$$

combinazioni. Le estensioni variano in base alla zona geografica e al software. Le slide citano vari standard ISO-8859, per esempio Latin-1, Latin-2, Cyrillic, Arabic, Greek, Hebrew.

## Limite di ASCII

ASCII e' uno standard storico accettato dai computer, ma non rappresenta bene i caratteri internazionali di molte lingue. Per questo e' stato introdotto Unicode.

## Unicode

Unicode e' uno standard per la rappresentazione dei caratteri:

- e' evoluzione dello standard ASCII;
- codifica caratteri delle principali lingue del mondo;
- e' indipendente da lingua, sistema operativo e programma;
- inizialmente era su 16 bit, poi esteso a 24 e 32 bit;
- con 32 bit puo teoricamente codificare circa 4 miliardi di caratteri;
- e' in continua evoluzione.

Un carattere Unicode e' caratterizzato da un codice numerico, detto code point, spesso rappresentato con 8 cifre esadecimali.

Esempi dalle slide:

```text
fi -> 0000FB01
simbolo musicale greco antico -> 0001D235
```

## UTF-8

UTF-8 e' una codifica Unicode a lunghezza variabile:

- i primi 128 caratteri Unicode, equivalenti ad ASCII, sono codificati con il loro codice naturale;
- gli altri caratteri sono codificati con 2, 3 o 4 byte;
- e' richiesta dagli standard Web ed email come codifica da supportare;
- i programmi che trattano testi ASCII sono generalmente compatibili con UTF-8.

## Domanda chiusa probabile

Unicode e' dipendente dal sistema operativo?

Risposta: no. Unicode e' indipendente da lingua, sistema operativo e programma.

