# Domanda — ASCII con simbolo variato

## Testo della domanda

> **Considerando solo simboli della codifica ASCII (7 bit) e volendo aggiungere al set per ciascun simbolo una sua versione variata, come potrei scegliere di codificare i nuovi simboli? Indicare poi come implementare con poche istruzioni assembly una funzione di conversione o un branch che riconosca il simbolo variato.**

## Risposta concisa

Si può usare un ottavo bit come flag: i caratteri ASCII base hanno bit alto 0, la variante ha bit alto 1 e conserva i sette bit ASCII. Per trasformare una base nella variante si pone a 1 il bit 7 con OR di 0x80; per togliere la variante si azzera quel bit con AND di 0x7F. Per verificare la variante si maschera con 0x80 e si effettua branch sul risultato.

## Fonti

- raw_assets/Mega/1 - Esami/[20-21] Foto Esami/ARCHI-Q-2021_27.jpeg
- 05_domande_aperte/codifica_caratteri.md

## Appendice

**Stato:** verificata da fotografia.
