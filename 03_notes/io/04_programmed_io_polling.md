# Programmed I/O e polling

Fonte: `dispensaIO.pdf`.

## Definizione

Il Programmed I/O e' una tecnica di gestione dell'input/output implementata interamente via software.

Non usa hardware dedicato oltre ai registri della periferica.

## Ruolo della CPU

La CPU si occupa di:

- controllare lo stato della periferica;
- attendere che sia pronta;
- trasferire i dati.

## Periferica passiva

La periferica non avvia mai autonomamente la comunicazione.

Risponde solo quando la CPU la interroga.

## Polling / busy waiting

La CPU legge ripetutamente il registro di stato finche' la periferica non e' pronta.

```text
while status != ready:
    read status

transfer data
```

## Vantaggio

La latenza e' minima, perche' la CPU nota rapidamente il passaggio della periferica a `ready`.

## Svantaggio

La CPU resta occupata e non puo' fare altro.

Il tempo di calcolo del processore viene sostanzialmente sprecato.

## Trasferimenti multipli

Se si trasferiscono piu' dati, per esempio 1 KB, serve:

- un ciclo interno di attesa e trasferimento di un byte o parola;
- un ciclo esterno per ripetere il trasferimento fino alla fine del blocco.

