# Strumenti e trick da esame — ARCHI

> [!warning]
> Usa questi strumenti solo se le regole effettive dell'appello ne consentono l'uso. Controlla prima il testo della prova e la postazione.

## Scelta rapida

| Tipo di esercizio | Strumento migliore | Cosa resta da sapere |
|---|---|---|
| Word esadecimale ↔ MIPS | QtSPIM | formati e controllare pseudoistruzioni |
| Esecuzione Assembly | QtSPIM | traccia logica e calling convention |
| Bin/hex, maschere, offset | Calcolatrice Programmatore | formule e unità byte/word |
| Cache, LRU, virgola fissa | Python | modello da simulare |
| Registri, syscall, stack | Appendice A | parole chiave e concetti |
| Caratteri e stringhe | Tabella ASCII | NUL, newline e differenza byte/word |

## QtSPIM

### Decodificare una word esadecimale

Inserisci una sola word nel segmento testo, a un indirizzo esplicito:

    .text 0x00400000
    .word 0xXXXXXXXX

L'indirizzo esplicito evita che startup e impostazioni spostino il punto di osservazione. Apri il Text Segment e leggi la disassembly; i registri possono apparire come numeri, che si riconvertono con l'Appendice A.

### Verificare un programma

1. Riduci il caso di test a pochi valori.
2. Esegui step-by-step.
3. Controlla PC, registri e Data Segment dopo ogni branch, load/store o syscall.
4. Per array controlla indirizzo base + offset in byte.
5. Per bitmask prova sia un caso vero sia uno falso.

### Limiti

- Le pseudoistruzioni possono espandersi in più istruzioni.
- QtSPIM verifica l'ISA e il programma, non il numero di mux o somme del datapath.
- Controlla l'indirizzo mostrato nel Text Segment: startup e breakpoints possono confondere.

## Calcolatrice Windows — modalità Programmatore

Usala per BIN/DEC/HEX, AND/OR/XOR, shift, complemento a due, somme esadecimali e modulo.

Formule veloci:

    blocco = indirizzo / dimensione_blocco
    indice = blocco mod numero_linee
    target_branch = PC + 4 + offset * 4
    offset_array = indice_elemento * dimensione_elemento

Imposta una word size coerente prima di interpretare un negativo in complemento a due. La calcolatrice è ottima per il conto, non per decidere se l'offset è in byte o in word.

## Appendice A

Cerca per parole chiave, non leggendo tutto:

| Cerca | Domande aiutate |
|---|---|
| registers, calling convention, stack | $sp, $ra, $a, $v, salvataggi |
| instruction formats, opcode, pseudo | R/I/J, funct, espansioni |
| assembler, linker, loader | catena programmativa e object file |
| syscall, SPIM | input/output e servizi |
| exception, interrupt, EPC | Cause, handler e ritorno |
| memory layout | .text, .data, stack e indirizzi |

## Python da CLI

Gli script devono essere brevi e senza librerie esterne.

### Conversioni e complemento a due

    print(bin(int("8FB00060", 16))[2:].zfill(32))
    print(hex(int("00100010100010010000000000000011", 2)))

    def signed(value, bits):
        return value - (1 << bits) if value & (1 << (bits - 1)) else value

### Cache: blocchi e indici

    addresses = [508, 1016, 510, 24, 540]
    block_size = 8
    blocks = [a // block_size for a in addresses]
    print(blocks)
    print([b % 4 for b in blocks])

### LRU fully associative

    cache = []
    ways = 3
    for block in [1, 2, 1, 3, 4, 2]:
        hit = block in cache
        if hit: cache.remove(block)
        elif len(cache) == ways: cache.pop(0)
        cache.append(block)
        print(block, "hit" if hit else "miss", cache)

### Virgola fissa

    minimum, maximum, bits, x = 11.45, 21.69, 10, 17.665774
    step = (maximum - minimum) / ((1 << bits) - 1)
    index = round((x - minimum) / step)
    approx = minimum + index * step
    print(step, approx, x - approx)

Python controlla i calcoli; devi comunque impostare correttamente modello, arrotondamento e unità.

## Tabella ASCII

Promemoria utile:

    'A' = 65 = 0x41
    'a' = 97 = 0x61
    '0' = 48 = 0x30
    newline = 10 = 0x0A
    NUL = 0

Usala per .byte, .ascii, .asciiz, stringhe, confronto di caratteri e terminatori. Una stringa .asciiz termina con NUL; non con newline.

## Ganci mnemonici

- R-type → A e B; beq → A-B; lw/sw → A + immediato; sw → B è il dato.
- Direct mapped → prima blocco, poi blocco modulo linee.
- Write-through → RAM subito; write-back → dirty e sostituzione.
- Assembler costruisce/traduce; linker risolve; loader porta in memoria.
- Interrupt → salva contesto → handler → ripristina → ritorno.
