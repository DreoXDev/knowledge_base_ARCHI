# Checklist assembly -> machine code

Fonte: `Lezione1-ISA1-2025.pdf`, slide 12-13, 17-20. Affidabilita: alta.

## Checklist

1. Identifica il tipo di istruzione.
2. Per R-type, usa il formato `op rs rt rd shamt funct`.
3. Ricorda che assembly usa `rd, rs, rt`.
4. Converti ogni registro in 5 bit.
5. Usa `op = 000000` per R-type.
6. Usa `funct` per distinguere `add`, `sub`, `slt`.
7. Usa `shamt = 00000` se non e' shift.
8. Unisci i 32 bit.
9. Raggruppa in quartetti e converti in esadecimale.

## Controlli rapidi

```text
add $10,$8,$9 -> 0x01095020
sub $10,$8,$9 -> 0x01095022
slt $10,$17,$18 -> 0x0232502A
```

