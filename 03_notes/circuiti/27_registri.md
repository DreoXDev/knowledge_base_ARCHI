# Registri hardware

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 29-31. Affidabilita: alta.

## Definizione

Un registro e' un elemento di memoria composto da piu' flip-flop.

Ogni flip-flop memorizza un bit.

## Registro a n bit

Un registro a `n` bit richiede:

```text
n D flip-flop
```

Esempio:

```text
registro a 32 bit = 32 D flip-flop
```

## Scrittura controllata

Nel datapath della CPU il clock non entra sempre direttamente nei flip-flop.

Spesso viene combinato con un segnale di controllo:

```text
Write
```

Il segnale `Write` determina se, in corrispondenza del fronte attivo del clock, il valore `D` deve essere memorizzato.

## Regola

- `Write = 1`: il registro puo' aggiornarsi al fronte di clock.
- `Write = 0`: il registro mantiene il valore precedente.

