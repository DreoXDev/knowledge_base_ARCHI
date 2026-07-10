# Method card - Mux nel datapath

Fonte: `Cap5_Datapath.pdf`.

## RegDst

```text
0 -> rt
1 -> rd
```

## ALUSrc

```text
0 -> secondo registro
1 -> immediato sign-extended
```

## MemtoReg

```text
0 -> ALU result
1 -> memory read data
```

## PCSrc

```text
0 -> PC+4
1 -> branch target
```

## Jump

Aggiunge una sorgente alternativa per il nuovo PC.

## Perche i mux sono necessari

I multiplexer servono a integrare piu' flussi dati nello stesso datapath.

Esempio:

- la ALU puo' ricevere come secondo input un registro o un immediato;
- il register file puo' ricevere come dato da scrivere il risultato ALU o il dato letto da memoria;
- il PC puo' ricevere `PC+4` o branch target.
