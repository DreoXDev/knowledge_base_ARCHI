# Esercitazione - Eccezioni MIPS

Fonte: `Esercitazione-Eccezioni.pdf`. Affidabilita: alta.

## Checklist esame

- Distinguere eccezioni sincrone, asincrone, richieste dal programmatore e involontarie.
- Sapere che in MIPS il controllo passa al gestore in `0x80000180`.
- Sapere cosa viene salvato in `EPC` e cosa viene scritto in `Cause`.
- Decodificare `Cause[6:2]`.
- Spiegare il ruolo del coprocessore 0 e delle istruzioni `mfc0`/`mtc0`.
- Sapere cosa deve preservare un exception handler.
- Distinguere ripresa da interrupt e ripresa da eccezione sincrona.

## Decodifica Cause

Esempio della fonte:

```text
Cause = 0x0030
0x0030 = 0000 0000 0011 0000
Cause[6:2] = 01100 = 12
```

Codice 12: arithmetic overflow.

## Gestione hardware

Per un'eccezione MIPS il datapath deve:

1. salvare in `EPC` l'indirizzo dell'istruzione che ha causato l'eccezione;
2. scrivere in `Cause[6:2]` il codice dell'eccezione;
3. aggiornare `PC` con `0x80000180`;
4. trasferire il controllo all'exception handler.

## Exception handler

L'handler:

- si trova nello spazio kernel text;
- deve preservare i registri che usa;
- puo' usare `$k0` e `$k1` senza preservarli;
- legge `Cause` con `mfc0`;
- distingue eccezioni e interrupt;
- aggiorna `EPC` quando la ripresa deve saltare l'istruzione che ha causato l'eccezione;
- rientra con `eret`.

## Esempio overflow

```asm
li $t0, 0x7fffffff
li $t1, 2
add $a0, $t0, $t1
```

L'istruzione `add` genera overflow aritmetico perche' somma due positivi e supera il massimo positivo rappresentabile in CA2 su 32 bit.

## Collegamenti

- [[03_notes/datapath/26_eccezioni_interruzioni_intro]]
- [[03_notes/datapath/29_eccezioni_mips]]
- [[03_notes/datapath/30_coprocessore0_registri]]
- [[03_notes/datapath/32_tabella_eccezioni_mips]]
- [[03_notes/datapath/33_esempio_overflow_eccezione]]
- [[05_method_cards/datapath/mips_exception_handling]]
- [[05_method_cards/datapath/exception_register_values]]
