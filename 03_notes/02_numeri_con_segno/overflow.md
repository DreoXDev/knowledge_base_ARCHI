# Overflow in CA2

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizio 18. Affidabilita: esercitazione ufficiale verificata.

## Somma

- Somma di due numeri con segno concorde: puo dare overflow.
- Somma di due numeri con segno discorde: non da overflow.

## Sottrazione

- Sottrazione tra numeri con segno concorde: non da overflow.
- Sottrazione tra numeri con segno discorde: puo dare overflow.

## Regola pratica sul segno

Nella somma:

- positivo + positivo = negativo -> overflow;
- negativo + negativo = positivo -> overflow.

