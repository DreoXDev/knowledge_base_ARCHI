# Method card - Programmed I/O

Fonte: `dispensaIO.pdf`.

## Idea

La CPU gestisce tutto via software.

## Pattern

```text
poll status
if ready transfer data
```

## Pro

- semplice;
- latenza minima.

## Contro

- busy waiting;
- CPU sprecata;
- periferica passiva.

## Frase da esame

Nel Programmed I/O la CPU interroga ripetutamente il registro di stato e trasferisce il dato solo quando la periferica e' pronta.

## Flowchart

```text
READY?
  no -> READY?
  si -> TRASFERIMENTO
```

## Lettura prestazionale

- latenza minima: la CPU controlla continuamente;
- CPU sprecata: durante il busy wait non fa lavoro utile.

