# Blocchi di base per costruire la ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 3. Affidabilita: alta.

## Blocchi fondamentali

La costruzione incrementale della ALU usa:

1. AND gate;
2. OR gate;
3. inverter;
4. multiplexer;
5. full-adder.

## AND

```text
c = a * b
```

## OR

```text
c = a + b
```

## NOT

```text
c = a'
```

## Multiplexer

Con selettore `d`:

```text
d = 0 -> c = a
d = 1 -> c = b
```

## Idea

Ogni operazione viene calcolata in parallelo da un blocco diverso.

Un multiplexer finale seleziona quale risultato mandare in uscita in base al segnale `Operation`.

