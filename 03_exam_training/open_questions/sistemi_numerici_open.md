# Open questions - Sistemi numerici, numeri con segno

Fonte primaria: `3 - NumeriConSegno.pdf`, slide 25-52. Affidabilita: alta.

## OQ-SN2-001 - Spiegare la rappresentazione in Modulo e Segno

### Risposta attesa

In Modulo e Segno il bit piu significativo e' usato come bit di segno: 0 per positivi, 1 per negativi. I restanti $n-1$ bit rappresentano il modulo, cioe il valore assoluto. Con $n$ bit l'intervallo e' $[-(2^{n-1}-1), +(2^{n-1}-1)]$. Il difetto principale e' la doppia rappresentazione dello zero, per esempio con 4 bit `0000` e `1000`.

### Fonte

[[../../02_notes/02_sistemi_numerici/04_modulo_e_segno]]

## OQ-SN2-002 - Spiegare il Complemento a 2

### Risposta attesa

Il Complemento a 2 rappresenta interi positivi e negativi. I positivi restano invariati, mentre i negativi si ottengono complementando il modulo e sommando 1. Con $n$ bit l'intervallo e' $[-2^{n-1},2^{n-1}-1]$ e lo zero ha rappresentazione unica. Per esempio, $-7$ su 4 bit: `0111`, CA1 `1000`, +1 `1001`.

### Fonte

[[../../02_notes/02_sistemi_numerici/06_complemento_a_2]]

## OQ-SN2-003 - Come si riconosce overflow in CA2?

### Risposta attesa

In CA2 si sommano tutti i bit, compreso il bit di segno, e l'eventuale carry oltre il MSB viene scartato. Non c'e' overflow se gli operandi hanno segno discorde. C'e' overflow se gli operandi hanno segno concorde e il risultato ha segno opposto.

### Fonte

[[../../02_notes/02_sistemi_numerici/07_overflow_e_rappresentabilita]]

## OQ-SN2-004 - Differenza tra CA1 e CA2

### Risposta attesa

CA1 rappresenta un negativo complementando bit a bit il modulo. CA2 parte da CA1 e somma 1. CA1 ha due rappresentazioni dello zero, mentre CA2 ha zero unico. Gli intervalli differiscono: CA1 ha estremi simmetrici, CA2 ha un valore negativo in piu.

### Fonte

[[../../02_notes/02_sistemi_numerici/05_complemento_a_1]], [[../../02_notes/02_sistemi_numerici/06_complemento_a_2]]

## OQ-SN2-005 - Spiegare l'estensione del segno

### Risposta attesa

L'estensione del segno serve per passare da $n$ bit a $m$ bit mantenendo lo stesso valore. Si replica il MSB nei nuovi bit piu a sinistra. Per i positivi si aggiungono 0; per i negativi si aggiungono 1. In questo modo il valore numerico resta invariato.

### Fonte

[[../../02_notes/02_sistemi_numerici/07_overflow_e_rappresentabilita]]

## OQ-SN2-006 - Spiegare la rappresentazione in Eccesso 128

### Risposta attesa

In Eccesso 128 un valore $X$ e' rappresentato codificando $X+128$ su 8 bit. L'intervallo $[-128,127]$ viene mappato su $[0,255]$. Per esempio $+5$ diventa $133=1000\ 0101$, mentre $-3$ diventa $125=0111\ 1101$. In Eccesso 128 la convenzione del bit piu significativo e' opposta rispetto a CA2.

### Fonte

[[../../02_notes/02_sistemi_numerici/09_eccesso_128]]

