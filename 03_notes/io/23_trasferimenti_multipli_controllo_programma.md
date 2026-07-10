# Trasferimenti multipli con controllo di programma

Fonte: `IOmemContrPr.pdf`.

## Problema

Spesso non si trasferisce un solo byte.

Frequentemente bisogna trasferire blocchi piu' grandi, per esempio:

```text
1 KB
```

## Due cicli

In un trasferimento multiplo con controllo di programma ci sono due cicli.

### Ciclo interno

Serve per aspettare che la periferica sia pronta.

```text
while periferica non ready:
    controlla registro stato
```

Questo ciclo implementa il busy wait.

### Ciclo esterno

Serve per ripetere il trasferimento per tutti i dati da trasferire.

Ad ogni iterazione:

1. aspetta periferica ready;
2. trasferisce un dato;
3. aggiorna contatore;
4. aggiorna puntatore;
5. verifica se tutti i dati sono stati trasferiti.

## Operazioni da fare

Per trasferire molti dati bisogna:

- diminuire il contatore dei byte rimanenti;
- incrementare il puntatore all'array/buffer;
- controllare se si e' arrivati al termine.

## Schema generale

```text
inizializza puntatore
inizializza contatore

while contatore > 0:
    while periferica non ready:
        busy wait

    trasferisci dato
    puntatore++
    contatore--

fine
```

## Costo

Il ciclo interno puo' essere molto costoso se la periferica e' lenta.

Il ciclo esterno aggiunge overhead per ogni dato trasferito.

