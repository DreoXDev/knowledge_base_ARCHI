# Clock

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 4 e 17. Affidabilita: alta, con refuso `sequanziali` normalizzato in `sequenziali`.

## Definizione

Il clock e' un segnale periodico, tipicamente un'onda quadra, con periodo predeterminato e costante.

Serve a sincronizzare i circuiti sequenziali.

## Periodo e frequenza

Il clock e' caratterizzato da:

```text
T = periodo o ciclo di clock
F = frequenza
```

Relazione:

```text
F = 1 / T
```

La frequenza si misura in Hertz.

## Fronti

In un'onda quadra si distinguono:

- rising edge: fronte di salita;
- falling edge: fronte di discesa.

## Perche serve

Il clock determina il ritmo:

- dei calcoli;
- delle operazioni di memorizzazione;
- degli aggiornamenti di stato.

## Collegamento con stabilita

Il periodo di clock deve essere abbastanza lungo da permettere agli output dei circuiti combinatori di stabilizzarsi prima della memorizzazione.

## Domande da filtro sul clock

Un segnale di clock e':

```text
un segnale a onda quadra con periodo predeterminato e costante
```

La grandezza misurata in Hertz e':

```text
frequenza
```

Non il periodo.

## Conversione periodo -> frequenza

Formula:

```text
f = 1 / T
```

Unita:

```text
1 Hz = 1/s
1 MHz = 10^6 Hz
1 s = 10^6 microsecondi = 10^9 nanosecondi
```

## Esempi esercitazione

### Periodo 0,02 microsecondi

```text
T = 0,02 * 10^-6 s
f = 1/T = 50 * 10^6 Hz = 50 MHz
```

### Periodo 10 ns

```text
T = 10 * 10^-9 s
f = 1/T = 10^8 Hz = 100 MHz
```
