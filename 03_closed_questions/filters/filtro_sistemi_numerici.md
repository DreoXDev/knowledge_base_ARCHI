# Filtro - Sistemi numerici

Fonte primaria: `2 - SistemiNumerici.pdf`, slide 2-38. Affidabilita: alta.

## QSN-001

**Domanda:** Con $k$ bit quante configurazioni diverse si possono rappresentare?

A. $k$  
B. $2k$  
C. $2^k$  
D. $k^2$  

**Risposta corretta:** C

**Spiegazione:** Ogni bit ha 2 valori possibili; con $k$ bit le configurazioni sono $2^k$.

**Fonte:** `2 - SistemiNumerici.pdf`, slide 5  
**Tema:** bit/configurazioni

## QSN-002

**Domanda:** Quanto vale un byte?

A. 4 bit  
B. 8 bit  
C. 16 bit  
D. 32 bit  

**Risposta corretta:** B

**Spiegazione:** Un byte e' una sequenza di 8 bit.

**Fonte:** slide 4  
**Tema:** unita informative

## QSN-003

**Domanda:** Quanto vale una word nelle slide del corso?

A. 8 bit  
B. 16 bit  
C. 32 bit  
D. 64 bit  

**Risposta corretta:** C

**Spiegazione:** La slide indica word = 32 bit.

**Fonte:** slide 4  
**Tema:** unita informative

## QSN-004

**Domanda:** Qual e' la dimensione di una halfword?

A. 4 bit  
B. 8 bit  
C. 16 bit  
D. 64 bit  

**Risposta corretta:** C

**Spiegazione:** Una halfword contiene 16 bit.

**Fonte:** slide 4  
**Tema:** unita informative

## QSN-005

**Domanda:** Qual e' la dimensione di una doubleword?

A. 16 bit  
B. 32 bit  
C. 64 bit  
D. 128 bit  

**Risposta corretta:** C

**Spiegazione:** Una doubleword contiene 64 bit.

**Fonte:** slide 4  
**Tema:** unita informative

## QSN-006

**Domanda:** Perche i calcolatori usano naturalmente il sistema binario?

A. Perche il binario usa piu cifre del decimale  
B. Perche e' piu semplice distinguere due stati elettrici  
C. Perche il decimale non permette somme  
D. Perche il binario non richiede codifiche  

**Risposta corretta:** B

**Spiegazione:** Due stati fisici, come corrente presente/assente, sono piu semplici da distinguere.

**Fonte:** slide 2  
**Tema:** introduzione

## QSN-007

**Domanda:** Una stessa sequenza di bit puo rappresentare dati diversi?

A. No, rappresenta sempre un intero  
B. No, rappresenta sempre testo  
C. Si, il significato dipende dallo standard di codifica  
D. Si, ma solo se ha 8 bit  

**Risposta corretta:** C

**Spiegazione:** Numeri, stringhe, caratteri e booleani richiedono regole di interpretazione.

**Fonte:** slide 3  
**Tema:** codifica

## QSN-008

**Domanda:** In un sistema posizionale, da cosa dipende il valore di una cifra?

A. Solo dalla cifra  
B. Solo dalla base 10  
C. Dalla cifra e dalla posizione occupata  
D. Dal numero di bit della memoria  

**Risposta corretta:** C

**Spiegazione:** Il peso della cifra dipende dalla posizione.

**Fonte:** slide 7  
**Tema:** sistemi posizionali

## QSN-009

**Domanda:** Quale tra questi e' un esempio di sistema non posizionale?

A. Binario  
B. Decimale  
C. Romano  
D. Esadecimale  

**Risposta corretta:** C

**Spiegazione:** Nel sistema romano `X` vale 10 indipendentemente dalla posizione.

**Fonte:** slide 8  
**Tema:** sistemi numerici

## QSN-010

**Domanda:** Nella formula dei sistemi posizionali, cosa indica $r$?

A. La cifra piu significativa  
B. La base o radice  
C. Il numero di bit  
D. Il resto della divisione  

**Risposta corretta:** B

**Spiegazione:** $r$ e' la base del sistema numerico.

**Fonte:** slide 9  
**Tema:** formula posizionale

## QSN-011

**Domanda:** Se una base non e' specificata, quale base si assume nelle slide?

A. Base 2  
B. Base 8  
C. Base 10  
D. Base 16  

**Risposta corretta:** C

**Spiegazione:** I valori senza base esplicita sono considerati decimali.

**Fonte:** slide 10  
**Tema:** notazione

## QSN-012

**Domanda:** Quali cifre sono ammesse in base 2?

A. 0 e 1  
B. 0, 1, 2  
C. 0 fino a 7  
D. 0 fino a F  

**Risposta corretta:** A

**Spiegazione:** Il sistema binario ha base 2 e cifre 0, 1.

**Fonte:** slide 12  
**Tema:** sistema binario

## QSN-013

**Domanda:** Con $n$ bit unsigned, qual e' il massimo valore rappresentabile?

A. $2^n$  
B. $2^n - 1$  
C. $n^2$  
D. $n-1$  

**Risposta corretta:** B

**Spiegazione:** L'intervallo unsigned e' $[0,2^n-1]$.

**Fonte:** slide 12, 37  
**Tema:** rappresentabilita

## QSN-014

**Domanda:** Quanto vale $101_2$ in decimale?

A. 3  
B. 4  
C. 5  
D. 6  

**Risposta corretta:** C

**Spiegazione:** $1\cdot2^2+0\cdot2^1+1\cdot2^0=5$.

**Fonte:** slide 13  
**Tema:** conversione

## QSN-015

**Domanda:** In un byte, che cosa indica MSB?

A. Il bit piu a destra  
B. Il bit piu a sinistra  
C. Il byte centrale  
D. Il bit meno significativo  

**Risposta corretta:** B

**Spiegazione:** MSB significa Most Significant Bit, bit piu a sinistra.

**Fonte:** slide 14  
**Tema:** MSB/LSB

## QSN-016

**Domanda:** In un byte, che cosa indica LSB?

A. Il bit piu a sinistra  
B. Il bit piu a destra  
C. La base del sistema  
D. Il bit di overflow  

**Risposta corretta:** B

**Spiegazione:** LSB significa Least Significant Bit, bit piu a destra.

**Fonte:** slide 14  
**Tema:** MSB/LSB

## QSN-017

**Domanda:** Quali cifre sono ammesse in base 8?

A. 0 e 1  
B. 0 fino a 7  
C. 0 fino a 8  
D. 0 fino a F  

**Risposta corretta:** B

**Spiegazione:** In base 8 le cifre sono $0,1,\ldots,7$.

**Fonte:** slide 15  
**Tema:** sistema ottale

## QSN-018

**Domanda:** Quanto vale $127_8$ in decimale?

A. 77  
B. 87  
C. 97  
D. 127  

**Risposta corretta:** B

**Spiegazione:** $1\cdot8^2+2\cdot8+7=64+16+7=87$.

**Fonte:** slide 15  
**Tema:** conversione

## QSN-019

**Domanda:** In esadecimale, quanto vale la cifra `E` in decimale?

A. 11  
B. 12  
C. 13  
D. 14  

**Risposta corretta:** D

**Spiegazione:** In base 16: A=10, B=11, C=12, D=13, E=14, F=15.

**Fonte:** slide 16-17  
**Tema:** esadecimale

## QSN-020

**Domanda:** Quale notazione puo indicare un numero esadecimale?

A. Prefisso `0x`  
B. Suffisso `b10`  
C. Prefisso `8x`  
D. Solo pedice 2  

**Risposta corretta:** A

**Spiegazione:** Le slide indicano pedice 16, pedice H o prefisso `0x`.

**Fonte:** slide 16  
**Tema:** notazione hex

## QSN-021

**Domanda:** Per convertire da binario a esadecimale, come si raggruppano i bit?

A. Gruppi da 2 da sinistra  
B. Gruppi da 3 da destra  
C. Gruppi da 4 dai bit meno significativi  
D. Gruppi da 8 sempre senza padding  

**Risposta corretta:** C

**Spiegazione:** Ogni cifra hex corrisponde a 4 bit.

**Fonte:** slide 19, 30-31  
**Tema:** conversione bin-hex

## QSN-022

**Domanda:** Quanto vale $0111\ 1111\ 0001\ 1010_2$ in esadecimale?

A. 7F1A  
B. 7E1A  
C. F71A  
D. 1A7F  

**Risposta corretta:** A

**Spiegazione:** I gruppi sono 0111=7, 1111=F, 0001=1, 1010=A.

**Fonte:** slide 31  
**Tema:** conversione bin-hex

## QSN-023

**Domanda:** Per convertire da base 10 a base $r$, in quale ordine si leggono i resti?

A. Dal primo all'ultimo  
B. Dal basso verso l'alto  
C. Solo i resti pari  
D. Non si leggono i resti  

**Risposta corretta:** B

**Spiegazione:** Dopo le divisioni successive, i resti si leggono dall'ultimo al primo.

**Fonte:** slide 26  
**Tema:** conversione decimale-base r

## QSN-024

**Domanda:** Quanto vale $1253_{10}$ in base 16?

A. 4E5  
B. 5E4  
C. 4F5  
D. E45  

**Risposta corretta:** A

**Spiegazione:** I resti delle divisioni per 16 sono 5, E, 4; letti dal basso danno 4E5.

**Fonte:** slide 29  
**Tema:** conversione dec-hex

## QSN-025

**Domanda:** Quanto vale $AB2_{16}$ in binario?

A. 1010 1110 0010  
B. 1010 1011 0010  
C. 1011 1010 0010  
D. 1010 1011 0011  

**Risposta corretta:** B

**Spiegazione:** A=1010, B=1011, 2=0010.

**Fonte:** slide 33  
**Tema:** conversione hex-bin

## QSN-026

**Domanda:** Quanto vale $516_8$ in binario?

A. 101001110  
B. 101001111  
C. 101110001  
D. 001101110  

**Risposta corretta:** A

**Spiegazione:** 5=101, 1=001, 6=110.

**Fonte:** slide 34  
**Tema:** conversione oct-bin

## QSN-027

**Domanda:** Quanto vale $101011_2$ in ottale?

A. 43  
B. 53  
C. 63  
D. 25  

**Risposta corretta:** B

**Spiegazione:** $101011_2 = 101\ 011_2 = 53_8$.

**Fonte:** slide 35  
**Tema:** esercizio conversione

## QSN-028

**Domanda:** Quanto vale $742_8$ in esadecimale?

A. 1E2  
B. 2E1  
C. F12  
D. 1F2  

**Risposta corretta:** A

**Spiegazione:** $742_8=111100010_2=0001\ 1110\ 0010_2=1E2_{16}$.

**Fonte:** slide 35  
**Tema:** esercizio conversione

## QSN-029

**Domanda:** Quando si verifica overflow?

A. Quando una base e' maggiore di 10  
B. Quando il risultato non e' rappresentabile con le cifre disponibili  
C. Quando un numero e' scritto in esadecimale  
D. Quando si usa il bit meno significativo  

**Risposta corretta:** B

**Spiegazione:** L'overflow e' legato al limite del numero di cifre o bit disponibili.

**Fonte:** slide 36  
**Tema:** overflow

## QSN-030

**Domanda:** Con 6 bit unsigned, qual e' il massimo valore rappresentabile?

A. 31  
B. 32  
C. 63  
D. 64  

**Risposta corretta:** C

**Spiegazione:** $2^6-1=64-1=63$.

**Fonte:** slide 37  
**Tema:** rappresentabilita

## QSN-031

**Domanda:** Nel contesto binario delle slide, quanto vale Kilo?

A. $10^3=1000$  
B. $2^{10}=1024$  
C. $2^8=256$  
D. $10^2=100$  

**Risposta corretta:** B

**Spiegazione:** Nel contesto binario Kilo indica $2^{10}$.

**Fonte:** slide 38  
**Tema:** prefissi binari

## QSN-032

**Domanda:** Nel contesto binario delle slide, quanto vale Giga?

A. $2^{10}$  
B. $2^{20}$  
C. $2^{30}$  
D. $10^9$ sempre  

**Risposta corretta:** C

**Spiegazione:** La slide indica Giga = $2^{30}=1073741824$.

**Fonte:** slide 38  
**Tema:** prefissi binari

