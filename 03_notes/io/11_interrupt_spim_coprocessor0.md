# Interrupt in SPIM e Coprocessore 0

Fonte: `Esercitazione9-GestioneIO.pdf`.

## Interrupt

Gli interrupt sono causati da dispositivi hardware esterni, come periferiche I/O, collegati al processore tramite linee di controllo del bus.

Quando una periferica e' pronta a effettuare operazioni, attiva una linea di interruzione collegata alla CPU.

Se gli interrupt della CPU sono abilitati, il normale flusso di esecuzione viene interrotto e la CPU passa a gestire l'interrupt.

## Registri Coprocessore 0 coinvolti

| Registro | Numero | Uso |
|---|---:|---|
| `Status` | 12 | interrupt mask e interrupt enable |
| `Cause` | 13 | tipo di eccezione e pending interrupt bits |
| `EPC` | 14 | indirizzo dell'istruzione coinvolta |

## Status register

### Bit 0 - interrupt enable

```text
0 -> interrupt non abilitati
1 -> interrupt abilitati
```

### Interrupt mask

Ogni bit abilita una diversa linea di interruzione.

- se il bit vale 1, il corrispondente interrupt e' abilitato;
- se il bit vale 0, la periferica puo' attivare la linea ma la CPU non genera l'eccezione.

### Exception level

Normalmente vale 0.

Viene impostato a 1 in caso di eccezione per disabilitare gli interrupt mentre l'exception handler sta gestendo l'eccezione.

## Cause register

Quando viene sollevata una eccezione a seguito di interrupt:

- i 5 bit dell'exception code sono impostati a 0;
- viene impostato a 1 il bit corrispondente alla periferica che ha inviato il segnale;
- questo avviene anche se il bit corrispondente nella interrupt mask dello Status register era disabilitato.

## Quando la CPU viene interrotta

Il processore e' interrotto se:

```text
interrupt presente nel Cause register
AND bit corrispondente nello Status register abilitato
AND interrupt globalmente abilitati
```

## Maschere viste nell'esercitazione

| Maschera | Uso nel codice |
|---|---|
| `0x800` / `0x0800` | abilita interrupt da tastiera/Receiver nello Status |
| `0xFF00` | isola pending interrupt bits nel Cause |
| `0xFFFD` | azzera bit 1 del Receiver Control |
| `0xF7FF` | azzera bit mask Receiver nello Status |

## Collegamento con mascheramento

Le slide su `IOinterruptSel.pdf` spiegano che ogni bit del `Cause` register puo' rappresentare una linea di interruzione.

Per generare effettivamente l'interruzione, il bit pendente nel `Cause` deve passare attraverso meccanismi di abilitazione/mascheramento.

In MIPS non viene usato un vero registro `RMI` separato: i bit dall'8 al 15 dello `Status` register funzionano come maschere per le linee di interrupt.

Quindi:

- `Cause` indica quali interrupt sono pendenti;
- `Status` indica quali interrupt sono abilitati o mascherati.

