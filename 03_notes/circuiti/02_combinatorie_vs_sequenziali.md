# Reti combinatorie e sequenziali

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 5. Affidabilita: alta.

## Segnali digitali

```text
0 = segnale basso = falso
1 = segnale alto = vero
```

I valori binari sono ottenuti tramite discretizzazione dei segnali elettrici.

## Rete combinatoria

Una rete combinatoria ha uscite che dipendono solo dagli ingressi correnti.

```text
uscita = f(ingressi attuali)
```

Non ha memoria.

## Rete sequenziale

Una rete sequenziale ha uscite che dipendono da:

- ingressi correnti;
- valori precedenti memorizzati.

```text
uscita = f(ingressi attuali, stato precedente)
```

Ha memoria/stato.

## Tabella riassuntiva

| Tipo rete | Dipende da input attuali | Dipende da memoria/stato |
|---|---|---|
| Combinatoria | si | no |
| Sequenziale | si | si |

## Circuiti combinatori vs sequenziali

Fonte aggiuntiva: `8 - Reti Sequenziali (all).pdf`, slide 2 e 5.

I circuiti combinatori calcolano funzioni che dipendono solo dai dati in input.

```text
uscita = f(input correnti)
```

I circuiti sequenziali calcolano funzioni che dipendono anche da uno stato.

```text
uscita = f(input correnti, stato corrente)
```

Lo stato dipende da informazioni memorizzate in elementi di memoria interni.

## Struttura generale di un circuito sequenziale

Un circuito sequenziale e' formato da:

- elementi di memoria, che memorizzano informazione;
- reti combinatorie, che elaborano informazione.

Schema concettuale:

```text
Ingressi + Stato corrente
        ->
Circuito combinatorio
        ->
Uscite + Stato successivo
        ->
Elementi di memoria
        ->
Stato corrente al ciclo successivo
```

## Stato

Lo stato di un circuito sequenziale rappresenta una forma di memoria: contiene una descrizione della storia passata del circuito.

