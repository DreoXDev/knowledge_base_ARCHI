# Method card - Assemblatore a due passi

Fonte: `Lezione4-ASM-2025.pdf`, slide 9-11.

## Perche due passi?

Perche' possono esistere riferimenti in avanti a label non ancora viste.

## Primo passo

- legge il modulo;
- costruisce la tabella dei simboli;
- associa label a indirizzi o valori.

## Secondo passo

- traduce istruzioni;
- sostituisce simboli noti con indirizzi/valori;
- lascia eventualmente non risolti i simboli esterni, che saranno gestiti dal linker.

## Da ricordare

Una label su variabile produce:

```text
<label, indirizzo>
```

Una label su costante produce:

```text
<label, valore>
```

Una label di salto produce un riferimento all'indirizzo dell'istruzione target.

