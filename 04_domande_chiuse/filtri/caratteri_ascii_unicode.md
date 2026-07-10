# Domande chiuse - ASCII, Unicode, UTF-8

Fonte primaria: `4 - NumeriDecimaliECaratteri.pdf`, slide 31-45. Affidabilita: primaria.

## QCU-001

**Domanda:** ASCII standard rappresenta un carattere con:

A. 4 bit  
B. 7 bit  
C. 8 bit sempre  
D. 32 bit  

**Risposta corretta:** B  
**Spiegazione:** ASCII standard usa 7 bit, per 128 simboli.  
**Fonte:** slide 32

## QCU-002

**Domanda:** ASCII esteso usa:

A. 7 bit  
B. 8 bit  
C. 16 bit  
D. 32 bit  

**Risposta corretta:** B  
**Spiegazione:** Con 8 bit si ottengono 256 combinazioni.  
**Fonte:** slide 32, 37

## QCU-003

**Domanda:** Quale intervallo ASCII standard contiene le cifre decimali?

A. 0-31  
B. 32-47  
C. 48-57  
D. 97-122  

**Risposta corretta:** C  
**Spiegazione:** Le cifre da 0 a 9 sono negli indici 48-57.  
**Fonte:** slide 34

## QCU-004

**Domanda:** Quale intervallo ASCII standard contiene le lettere maiuscole?

A. 65-90  
B. 91-96  
C. 97-122  
D. 123-127  

**Risposta corretta:** A  
**Spiegazione:** Le lettere maiuscole sono ordinate alfabeticamente tra 65 e 90.  
**Fonte:** slide 34

## QCU-005

**Domanda:** Quale e' un limite principale di ASCII?

A. Non rappresenta cifre decimali  
B. Non considera bene molti caratteri internazionali  
C. Non usa bit  
D. E' una rappresentazione floating point  

**Risposta corretta:** B  
**Spiegazione:** Unicode nasce anche per superare questo limite.  
**Fonte:** slide 39

## QCU-006

**Domanda:** Unicode e':

A. uno standard per rappresentare solo numeri interi  
B. uno standard per rappresentare caratteri  
C. una rappresentazione floating point  
D. una codifica proprietaria dipendente dal sistema operativo  

**Risposta corretta:** B  
**Spiegazione:** Unicode rappresenta caratteri delle principali lingue del mondo.  
**Fonte:** slide 40

## QCU-007

**Domanda:** Unicode e' dipendente dal sistema operativo?

A. Si  
B. No  
C. Solo su Windows  
D. Solo se usa ASCII esteso  

**Risposta corretta:** B  
**Spiegazione:** Le slide indicano che Unicode e' indipendente da lingua, sistema operativo e programma.  
**Fonte:** slide 40

## QCU-008

**Domanda:** In Unicode, il codice numerico di un carattere e' detto:

A. mantissa  
B. esponente  
C. code point  
D. carry  

**Risposta corretta:** C  
**Spiegazione:** Il code point identifica numericamente il carattere.  
**Fonte:** slide 41

## QCU-009

**Domanda:** UTF-8 e':

A. una codifica Unicode a lunghezza variabile  
B. una forma di CA2  
C. un formato IEEE 754  
D. ASCII standard a 7 bit soltanto  

**Risposta corretta:** A  
**Spiegazione:** UTF-8 usa sequenze da 1 a 4 byte.  
**Fonte:** slide 43

## QCU-010

**Domanda:** In UTF-8, i primi 128 caratteri Unicode:

A. non sono rappresentabili  
B. coincidono con i caratteri ASCII  
C. richiedono sempre 4 byte  
D. dipendono dal sistema operativo  

**Risposta corretta:** B  
**Spiegazione:** I primi 128 caratteri sono codificati con il loro codice naturale ASCII.  
**Fonte:** slide 43

