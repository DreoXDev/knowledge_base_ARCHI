# Method card - Branch target MIPS

Fonte: `Cap5_Datapath.pdf`.

## Formula

```text
branch target = PC + 4 + (sign_extend(offset) << 2)
```

## Perche `PC+4`

Il branch offset e' relativo all'istruzione successiva.

## Perche `<< 2`

L'offset e' espresso in parole.

Ogni istruzione e' lunga 4 byte.

## Branch taken

```text
Branch AND Zero = 1
```

## Branch not taken

```text
PC = PC + 4
```
