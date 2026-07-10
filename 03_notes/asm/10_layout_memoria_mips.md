# Layout della memoria MIPS

Fonte: `Lezione4-ASM-2025.pdf`, slide 17. Affidabilita: alta.

La memoria del programma contiene segmenti diversi.

Schema semplificato visto a lezione:

```text
indirizzi alti
+------------------+
| stack segment    |
| cresce verso giu |
+------------------+
| dynamic data     |
| cresce verso su  |
+------------------+
| static data      |
+------------------+
| text segment     |
+------------------+
| reserved         |
indirizzi bassi
```

## Indirizzi principali mostrati nella slide

```text
text segment circa da 0x00400000
static data circa da 0x10000000
dynamic data circa da 0x10008000
stack in alto, circa 0x7ffffffc
```

## Segmenti

### Text segment

Contiene le istruzioni del programma.

### Data segment

Contiene dati statici e dinamici.

### Stack segment

Contiene stack, parametri, return address salvati e frame di procedura.

Lo stack cresce verso indirizzi piu' bassi.

