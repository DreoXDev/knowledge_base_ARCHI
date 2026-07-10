# Complemento a 2

Fonte: `3 - NumeriConSegno.pdf`, slide 31-37. Affidabilita: alta.

CA2 e' una rappresentazione ad alta priorita per l'esame.

## Definizione

Il Complemento a 2 rappresenta interi positivi e negativi:

- i numeri positivi restano invariati;
- i numeri negativi si ottengono facendo CA1 e poi sommando 1;
- lo zero ha una sola rappresentazione;
- i valori negativi hanno MSB = 1.

Con $n$ bit l'intervallo e':

$$
[-2^{n-1}, +(2^{n-1}-1)]
$$

Esempio con 16 bit:

$$
[-2^{15}, 2^{15}-1] = [-32768, 32767]
$$

## Metodo 1: complemento alla base

Per rappresentare $-X$ su $n$ bit:

$$
CA2(X) = 2^n - X
$$

Esempio: rappresentare $-7$ su 4 bit:

$$
2^4 - 7 = 16 - 7 = 9
$$

$$
9_{10}=1001_2
$$

Quindi:

```text
-7 in CA2 su 4 bit = 1001
```

## Metodo 2: CA1 + 1

```text
+7 su 4 bit = 0111
CA1 = 1000
CA1 + 1 = 1001
-7 in CA2 su 4 bit = 1001
```

## Attenzione: rappresentazione CA2 e operazione CA2

Rappresentazione in CA2 e operazione di CA2 non sono la stessa cosa.

- Rappresentazione: come sono organizzati i bit.
- Operazione di CA2: procedura per trasformare i bit.
- Per rappresentare un numero positivo in CA2 non si applica l'operazione di CA2.
- Per rappresentare un numero negativo in CA2 si applica l'operazione al modulo positivo.

## Conversione da CA2 a decimale

Dato un numero in CA2:

1. Guarda il MSB.
2. Se MSB = 0, il numero e' positivo: convertilo come binario puro.
3. Se MSB = 1, il numero e' negativo:
   - applica l'operazione di CA2 alla sequenza;
   - converti il risultato come binario puro;
   - aggiungi il segno meno.

Esempi verificati:

| CA2 su 4 bit | Valore |
|---|---:|
| 1001 | -7 |
| 1111 | -1 |
| 1000 | -8 |
| 0111 | +7 |

## Collegamenti

Vedi anche: [[07_overflow_e_rappresentabilita]], [[../../10_method_cards/sistemi_numerici/MC_convertire_CA2_a_decimale]], [[../../10_method_cards/sistemi_numerici/MC_overflow_CA2]]

## Errori tipici

- Applicare CA2 ai numeri positivi.
- Convertire un negativo CA2 come se fosse binario puro.
- Pensare che il carry finale sia sempre overflow.

