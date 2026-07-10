# Register file nel datapath MIPS

Fonte: `Cap5_Datapath.pdf`, sezioni 5.1-5.3.

## Funzione

Il register file contiene i 32 registri general-purpose MIPS.

## Porte

Per eseguire istruzioni R-type serve:

- leggere due registri;
- scrivere un registro.

Quindi il register file ha:

### Input per numeri di registro

```text
Read register 1
Read register 2
Write register
```

Ogni numero registro e' largo 5 bit perche':

```text
32 registri = 2^5
```

### Input dati

```text
Write data
```

32 bit.

### Output dati

```text
Read data 1
Read data 2
```

entrambi 32 bit.

## RegWrite

La scrittura avviene solo se:

```text
RegWrite = 1
```

La scrittura e' edge-triggered.

## Lettura e scrittura nello stesso ciclo

Con edge-triggered writes, si puo' leggere e scrivere lo stesso registro nello stesso ciclo.

La lettura vede il valore vecchio, mentre il valore scritto sara' disponibile in un ciclo successivo.

## Register file e ALU come componenti gia' noti

Fonte aggiuntiva: `Lezione4-Datapath-2025.pdf`, slide 4.

La Lezione 4 richiama che register file e ALU sono gia' stati introdotti.

Il register file ha:

- tre ingressi da 5 bit per numeri di registro:
  - read register 1;
  - read register 2;
  - write register;
- un input dati da 32 bit;
- due output dati da 32 bit;
- segnale `RegWrite`.

La ALU ha:

- due input dati;
- un segnale `ALU operation`;
- risultato;
- segnale `Zero`;
- eventualmente `Overflow` e `CarryOut` nel modello piu' dettagliato.
