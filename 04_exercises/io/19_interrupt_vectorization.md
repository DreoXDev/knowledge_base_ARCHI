# Esercizio - Vettorizzazione degli interrupt

Fonte: `IOinterruptSel.pdf`.

## Domanda tipo

Spiega il meccanismo di vettorizzazione degli interrupt.

## Risposta

La periferica invia alla CPU un codice identificativo su linee di bus apposite.

La CPU usa questo codice come spiazzamento rispetto alla base del vettore delle interruzioni.

Il gestore da eseguire si trova quindi a:

```text
base_del_vettore + codice_periferica
```

Il vettore delle interruzioni contiene gli indirizzi di inizio dei diversi gestori.

## Vantaggio

Permette di identificare piu' rapidamente la periferica che ha generato l'interrupt, evitando di controllare esaustivamente tutti i registri di stato.

## Caso MIPS32

Secondo le slide, MIPS32 usa un unico gestore e analizza i bit del `Cause` register.

