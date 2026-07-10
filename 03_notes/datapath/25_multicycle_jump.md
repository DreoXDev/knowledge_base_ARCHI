# Jump nel datapath multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`, slide 15.

## Istruzione

```mips
j target
```

## Passo di completamento jump

Nel passo 3:

```text
PC <- {PC[31:28], IR[25:0] << 2}
```

## Segnali

```text
PCWrite = 1
PCSource = 10
```

## Perche shift left 2

Il campo `IR[25:0]` rappresenta un indirizzo di parola.

Lo shift left 2 aggiunge due bit `00` in fondo, convertendo in indirizzo byte-aligned.

## Nota su PC[31:28]

Si concatenano i bit alti del PC con il target dell'istruzione per ottenere un indirizzo a 32 bit.
