# Candidate questions - Sistemi numerici, numeri con segno

Fonte primaria: `3 - NumeriConSegno.pdf`, slide 2-52. Affidabilita: alta.

## CQ-SN2-001

**Domanda:** Con $n$ bit in binario puro quale intervallo unsigned posso rappresentare?

A. $[-2^{n-1},2^{n-1}-1]$  
B. $[0,2^n-1]$  
C. $[-(2^{n-1}-1),+(2^{n-1}-1)]$  
D. $[1,2^n]$  

**Risposta corretta:** B  
**Spiegazione:** Il binario puro non rappresenta negativi.  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/02_operazioni_binarie]]  
**Trick:** Non confondere con CA2.

## CQ-SN2-002

**Domanda:** Con $n$ bit in Modulo e Segno quale intervallo posso rappresentare?

A. $[0,2^n-1]$  
B. $[-2^{n-1},2^{n-1}-1]$  
C. $[-(2^{n-1}-1),+(2^{n-1}-1)]$  
D. $[-2^n,2^n-1]$  

**Risposta corretta:** C  
**Spiegazione:** Un bit e' usato per il segno e $n-1$ per il modulo.  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/04_modulo_e_segno]]  
**Trick:** MS ha doppio zero.

## CQ-SN2-003

**Domanda:** Con $n$ bit in CA2 quale intervallo posso rappresentare?

A. $[-2^{n-1},+(2^{n-1}-1)]$  
B. $[-(2^{n-1}-1),+(2^{n-1}-1)]$  
C. $[0,2^n-1]$  
D. $[-2^n,+2^n]$  

**Risposta corretta:** A  
**Spiegazione:** CA2 ha un valore negativo in piu rispetto ai positivi.  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/06_complemento_a_2]]  
**Trick:** Il massimo positivo e' $2^{n-1}-1$.

## CQ-SN2-004

**Domanda:** In Modulo e Segno esistono due rappresentazioni dello zero?

A. Si  
B. No  
C. Solo con 8 bit  
D. Solo nei negativi CA2  

**Risposta corretta:** A  
**Spiegazione:** Esistono +0 e -0.  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/04_modulo_e_segno]]  
**Trick:** CA2 invece ha zero unico.

## CQ-SN2-005

**Domanda:** In CA1 esistono due rappresentazioni dello zero?

A. No  
B. Si  
C. Solo se il numero e' positivo  
D. Solo in Eccesso 128  

**Risposta corretta:** B  
**Spiegazione:** +0 = 0000... e -0 = 1111...  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/05_complemento_a_1]]  
**Trick:** CA1 non aggiunge 1.

## CQ-SN2-006

**Domanda:** In CA2 esistono due rappresentazioni dello zero?

A. Si  
B. No  
C. Dipende dal numero di bit  
D. Solo con 4 bit  

**Risposta corretta:** B  
**Spiegazione:** CA2 elimina il doppio zero di CA1.  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/06_complemento_a_2]]  
**Trick:** Zero unico e intervallo asimmetrico sono collegati.

## CQ-SN2-007

**Domanda:** Come si rappresenta $-7$ in CA2 su 4 bit?

A. 0111  
B. 1000  
C. 1001  
D. 1110  

**Risposta corretta:** C  
**Spiegazione:** +7 = 0111, CA1 = 1000, +1 = 1001.  
**Riferimento:** [[../../10_method_cards/sistemi_numerici/MC_rappresentare_numero_in_CA2]]  
**Trick:** 1000 e' -8 su 4 bit.

## CQ-SN2-008

**Domanda:** Quanto vale `1001` in CA2 su 4 bit?

A. +9  
B. -7  
C. -1  
D. +1  

**Risposta corretta:** B  
**Spiegazione:** MSB=1, CA2(1001)=0111=7, quindi -7.  
**Riferimento:** [[../../10_method_cards/sistemi_numerici/MC_convertire_CA2_a_decimale]]  
**Trick:** Non leggerlo come unsigned.

## CQ-SN2-009

**Domanda:** Quando c'e' overflow nella somma in CA2?

A. Sempre quando c'e' carry finale  
B. Mai con operandi concordi  
C. Con segni concordi in input e segno discorde in output  
D. Sempre con segni discordi  

**Risposta corretta:** C  
**Spiegazione:** Il carry finale si scarta; conta il segno.  
**Riferimento:** [[../../10_method_cards/sistemi_numerici/MC_overflow_CA2]]  
**Trick:** Carry finale non equivale sempre a overflow.

## CQ-SN2-010

**Domanda:** Cosa si fa del carry oltre il bit di segno in CA2?

A. Si scarta  
B. Si conserva come nuovo MSB sempre  
C. Indica sempre overflow  
D. Si sottrae dal risultato  

**Risposta corretta:** A  
**Spiegazione:** In CA2 il carry oltre MSB viene scartato.  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/07_overflow_e_rappresentabilita]]  
**Trick:** Overflow si controlla sui segni.

## CQ-SN2-011

**Domanda:** Come si estende il segno di un numero negativo?

A. Aggiungendo sempre 0 a sinistra  
B. Replicando il MSB a sinistra  
C. Complementando tutti i bit  
D. Sommando 1  

**Risposta corretta:** B  
**Spiegazione:** Per un negativo in CA2 il MSB e' 1, quindi si aggiungono 1.  
**Riferimento:** [[../../10_method_cards/sistemi_numerici/MC_estensione_del_segno]]  
**Trick:** Estensione del segno non e' CA2.

## CQ-SN2-012

**Domanda:** In Eccesso 128, come si rappresenta $X=-3$?

A. 1111 1101  
B. 0111 1101  
C. 1000 0011  
D. 0000 0011  

**Risposta corretta:** B  
**Spiegazione:** $-3+128=125=0111\ 1101_2$.  
**Riferimento:** [[../../10_method_cards/sistemi_numerici/MC_eccesso_128]]  
**Trick:** 1111 1101 e' -3 in CA2, non in Eccesso 128.

## CQ-SN2-013

**Domanda:** In Eccesso 128 quale intervallo viene mappato su $[0,255]$?

A. $[0,255]$  
B. $[-127,128]$  
C. $[-128,127]$  
D. $[-255,0]$  

**Risposta corretta:** C  
**Spiegazione:** Con 8 bit l'eccesso e' 128.  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/09_eccesso_128]]  
**Trick:** L'intervallo e' asimmetrico come CA2.

## CQ-SN2-014

**Domanda:** Qual e' la differenza tra rappresentazione CA2 e operazione CA2?

A. Nessuna  
B. La rappresentazione e' il formato dei bit, l'operazione e' la trasformazione dei bit  
C. L'operazione vale solo per i positivi  
D. La rappresentazione esiste solo in Eccesso 128  

**Risposta corretta:** B  
**Spiegazione:** La slide 36 distingue organizzazione dei bit e procedura di trasformazione.  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/06_complemento_a_2]]  
**Trick:** Non applicare CA2 ai positivi.

## CQ-SN2-015

**Domanda:** Perche il binario puro non puo rappresentare il risultato di $21-52$?

A. Perche il risultato e' negativo  
B. Perche 21 non e' binario  
C. Perche serve Eccesso 128  
D. Perche la sottrazione binaria non esiste  

**Risposta corretta:** A  
**Spiegazione:** $21-52=-31$ e il binario puro non rappresenta negativi.  
**Riferimento:** [[../../02_notes/02_sistemi_numerici/02_operazioni_binarie]]  
**Trick:** Con una codifica con segno il problema si affronta diversamente.

