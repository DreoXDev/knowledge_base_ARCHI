# MC - Estensione del segno

Fonte: `3 - NumeriConSegno.pdf`, slide 45-46.

## Quando usarla

Quando devi passare da $n$ bit a $m$ bit con $m>n$ preservando il valore in CA2.

## Procedura

1. Identifica il MSB.
2. Replica il MSB nei nuovi bit a sinistra.
3. Lascia invariati i bit originali.

## Errori tipici

- Estendere un negativo aggiungendo 0.
- Cambiare il valore numerico durante l'estensione.

## Esempio svolto

```text
+18 = 00010010
+18 su 16 bit = 00000000 00010010

-18 = 101110
-18 esteso = 1111 101110
```

## Domande chiuse probabili

- Come si estende il segno di un negativo?

## Domande aperte probabili

- Spiega perche l'estensione del segno preserva il valore.

## Collegamenti

[[../../02_notes/02_sistemi_numerici/07_overflow_e_rappresentabilita]]

