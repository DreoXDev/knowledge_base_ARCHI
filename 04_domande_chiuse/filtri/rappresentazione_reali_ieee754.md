# Domande chiuse - Rappresentazione reali e IEEE 754

Fonte primaria: `4 - NumeriDecimaliECaratteri.pdf`, slide 2-30. Affidabilita: primaria.

## QRI-001

**Domanda:** In virgola fissa la posizione della virgola e':

A. esplicitamente salvata in ogni numero  
B. implicita e uguale per tutti i numeri  
C. variabile in base al valore  
D. scelta dall'esponente  

**Risposta corretta:** B  
**Spiegazione:** In fixed point la posizione della virgola e' implicita e fissata dalla convenzione.  
**Fonte:** slide 3

## QRI-002

**Domanda:** In unsigned fixed point, se `N` sono i bit totali e `I` i bit per la parte intera, quanti bit restano per la parte frazionaria?

A. `D = N + I`  
B. `D = I - N`  
C. `D = N - I`  
D. `D = N - (I + 1)`  

**Risposta corretta:** C  
**Spiegazione:** In unsigned non c'e' bit di segno.  
**Fonte:** slide 4-5

## QRI-003

**Domanda:** In signed fixed point, con `N` bit totali e `I` bit interi, quanti bit frazionari restano?

A. `D = N - I`  
B. `D = N - (I + 1)`  
C. `D = I + 1`  
D. `D = 2^I`  

**Risposta corretta:** B  
**Spiegazione:** Un bit e' usato per il segno.  
**Fonte:** slide 6-7

## QRI-004

**Domanda:** Quanto vale $101.01_2$ in decimale?

A. 5.25  
B. 5.5  
C. 4.25  
D. 6.25  

**Risposta corretta:** A  
**Spiegazione:** $4+1+2^{-2}=5.25$.  
**Fonte:** slide 9

## QRI-005

**Domanda:** Nella conversione da frazione decimale a binario, la parte frazionaria viene:

A. divisa per 2 ripetutamente  
B. moltiplicata per 2 ripetutamente  
C. convertita con eccesso 127  
D. ignorata  

**Risposta corretta:** B  
**Spiegazione:** A ogni moltiplicazione si prende la parte intera del risultato.  
**Fonte:** slide 10-11

## QRI-006

**Domanda:** Qual e' uno svantaggio della virgola fissa?

A. Non ha una posizione implicita della virgola  
B. Usa sempre esponente in eccesso 127  
C. E' rigida nella divisione dei bit tra parte intera e frazionaria  
D. Non puo rappresentare numeri positivi  

**Risposta corretta:** C  
**Spiegazione:** Il trade-off tra intervallo e precisione e' fissato a priori.  
**Fonte:** slide 12

## QRI-007

**Domanda:** In virgola mobile, piu bit per la mantissa significano:

A. maggiore accuratezza  
B. maggiore intervallo ma minore precisione sempre  
C. esponente in CA2  
D. segno piu lungo  

**Risposta corretta:** A  
**Spiegazione:** La mantissa contiene le cifre significative.  
**Fonte:** slide 15

## QRI-008

**Domanda:** In virgola mobile, piu bit per l'esponente significano:

A. maggiore accuratezza della mantissa  
B. maggiore intervallo rappresentabile  
C. meno valori rappresentabili  
D. assenza di approssimazione  

**Risposta corretta:** B  
**Spiegazione:** L'esponente sposta la scala del numero.  
**Fonte:** slide 15

## QRI-009

**Domanda:** In base 2, una mantissa normalizzata ha forma:

A. `0.xxx`  
B. `1.xxx`  
C. `2.xxx`  
D. `x.000`  

**Risposta corretta:** B  
**Spiegazione:** Nei normalizzati binari il primo bit significativo e' sempre 1.  
**Fonte:** slide 17, 21

## QRI-010

**Domanda:** In IEEE 754 single precision quanti bit sono usati per la mantissa memorizzata?

A. 8  
B. 11  
C. 23  
D. 52  

**Risposta corretta:** C  
**Spiegazione:** Single precision usa 1 bit segno, 8 esponente, 23 mantissa.  
**Fonte:** slide 20-21

## QRI-011

**Domanda:** In IEEE 754 single precision l'esponente e' rappresentato:

A. in CA2  
B. in modulo e segno  
C. in eccesso 127  
D. in eccesso 128  

**Risposta corretta:** C  
**Spiegazione:** L'esponente reale e' `E - 127`.  
**Fonte:** slide 24

## QRI-012

**Domanda:** Il bit nascosto in IEEE 754 rappresenta:

A. il bit di segno  
B. il primo 1 della mantissa normalizzata  
C. il bit meno significativo dell'esponente  
D. un bit di controllo per overflow  

**Risposta corretta:** B  
**Spiegazione:** Nei normalizzati binari la mantissa e' `1.xxx`, quindi il primo `1` non si memorizza.  
**Fonte:** slide 21, 25

## QRI-013

**Domanda:** Quanto vale l'esponente reale se `E = 10000001_2` in IEEE 754 single precision?

A. 1  
B. 2  
C. 127  
D. 129  

**Risposta corretta:** B  
**Spiegazione:** `10000001_2 = 129`, quindi `129 - 127 = 2`.  
**Fonte:** slide 26

## QRI-014

**Domanda:** Quale numero rappresenta `1 10000001 01000000000000000000000` in IEEE 754 single precision?

A. -5  
B. +5  
C. -1.25  
D. -2  

**Risposta corretta:** A  
**Spiegazione:** Segno negativo, esponente reale 2, mantissa 1.25: `-1.25 * 2^2 = -5`.  
**Fonte:** slide 26

## QRI-015

**Domanda:** Quale rappresentazione IEEE 754 single precision corrisponde a 8.5?

A. `0 10000010 00010000000000000000000`  
B. `1 10000010 00010000000000000000000`  
C. `0 01111111 00010000000000000000000`  
D. `0 10000001 01000000000000000000000`  

**Risposta corretta:** A  
**Spiegazione:** `8.5 = 1.0001 * 2^3`, segno 0, esponente 130.  
**Fonte:** slide 27

## QRI-016

**Domanda:** Perche IEEE 754 single precision non e' ideale per rappresentare interi grandi esatti?

A. Perche non rappresenta numeri negativi  
B. Perche usa solo 24 bit significativi per la precisione  
C. Perche usa sempre ASCII  
D. Perche l'esponente e' in CA2  

**Risposta corretta:** B  
**Spiegazione:** Dopo `2^24`, non tutti gli interi consecutivi sono rappresentabili.  
**Fonte:** slide 28-29

## QRI-017

**Domanda:** L'errore assoluto e':

A. $e_A=n-n'$  
B. $e_A=n/n'$  
C. $e_A=n'+n$  
D. $e_A=2^n-1$  

**Risposta corretta:** A  
**Spiegazione:** Le slide definiscono l'errore assoluto come differenza tra numero reale e rappresentato.  
**Fonte:** slide 30

