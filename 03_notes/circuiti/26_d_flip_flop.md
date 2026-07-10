# D Flip-Flop

Fonte: `8 - Reti Sequenziali (all).pdf`, slide 24-26. Affidabilita: alta.

## Definizione

Il D flip-flop e' un elemento di memoria sincrono che memorizza un bit.

E' usabile come input e output durante lo stesso ciclo di clock.

## Struttura

E' realizzato mettendo in serie due D latch:

- master;
- slave.

## Metodologia edge-triggered

Il flip-flop cambia stato sul fronte attivo del clock.

Nel PDF e' indicato come:

```text
falling triggered
```

cioe' attivato sul fronte di discesa.

Per semplicita' si puo' pensare che la memorizzazione avvenga in modo istantaneo sul fronte di discesa del clock.

## Differenza latch / flip-flop

| Elemento | Quando puo' cambiare |
|---|---|
| Latch | durante il livello attivo del clock |
| Flip-flop | sul fronte attivo del clock |

## Collegamento con registri

Un registro a `n` bit puo' essere costruito usando `n` D flip-flop.

