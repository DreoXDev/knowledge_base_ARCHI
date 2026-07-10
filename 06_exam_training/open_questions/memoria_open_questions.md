# Domande aperte - Memoria

Fonte: `Esercitazione6_RAMRegfileFSM.pdf`. Affidabilita: alta.

## Come si calcola l'altezza di una RAM e il numero di bit di indirizzo?

Punti:

- convertire capacita totale in bit;
- convertire dimensione parola in bit;
- numero parole = capacita / dimensione parola;
- se numero parole = `2^n`, servono `n` bit di indirizzo;
- esempio `4096 Kbit`, parola `4 byte` -> `2^17` parole -> `17 bit`.

---

## Spiega SRAM e DRAM

Punti:

- SRAM: piu' veloce, piu' piccola, volatile, no refresh;
- DRAM: piu' grande, piu' lenta, volatile, refresh periodico;
- refresh ritarda accessi circa 1%-2%;
- DRAM 5-10 volte piu' lente delle SRAM secondo materiale.
