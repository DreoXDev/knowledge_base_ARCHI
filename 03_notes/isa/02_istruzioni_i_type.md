# Istruzioni I-type

Fonte: `Lezione2-ISA2-2025.pdf`, slide 4. Affidabilita: alta.

## Struttura generale

Formato:

| Campo | Bit | Significato |
|---|---:|---|
| opcode | 6 | codice operativo |
| rs | 5 | registro sorgente / registro base |
| rt | 5 | registro destinazione o sorgente, dipende dall'istruzione |
| immediate | 16 | costante immediata o offset |

## Differenza con R-type

- R-type usa `op rs rt rd shamt funct`.
- I-type usa `op rs rt immediate`.
- Non c'e' `rd`.
- Non c'e' `funct`.
- L'immediato e' su 16 bit.

## Add immediate

Assembly:

```mips
addi $10, $8, 4
```

Significato:

```text
$10 = $8 + 4
```

Codifica generale:

```text
op = 001000
rs = registro sorgente
rt = registro destinazione
immediate = costante su 16 bit in CA2
```

## Range dell'immediato

L'immediato e' su 16 bit in complemento a 2:

```text
-32768 <= immediate <= 32767
```

Se serve un valore piu grande, va gestito a livello programmativo.

## Attenzione all'ordine

Nel formato assembly `addi rt, rs, immediate`, ma nei bit il campo `rs` viene prima di `rt`.

Esempio:

```mips
addi $10, $8, 4
```

Campi:

```text
op = addi
rs = $8
rt = $10
immediate = 4
```

