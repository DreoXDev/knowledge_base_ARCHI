# Controllo di programma e busy wait

Fonte: `IOmemContrPr.pdf`.

## Definizione

Il controllo di programma e' la tecnica piu' semplice e intuitiva di gestione dell'I/O.

La CPU controlla attivamente lo stato della periferica e decide quando eseguire il trasferimento.

## Procedura

Il programma:

1. controlla il registro di stato della periferica;
2. verifica se la periferica e' pronta;
3. se non e' pronta, ripete il controllo;
4. se e' pronta, trasferisce il dato.

## Diagramma logico

```text
READY?
  no -> torna a READY?
  si -> TRASFERIMENTO
```

## Busy wait

Se la periferica non e' pronta, la CPU continua a controllare ripetutamente il registro di stato.

Questo ciclo di attesa e' detto:

```text
busy wait
```

Durante il busy wait la CPU resta impegnata per aspettare la periferica.

## Trasferimento

Quando la periferica diventa pronta:

- per un input, la CPU legge il registro dati;
- per un output, la CPU scrive il registro dati.

Dopo il trasferimento, la periferica puo' tornare non pronta.

## Prestazioni

Il controllo di programma ha latenza minima perche' la CPU controlla continuamente lo stato della periferica.

Il costo e' che la CPU viene sprecata durante l'attesa.

## Programmed I/O - versione ufficiale 2025-2026

Fonte: `Lezione7-IO-Interrupt-2025.pdf`.

Nell'I/O gestito da programma:

- la periferica ha un ruolo passivo;
- la CPU si occupa sia del controllo sia del trasferimento dati;
- la CPU predispone il controllore della periferica all'esecuzione dell'I/O;
- la CPU si ferma e interroga il registro di stato della periferica in attesa che sia pronta;
- un esempio tipico e' l'attesa che il ready bit assuma un determinato valore.

Vantaggio:

- risposta veloce al ready bit.

Svantaggio:

- CPU bloccata in stato di busy waiting.
