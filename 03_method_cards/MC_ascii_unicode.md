# MC - ASCII e Unicode

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 32-44.

## Quando usarla

Quando una domanda chiede come vengono rappresentati caratteri e stringhe.

## Procedura concettuale

1. Ricorda che un carattere viene associato a un numero.
2. Il numero viene rappresentato in bit.
3. Lo standard stabilisce la corrispondenza tra numero e simbolo.

## ASCII

- ASCII standard: 7 bit, 128 simboli.
- ASCII esteso: 8 bit, fino a 256 simboli.
- Limite: non copre bene i caratteri internazionali.

## Unicode

- Standard per rappresentare caratteri delle principali lingue del mondo.
- Indipendente da lingua, sistema operativo e programma.
- Code point spesso scritto con 8 cifre esadecimali.
- Puo essere codificato in formati compatti come UTF-8.

## UTF-8

- Lunghezza variabile: 1, 2, 3 o 4 byte.
- I primi 128 caratteri coincidono con ASCII.
- Molto usato in Web, email e sistemi di file.

## Errori tipici

- Dire che Unicode dipende dal sistema operativo.
- Confondere code point Unicode e codifica UTF-8.
- Pensare che ASCII standard usi 8 bit.

## Domande chiuse probabili

- Quanti simboli rappresenta ASCII standard?
- Unicode e' dipendente dal sistema operativo?
- Che rapporto c'e' tra ASCII e UTF-8?

## Domande aperte probabili

- Spiega la differenza tra ASCII e Unicode.

## Collegamenti

[[../02_teoria/codifica_caratteri]]

