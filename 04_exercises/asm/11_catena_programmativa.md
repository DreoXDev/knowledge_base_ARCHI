# Esercitazione 4 - Catena programmativa

Fonte: `Esercitazione4_CatenaProgrammativa.pdf`. Affidabilita: alta.

## Checklist esame

- Distinguere `.ascii` da `.asciiz`: `.asciiz` aggiunge il byte terminatore `\0`, `.ascii` no.
- Calcolare indirizzi nel segmento dati sommando byte occupati da stringhe, word, spazi riservati e allineamenti se indicati.
- Sapere che le pseudoistruzioni non sono native MIPS e vengono tradotte dall'assemblatore in una o piu' istruzioni native.
- Ricordare che `$at` e' riservato all'assemblatore per espandere pseudoistruzioni.
- Distinguere simboli definiti, riferimenti in avanti e unresolved references.
- Ordinare la catena: compilazione, assemblaggio, linking, caricamento.
- Sapere cosa contiene un object file: header, text, data, relocation information, symbol table, debugging information.
- Sapere cosa cambia nell'executable file: riferimenti risolti e relocation information non piu' necessaria.

## Esercizi guida

### Indirizzi nel segmento dati

Dato:

```asm
.data 0x10010000
ciao:
  .asciiz "Ciao Ciao."
mamma:
  .ascii "Mamma"
t:
  .space 6
eol:
  .asciiz "1"
```

Metodo:

1. Conta `Ciao Ciao.` come 10 caratteri piu' `\0`: 11 byte.
2. Conta `Mamma` come 5 byte.
3. L'etichetta `t` arriva dopo 16 byte: `0x10010010`.
4. `.space 6` riserva 6 byte.
5. `eol` arriva a `0x10010016`.

### Label risolte e unresolved

Se una label viene usata ma non dichiarata, l'assemblatore la lascia tra i riferimenti non risolti. Se una label e' dichiarata, l'assemblatore puo' associarle un indirizzo nel passaggio sulla symbol table.

Esempio operativo:

- `secondaLabel` e `terzaLabel` sono dichiarate: hanno indirizzo.
- `primaLabel` e' usata in `j primaLabel` ma non dichiarata: resta unresolved.
- Se `secondaLabel = 0x00400030` e `terzaLabel` e' 3 istruzioni dopo, allora `terzaLabel = 0x00400030 + 3*4 = 0x0040003c`.

### Catena di trasformazione

- Programma eseguibile: compilare, assemblare, linkare.
- Programma in esecuzione: compilare, assemblare, linkare, caricare.
- File oggetto: compilare e assemblare.

## Collegamenti

- [[03_notes/asm/08_toolchain_compiler_assembler_linker_loader]]
- [[03_notes/asm/09_assembler_due_passi_tabella_simboli]]
- [[03_notes/asm/02_data_text_labels]]
- [[05_method_cards/asm/toolchain]]
- [[05_method_cards/asm/symbol_table_two_pass]]
- [[05_method_cards/isa/native_vs_pseudo]]
