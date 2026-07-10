# Domande aperte - Sistemi numerici

Fonte primaria: `2 - SistemiNumerici.pdf`, slide 2-38. Affidabilita: alta.

## QA-SN-001 - Perche i computer usano il sistema binario?

### Risposta breve da esame

I computer usano il sistema binario perche a livello fisico e' piu semplice distinguere due stati elettrici, come corrente presente e corrente assente, rispetto a dieci stati diversi. Per questo le informazioni vengono codificate con 0 e 1. La stessa sequenza di bit puo rappresentare numeri, caratteri, stringhe o booleani, a seconda dello standard di codifica usato.

### Punti da dire

- Due stati fisici semplici da distinguere.
- Cifre ammesse: 0 e 1.
- Necessita di standard di codifica.

### Errori da evitare

- Dire che il binario e' usato perche ha meno valori rappresentabili.

### Fonte

`2 - SistemiNumerici.pdf`, slide 2-3

## QA-SN-002 - Che cosa sono gli standard di codifica?

### Risposta breve da esame

Gli standard di codifica sono regole che stabiliscono come interpretare sequenze di bit. Sono necessari per attribuire significato ai bit, per esempio distinguendo se una sequenza rappresenta un numero, un carattere, una stringa o un booleano.

### Punti da dire

- Regole di rappresentazione.
- Interpretazione di sequenze binarie.
- Necessari per diversi tipi di informazione.

### Errori da evitare

- Pensare che i bit abbiano significato unico senza contesto.

### Fonte

`2 - SistemiNumerici.pdf`, slide 3

## QA-SN-003 - Che differenza c'e' tra valore e rappresentazione?

### Risposta breve da esame

Il valore e' l'entita numerica astratta; la rappresentazione e' il modo con cui la descriviamo in un certo sistema. Per esempio, il valore sedici puo essere scritto come $16_{10}$ in decimale oppure come $10000_2$ in binario. Le rappresentazioni sono diverse, ma il valore e' lo stesso.

### Punti da dire

- Entita/valore.
- Rappresentazione dipendente dalla base.
- Esempio sedici.

### Errori da evitare

- Confondere la sequenza di cifre con il valore astratto.

### Fonte

`2 - SistemiNumerici.pdf`, slide 6

## QA-SN-004 - Cos'e' un sistema numerico posizionale?

### Risposta breve da esame

Un sistema numerico posizionale e' un sistema in cui il valore di una cifra dipende dalla posizione occupata nel numero. Nel sistema decimale, per esempio, `12` e `21` hanno cifre uguali ma valori diversi perche le cifre hanno pesi diversi.

### Punti da dire

- Cifra + posizione.
- Pesi legati alla base.
- Contrasto con sistema romano.

### Errori da evitare

- Dire che ogni cifra vale sempre uguale.

### Fonte

`2 - SistemiNumerici.pdf`, slide 7-8

## QA-SN-005 - Come si rappresenta un numero in un sistema posizionale?

### Risposta breve da esame

In un sistema posizionale di base $r$, ogni cifra $d_i$ viene moltiplicata per il peso $r^i$ della propria posizione. Il valore del numero e' la somma di tutti questi contributi, includendo eventualmente potenze negative per la parte frazionaria.

### Punti da dire

- Base o radice $r$.
- Cifre $d_i$.
- Somma pesata.

### Errori da evitare

- Dimenticare che la cifra piu a destra della parte intera ha peso $r^0$.

### Fonte

`2 - SistemiNumerici.pdf`, slide 9

## QA-SN-006 - Come si converte un numero da base r a base 10?

### Risposta breve da esame

Si espande il numero come somma pesata delle sue cifre. Ogni cifra viene moltiplicata per una potenza della base $r$ corrispondente alla posizione; poi si sommano i risultati. Per esempio $1010_2=1\cdot2^3+0\cdot2^2+1\cdot2^1+0\cdot2^0=10_{10}$.

### Punti da dire

- Formula posizionale.
- Pesi della base.
- Somma finale in decimale.

### Errori da evitare

- Usare potenze di 10 quando la base e' diversa.

### Fonte

`2 - SistemiNumerici.pdf`, slide 25

## QA-SN-007 - Come si converte un numero da base 10 a base r?

### Risposta breve da esame

Si eseguono divisioni successive per la base $r$, annotando ogni resto. Quando il quoziente arriva a 0, il numero in base $r$ si ottiene leggendo i resti dal basso verso l'alto. Per esempio $12_{10}=1100_2$.

### Punti da dire

- Divisioni successive.
- Resti.
- Lettura dal basso verso l'alto.

### Errori da evitare

- Leggere i resti nell'ordine in cui sono stati prodotti.

### Fonte

`2 - SistemiNumerici.pdf`, slide 26-29

## QA-SN-008 - Perche l'esadecimale e' importante in informatica?

### Risposta breve da esame

L'esadecimale e' importante perche rappresenta in modo compatto sequenze binarie lunghe. Ogni cifra esadecimale corrisponde a 4 bit, quindi la conversione e' diretta. Per questo viene usato per indirizzi di memoria, codice macchina, assembly e colori in grafica.

### Punti da dire

- Compattezza.
- Gruppi da 4 bit.
- Usi pratici: memoria, macchina/assembly, colori.

### Errori da evitare

- Dire che l'esadecimale sostituisce il binario internamente alla macchina.

### Fonte

`2 - SistemiNumerici.pdf`, slide 16-23, 30-31

## QA-SN-009 - Cos'e' l'overflow?

### Risposta breve da esame

L'overflow si verifica quando il risultato di un'operazione non puo essere rappresentato con il numero di cifre o bit disponibili. Per esempio, con 4 bit unsigned si rappresentano i valori da 0 a 15; un risultato pari a 16 richiede piu bit e quindi causa overflow.

### Punti da dire

- Bit/cifre disponibili limitati.
- Risultato fuori intervallo.
- Esempio numerico.

### Errori da evitare

- Confondere overflow con semplice conversione di base.

### Fonte

`2 - SistemiNumerici.pdf`, slide 36-37

## QA-SN-010 - Con n bit quanti valori unsigned posso rappresentare e qual e' il massimo?

### Risposta breve da esame

Con $n$ bit si rappresentano $2^n$ configurazioni. Se l'interpretazione e' unsigned, l'intervallo dei valori e' $[0,2^n-1]$, quindi il massimo valore rappresentabile e' $2^n-1$.

### Punti da dire

- $2^n$ configurazioni.
- Intervallo unsigned.
- Massimo $2^n-1$.

### Errori da evitare

- Rispondere $2^n$ come massimo invece che come numero di valori.

### Fonte

`2 - SistemiNumerici.pdf`, slide 12, 37

