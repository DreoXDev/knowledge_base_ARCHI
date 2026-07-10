# Assemblatore a due passi e tabella dei simboli

Fonte: `Lezione4-ASM-2025.pdf`, slide 9-11. Affidabilita: alta.

## Processo di assemblaggio

L'assemblaggio e' un procedimento sequenziale che legge il codice sorgente assembly riga per riga.

L'assembler:

1. traduce i codici mnemonici in codici binari;
2. traduce riferimenti simbolici in indirizzi numerici.

## Perche servono due passi?

Le etichette di salto possono generare riferimenti in avanti.

Esempio:

```mips
bne $s0, $s1, fine
...
fine:
```

Quando l'assembler legge il branch, puo' non sapere ancora l'indirizzo di `fine`.

Per questo legge il programma sorgente due volte:

- primo passo: costruisce la tabella dei simboli;
- secondo passo: traduce istruzioni e risolve i simboli noti.

Ogni modulo assemblato parte di default dall'indirizzo 0; nei sistemi con memoria virtuale questi indirizzi sono indirizzi virtuali.

## Tabella dei simboli

La tabella dei simboli contiene riferimenti simbolici e indirizzi/valori associati.

### Etichette per costanti simboliche

Per direttive che definiscono costanti simboliche:

```text
<etichetta, valore>
```

L'assembler sostituisce il valore nelle istruzioni che usano il simbolo.

### Etichette per variabili

Per variabili in memoria:

```text
<etichetta, indirizzo>
```

L'assembler:

- riserva spazio;
- inizializza la memoria se necessario;
- registra l'indirizzo nella tabella dei simboli.

### Etichette di salto

Per etichette usate nei salti, l'assembler genera un riferimento all'indirizzo dell'istruzione destinazione.

## Etichette interne ed esterne

- etichette locali/interne: visibili solo nel modulo;
- etichette globali/esterne: usabili da moduli esterni.

Le etichette esterne possono rimanere non risolte dopo l'assemblaggio: saranno risolte dal linker.

