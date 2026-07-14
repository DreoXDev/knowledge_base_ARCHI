# Domande aperte - Numeri reali e IEEE 754

Fonte primaria: `4 - NumeriDecimaliECaratteri.pdf`, slide 2-30. Affidabilita: primaria.

## QA-RI-001 - Differenza tra virgola fissa e virgola mobile

### Versione breve

La virgola fissa usa una posizione della virgola implicita e uguale per tutti i numeri. La virgola mobile usa mantissa ed esponente per spostare la virgola e rappresentare numeri molto grandi o molto piccoli.

### Versione da scritto/orale

In virgola fissa si decide a priori quanti bit assegnare alla parte intera e quanti alla parte frazionaria. Questo rende la rappresentazione semplice ma rigida. In virgola mobile, invece, il numero e' espresso come mantissa per una potenza della base: questo aumenta l'intervallo rappresentabile, ma puo introdurre errori di approssimazione.

### Collegamenti

[[../02_teoria/virgola_fissa]], [[../02_teoria/virgola_mobile]]

## QA-RI-002 - Formato IEEE 754 single precision

### Versione breve

IEEE 754 single precision usa 32 bit: 1 per il segno, 8 per l'esponente in eccesso 127 e 23 per la mantissa.

### Versione da scritto/orale

Un numero normalizzato single precision viene rappresentato con la formula $X=(-1)^S(1+0.M)2^{E-127}$. Il bit `S` indica il segno, `E` e' l'esponente memorizzato e `M` e' la parte frazionaria della mantissa. Il primo `1` della mantissa normalizzata non viene memorizzato ed e' detto bit nascosto.

### Collegamenti

[[../02_teoria/ieee_754]], [[../03_method_cards/MC_virgola_mobile_ieee754_decode]]

## QA-RI-003 - Mantissa, esponente e segno

### Versione breve

Il segno indica positivo o negativo, la mantissa contiene le cifre significative, l'esponente indica la scala del numero.

### Versione da scritto/orale

In virgola mobile un numero e' rappresentato come $X=(-1)^S \cdot M \cdot B^E$. Il segno `S` decide il verso del numero, la mantissa `M` determina le cifre significative e quindi l'accuratezza, mentre l'esponente `E` permette di rappresentare valori molto grandi o molto piccoli.

### Collegamenti

[[../02_teoria/virgola_mobile]]

## QA-RI-004 - Bit nascosto

### Versione breve

Il bit nascosto e' il primo `1` della mantissa normalizzata binaria, che non viene memorizzato perche e' sempre presente.

### Versione da scritto/orale

Nei numeri binari normalizzati la mantissa ha forma `1.xxx`. Poiche il primo bit e' sempre 1, IEEE 754 non lo salva esplicitamente e memorizza solo la parte dopo la virgola. Questo permette di ottenere un bit significativo in piu rispetto ai 23 bit memorizzati.

### Collegamenti

[[../02_teoria/ieee_754#Bit nascosto]]

## QA-RI-005 - Perche la virgola mobile introduce errori di approssimazione?

### Versione breve

Perche usa un numero limitato di cifre significative; alcuni numeri reali o frazioni non possono essere rappresentati esattamente.

### Versione da scritto/orale

Un numero reale puo richiedere infinite cifre per essere rappresentato in binario. La virgola mobile memorizza solo una mantissa di lunghezza finita, quindi rappresenta un valore razionale approssimato $n'$. La differenza tra il valore reale $n$ e quello rappresentato genera errore assoluto e relativo.

### Collegamenti

[[../02_teoria/ieee_754#Errore assoluto ed errore relativo]]

## QA-RI-006 - Perche IEEE 754 non e' ideale per interi grandi?

### Versione breve

Perche single precision ha solo 24 bit significativi, quindi oltre $2^{24}$ non rappresenta tutti gli interi consecutivi.

### Versione da scritto/orale

IEEE 754 single precision usa 32 bit, ma non tutti sono dedicati alla precisione: 1 bit e' per il segno, 8 per l'esponente e 23 per la mantissa. Con il bit nascosto si hanno 24 bit significativi. Gli interi consecutivi sono quindi rappresentabili esattamente solo fino a $2^{24}-1$. Per rappresentare interi grandi esatti conviene CA2, che con 32 bit copre esattamente $[-2^{31},2^{31}-1]$.

### Collegamenti

[[../02_teoria/ieee_754#Perdita di precisione]]

## QA-RI-007 - Decodificare un numero IEEE 754 a 32 bit

### Versione breve

Si separano segno, esponente e mantissa; si calcola `e = E - 127`; poi si applica $X=(-1)^S(1.M)2^e$.

### Versione da scritto/orale

Dato un numero IEEE 754 single precision, il primo bit e' il segno, gli 8 successivi sono l'esponente e gli ultimi 23 sono la mantissa. L'esponente va convertito in decimale e corretto sottraendo 127. La mantissa si ricostruisce aggiungendo il bit nascosto `1.` davanti ai bit memorizzati.

### Collegamenti

[[../03_method_cards/MC_virgola_mobile_ieee754_decode]]

