# Confronto tra numeri in MS e CA2

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizio 9. Affidabilita: esercitazione ufficiale verificata.

## In modulo e segno

- Se un numero e' positivo e l'altro negativo, il positivo e' maggiore.
- Se entrambi sono negativi, e' maggiore quello con modulo minore.
- Attenzione: lunghezze diverse vanno interpretate secondo la codifica dichiarata.

## In complemento a 2

- Se un numero e' positivo e l'altro negativo, il positivo e' maggiore.
- Se entrambi sono negativi, il confronto puo essere fatto convertendo a decimale.
- Con lunghezze diverse, prima estendere il segno.

Esempio:

```text
101_CA2 = -3
11101_CA2 = -3
```

Sono uguali perche `101` esteso a 5 bit diventa `11101`.

