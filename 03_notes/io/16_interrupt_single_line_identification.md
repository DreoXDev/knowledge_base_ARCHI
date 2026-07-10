# Interrupt con una sola linea e identificazione periferica

Fonte: `IOinterruptSel.pdf`.

## Caso semplice

In un meccanismo semplice si puo' avere un'unica linea di interrupt per tutte le periferiche.

Le uscite di richiesta delle singole periferiche sono fisicamente collegate a un unico filo.

Questo schema e' chiamato nelle slide:

```text
wired OR
```

## Problema

Quando alla CPU arriva un interrupt, il primo problema e' capire quale periferica lo ha generato.

Con una sola linea di interrupt, il segnale dice solo:

```text
qualcuna delle periferiche richiede attenzione
```

ma non dice direttamente quale.

## Identificazione tramite registri di stato

Per capire quale periferica ha sollevato l'interrupt, la CPU deve controllare il bit di stato nel registro di stato di ogni periferica.

## Costo

Questa e' una operazione onerosa, soprattutto quando cresce il numero di periferiche.

Per questo si introducono meccanismi piu' efficienti, come la vettorizzazione.

