# Mascheramento degli interrupt

Fonte: `IOinterruptSel.pdf`.

## Perche' serve

Ci sono situazioni in cui non si desidera essere interrotti.

Questo puo' dipendere da:

- precise necessita del programmatore;
- situazioni in cui si sta gia' gestendo un interrupt;
- sezioni critiche in cui non e' opportuno ricevere nuove interruzioni.

Per permettere di disabilitare gli interrupt, le architetture prevedono il mascheramento.

## Mascheramento globale

Senza mascheramento, tutti i bit del `Cause` register vengono messi in OR.

Basta quindi che uno solo di essi sia a 1 per generare una richiesta di interruzione della CPU, salvo mascheramento globale.

Nel diagramma delle slide, l'uscita dell'OR viene messa in AND con un bit di abilitazione/disabilitazione globale.

Se il bit globale vale:

```text
1 -> l'interrupt puo' essere generato
0 -> l'interrupt non viene generato
```

## Mascheramento per singolo bit

Alcune architetture permettono di mascherare i singoli bit del `Cause` register.

In questo caso esiste un registro di mascheramento, indicato nelle slide come:

```text
RMI
```

con un bit di mascheramento per ogni bit del `Cause` register.

Ogni coppia:

```text
Cause bit
mask bit
```

viene messa in AND.

## Caso MIPS

Nell'architettura MIPS non esiste un vero e proprio `RMI` separato.

Vengono usati i bit dall'8 al 15 dello `Status` register.

## Interruzioni non mascherabili

Esistono interruzioni che non possono essere mascherate.

Servono per situazioni di emergenza.

Esempio dalle slide:

- mancanza improvvisa di alimentazione;
- il gestore dell'interrupt salva il salvabile nei pochi millisecondi prima dell'esaurimento della carica residua nei condensatori dell'alimentazione.

