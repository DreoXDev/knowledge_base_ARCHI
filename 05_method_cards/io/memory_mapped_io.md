# Method card - Memory Mapped I/O

Fonte: `dispensaIO.pdf`.

## Idea

Alcuni indirizzi rappresentano registri di periferica, non celle RAM.

## Registri

- stato: busy/ready;
- dati: dati di input/output.

## Istruzioni

La CPU puo' usare:

```mips
lw
sw
```

## QTSPIM

QTSPIM usa Memory Mapped I/O.

In un sistema reale l'accesso agli indirizzi delle periferiche e' normalmente riservato al sistema operativo; QTSPIM non implementa questa separazione.

