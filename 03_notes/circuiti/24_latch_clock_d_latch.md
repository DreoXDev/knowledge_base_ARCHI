# Latch, clock e D latch

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 16-20. Affidabilita: alta.

## Problema

Gli ingressi `S` e `R` di un latch sono spesso calcolati da un circuito combinatorio.

L'output del circuito combinatorio diventa stabile solo dopo un certo ritardo, dipendente dal numero di porte attraversate.

Bisogna evitare che valori intermedi non stabili vengano memorizzati.

## Soluzione: clock

Si usa il clock per abilitare la scrittura nei latch solo in certi intervalli.

Il periodo del clock deve essere scelto abbastanza grande da assicurare la stabilita' degli output.

## D latch

Il D latch e' un latch sincronizzato dal clock.

Ingressi principali:

```text
D
Clock
```

Uscita:

```text
Q
```

## Funzionamento

Quando il clock e' deasserted:

```text
S = 0
R = 0
```

quindi viene mantenuto il valore precedente.

Quando il clock e' asserted:

- se `D = 1`, si ha set;
- se `D = 0`, si ha reset.

## Relazione con SR latch

Nel D latch:

```text
D = 1 -> S = 1, R = 0
D = 0 -> S = 0, R = 1
```

La combinazione proibita:

```text
S = 1, R = 1
```

non puo' verificarsi.

Il motivo operativo e' che il D latch viene costruito in modo che `S` e `R` non siano mai entrambi 1:

```text
clock asserted, D = 1 -> S = 1, R = 0
clock asserted, D = 0 -> S = 0, R = 1
clock deasserted -> S = 0, R = 0
```

Quindi il D latch elimina la configurazione proibita dell'S-R latch.

## Trasparenza del latch

Durante l'intervallo alto del clock, il valore di `D` puo' propagarsi quasi immediatamente a `Q`.

Quindi `Q` puo' variare piu' volte mentre il clock e' asserted.
