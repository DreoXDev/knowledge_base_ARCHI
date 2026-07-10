# Domande aperte - ISA

Fonte: `Lezione2-ISA2-2025.pdf`. Affidabilita: alta.

## Spiega il funzionamento di `lw` e `sw` in MIPS

### Risposta attesa

`lw` e `sw` sono istruzioni I-type che usano indirizzamento base + offset. L'indirizzo effettivo e' `contenuto registro base + offset`. `lw` trasferisce una word da memoria a registro, quindi `rt` e' destinazione. `sw` trasferisce una word da registro a memoria, quindi `rt` e' sorgente. Gli offset sono in byte e una word vale 4 byte.

### Punti da includere

- I-type.
- Registro base + offset.
- Offset in byte.
- Differenza del ruolo di `rt`.

## Perche in MIPS le istruzioni load/store non contengono direttamente un indirizzo completo?

### Risposta attesa

Le istruzioni MIPS sono lunghe 32 bit. Un indirizzo completo puo richiedere 32 bit, quindi non resterebbe spazio per opcode e registri. MIPS usa quindi il formato I-type: un registro contiene l'indirizzo base e un immediato a 16 bit contiene l'offset.

## Scrivi una sequenza MIPS che aggiunge una costante a quattro variabili consecutive in memoria

### Risposta attesa

Usare `lw`, `addi`, `sw` per ciascuna variabile. Se le variabili sono word consecutive, gli offset sono `0, 4, 8, 12`. Non bisogna sovrascrivere il registro base.

```mips
lw   $t0, 0($s0)
addi $t0, $t0, 10
sw   $t0, 0($s0)

lw   $t0, 4($s0)
addi $t0, $t0, 10
sw   $t0, 4($s0)
```

## Spiega il formato J-type e l'istruzione jump

### Risposta attesa

Il formato J-type contiene un opcode su 6 bit e un campo address su 26 bit. L'istruzione `j` ha opcode `000010`. Poiche le istruzioni sono allineate a word, gli ultimi due bit dell'indirizzo sono sempre `00` e non vengono memorizzati nel campo address. L'indirizzo effettivo viene ricostruito usando i bit alti del PC, il campo address e due zeri finali. Con 26 bit si indirizzano $2^{26}$ word, cioe $2^{28}$ byte.

## Spiega il funzionamento di un branch MIPS

### Risposta attesa

Un branch e' una istruzione I-type usata per salti condizionati. Per esempio `bne $s0, $s1, Exit` confronta due registri e salta a `Exit` se sono diversi. L'etichetta viene tradotta dall'assembler in un offset. Il target si calcola con `CA + 4 + offset * 4`, perche il PC e' gia incrementato e l'offset e' espresso in word.

## Traduci un if/else in MIPS

### Esempio

```c
if (i == j)
    f = g + h;
else
    f = g - h;
```

Soluzione:

```mips
bne  $s3, $s4, ELSE
add  $s0, $s1, $s2
j    EXIT
ELSE:
sub  $s0, $s1, $s2
EXIT:
...
```

### Spiegazione

Si usa `bne` per saltare all'else quando la condizione dell'if e' falsa. Il ramo then viene eseguito se il branch non viene preso. `j EXIT` serve per evitare di eseguire anche il ramo else.

## Decodifica di una istruzione macchina

### Traccia tipo

Data una sequenza binaria o esadecimale, determinare l'istruzione MIPS corrispondente.

### Risposta attesa

1. Convertire in binario se necessario.
2. Leggere opcode.
3. Cercare opcode nella tabella.
4. Se opcode = 0, guardare funct.
5. Dividere i campi secondo il formato.
6. Scrivere l'assembly.

## Codifica di una istruzione R-type

Esempio:

```mips
sub $2, $3, $4
```

Campi:

```text
op=0, rs=3, rt=4, rd=2, shamt=0, funct=34
```

Output:

```text
000000 00011 00100 00010 00000 100010
0x00641022
```

## Codifica di una istruzione I-type

Esempio:

```mips
addi $5, $6, 100
```

Campi:

```text
op=8, rs=6, rt=5, imm=100
```

Output:

```text
0x20C50064
```

## Spiegare jump J-type

Punti:

- campo target da 26 bit;
- indirizzo effettivo costruito con primi 4 bit del PC, target, `00`;
- istruzioni allineate a word;
- se i primi 4 bit non coincidono, il salto non e' possibile con singola `j`.

## Spiegare branch offset

Punti:

- branch I-type;
- offset su 16 bit;
- offset indica numero di istruzioni/word;
- per indirizzo byte si moltiplica per 4;
- attenzione a PC gia incrementato o meno.

