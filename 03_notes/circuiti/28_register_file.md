# Register File

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 29-35. Affidabilita: alta.

## Definizione

Il register file e' una memoria veloce interna alla CPU che contiene registri usati per memorizzare dati temporanei durante l'esecuzione delle istruzioni.

## Componenti

Ogni registro e' costituito da D flip-flop, uno per ogni bit.

Un register file usa:

1. D flip-flop per memorizzare i bit;
2. multiplexer per selezionare quale registro leggere;
3. decoder per selezionare quale registro scrivere;
4. circuiti di controllo per gestire lettura/scrittura sincronizzate con il clock.

## Collegamento con MIPS

Nel modello MIPS il register file contiene registri visibili a livello ISA.

A livello hardware, pero', quei registri sono implementati con circuiti sequenziali.

Nel MIPS:

```text
32 registri * 32 bit = 1024 flip-flop
```

## Lettura

La lettura del register file e' spesso vista come una selezione combinatoria tramite mux.

Il register file permette la lettura di 2 registri.

## Scrittura

La scrittura e' sincronizzata con il clock ed e' abilitata da un segnale di controllo, ad esempio:

```text
Write
RegWrite
```

Il register file permette la scrittura di 1 registro.

## Collegamento con datapath

Il register file e' uno dei blocchi centrali del datapath:

- fornisce operandi alla ALU;
- riceve risultati da ALU o memoria;
- e' controllato dall'unita' di controllo.

## Ingressi e uscite del register file MIPS32

Un register file che puo' leggere due valori alla volta e scriverne uno ha:

### Uscite

```text
Read data 1
Read data 2
```

quindi 2 uscite dati.

### Ingressi

L'esercitazione conta 5 ingressi logici principali:

```text
Read register number 1
Read register number 2
Write register
Write data
Write
```

Nota: ciascuno di questi puo' essere un bus o un segnale composto. Per esempio, nel MIPS32 gli identificatori dei registri hanno 5 bit.

## Lettura e scrittura

La lettura seleziona i registri indicati da:

```text
Read Register number 1
Read Register number 2
```

La scrittura avviene solo se:

```text
Write = 1
```

al fronte attivo del clock.

## Esempio esercitazione

Dati:

```text
Read Register number 1 = 01000 = $8
Read Register number 2 = 01001 = $9
Write Register number = 01001 = $9
WriteData = 0x00000032
Write = 0
$8 = 0x0000001A
$9 = 0x00000010
```

Poiche' `Write = 0`, non avviene scrittura.

Risultato:

```text
Read Data 1 = 0x0000001A
Read Data 2 = 0x00000010
```

Se invece `Write = 1`, il registro `$9` viene aggiornato a:

```text
0x00000032
```

e quindi:

```text
Read Data 2 = 0x00000032
```
