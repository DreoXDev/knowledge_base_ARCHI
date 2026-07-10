# Datapath per jump

Fonte: `Cap5_Datapath.pdf`, sezioni 5.3-5.4.

## Istruzione

```mips
j target
```

## Costruzione nuovo PC

Il jump sostituisce i bit bassi del PC con il campo target dell'istruzione shiftato a sinistra di 2.

Formula:

```text
Jump address = { PC+4[31:28], instruction[25:0], 00 }
```

## Perche concatenare `00`

L'indirizzo delle istruzioni e' word-aligned.

Il campo target contiene un indirizzo in parole; aggiungere `00` equivale a moltiplicare per 4.

## Nota

Il jump viene aggiunto dopo il datapath base e richiede un ulteriore mux per scegliere il prossimo PC.
