# Bibbia domande chiuse - ISA

## ISA, MIPS e formato R-type

Fonte: `Lezione1-ISA1-2025.pdf`. Affidabilita: alta.

### Quanti registri ha MIPS?

**Risposta:** 32 registri.

### Quanti bit ha una istruzione MIPS?

**Risposta:** 32 bit.

### Quali sono i tre formati principali delle istruzioni MIPS?

**Risposta:** R-type, I-type, J-type.

### In MIPS R-type, qual e' l'ordine dei campi nella codifica binaria?

**Risposta:** `op rs rt rd shamt funct`.

### In assembly MIPS, qual e' l'ordine degli operandi per `add`?

**Risposta:** `add rd, rs, rt`, cioe prima la destinazione, poi i due sorgenti.

### Perche in R-type `op` e' spesso zero?

**Risposta:** Perche l'operazione specifica viene distinta dal campo `funct`.

### Cosa significa RISC?

**Risposta:** Reduced Instruction Set Computing.

### Cosa significa CISC?

**Risposta:** Complex Instruction Set Computing.

### Quale architettura viene usata nel corso come esempio RISC?

**Risposta:** MIPS.

### Qual e' il numero del registro `$zero`?

**Risposta:** 0.

### Quali registri sono temporanei `$t0-$t7`?

**Risposta:** registri 8-15.

### Quali registri sono `$s0-$s7`?

**Risposta:** registri 16-23, saved temporaries.

### Qual e' il registro `$ra`?

**Risposta:** registro 31, return address.

### Quale funct usa `add` in R-type?

**Risposta:** `100000`, cioe 32 in decimale.

### Quale funct usa `sub` in R-type?

**Risposta:** `100010`, cioe 34 in decimale.

### Quale funct usa `slt` in R-type?

**Risposta:** `101010`, cioe 42 in decimale.

