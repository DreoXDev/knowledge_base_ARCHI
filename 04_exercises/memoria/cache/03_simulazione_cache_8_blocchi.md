# Esercizio - Simulazione direct-mapped 8 blocchi da 1 word

Fonte: `Esercitazione10-Cache.pdf`.

## Traccia

Cache direct-mapped:

```text
8 blocchi
1 word per blocco
inizialmente vuota
```

Sequenza:

```text
22, 26, 22, 26, 16, 3, 16, 18, 16
```

## Regola

```text
8 blocchi = 2^3 -> 3 bit di index
```

Con blocchi da 1 word e indirizzi alla word:

```text
index = ultimi 3 bit
tag = bit rimanenti
```

## Sequenza hit/miss

| Accesso | Binario | Index | Tag | Risultato |
|---:|---|---|---|---|
| 22 | `10110` | `110` | `10` | miss |
| 26 | `11010` | `010` | `11` | miss |
| 22 | `10110` | `110` | `10` | hit |
| 26 | `11010` | `010` | `11` | hit |
| 16 | `10000` | `000` | `10` | miss |
| 3 | `00011` | `011` | `00` | miss |
| 16 | `10000` | `000` | `10` | hit |
| 18 | `10010` | `010` | `10` | miss |
| 16 | `10000` | `000` | `10` | hit |

## Risultato

```text
M, M, H, H, M, M, H, M, H
```

Miss:

```text
5
```

Hit:

```text
4
```

## Stato finale rilevante

- index `000`: tag `10`, data `Memory(10000)`;
- index `010`: tag `10`, data `Memory(10010)`;
- index `011`: tag `00`, data `Memory(00011)`;
- index `110`: tag `10`, data `Memory(10110)`.
