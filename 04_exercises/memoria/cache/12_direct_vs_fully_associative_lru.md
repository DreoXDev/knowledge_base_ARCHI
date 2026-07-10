# Esercizio - Direct-mapped vs fully-associative LRU

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Due cache:

```text
C1 direct-mapped
C2 fully-associative con LRU
```

Entrambe:

```text
4 blocchi
2 word per blocco
indirizzi al byte
cache inizialmente vuota
```

Sequenza indirizzi byte:

```text
508, 1016, 510, 24, 540, 1050, 1020, 24, 538
```

## Conversione in indirizzi di blocco

Ogni blocco contiene:

```text
2 word * 4 byte = 8 byte
```

Quindi:

```text
indirizzo_blocco = floor(indirizzo_byte / 8)
```

Sequenza blocchi:

```text
63, 127, 63, 3, 67, 131, 127, 3, 67
```

## C1 direct-mapped

Index:

```text
index = blocco % 4
```

Tutti i blocchi hanno indice:

```text
3
```

Non ci sono due accessi consecutivi allo stesso blocco dopo un caricamento utile.

Quindi:

```text
Miss = 9
Hit = 0
```

## C2 fully-associative LRU

Sequenza:

| Blocco | Risultato |
|---:|---|
| 63 | miss |
| 127 | miss |
| 63 | hit |
| 3 | miss |
| 67 | miss |
| 131 | miss |
| 127 | miss |
| 3 | hit |
| 67 | hit |

Risultato:

```text
Miss = 6
Hit = 3
```

## Nota

La fully-associative riduce i conflict miss rispetto alla direct-mapped perche' un blocco puo' stare in qualunque riga.
