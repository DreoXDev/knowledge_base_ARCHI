# Array di elementi logici e bus

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 33-34. Affidabilita: alta.

## Perche servono

Molte operazioni nel processore avvengono su parole da 32 bit.

Serve quindi replicare elementi logici a 1 bit in array.

## Bus

Un bus e' una collezione di linee trattate come un singolo segnale.

```text
bus a 32 bit = 32 linee
```

## Esempio

Un mux con bus a 32 bit corrisponde a:

```text
array di 32 mux a 1 bit
```

## Collegamento futuro

Questa idea serve per capire:

- ALU a 32 bit;
- register file;
- mux del datapath.

