# Multiplexer nel datapath MIPS

Fonte: `Cap5_Datapath.pdf`, sezioni 5.1-5.4.

## Perche servono

Lo stesso componente puo' ricevere dati da sorgenti diverse a seconda dell'istruzione.

Non si possono collegare direttamente piu' sorgenti allo stesso input: serve un mux.

## Mux principali single-cycle

### `RegDst`

Sceglie il registro destinazione:

```text
0 -> rt
1 -> rd
```

### `ALUSrc`

Sceglie il secondo input ALU:

```text
0 -> Read data 2
1 -> sign-extended immediate
```

### `MemtoReg`

Sceglie il dato da scrivere nel register file:

```text
0 -> ALU result
1 -> Memory read data
```

### `PCSrc`

Sceglie il prossimo PC:

```text
0 -> PC + 4
1 -> branch target
```

### Jump mux

Aggiunto per scegliere:

```text
jump address
```

come prossimo PC.

## Multiplexer per integrare i componenti

Fonte aggiuntiva: `Lezione4-Datapath-2025.pdf`, slide 14-15.

La Lezione 4 enfatizza che i multiplexer servono a integrare i vari componenti del datapath.

Sono necessari perche' lo stesso componente puo' ricevere input diversi in base all'istruzione.

## Esempi

### ALUSrc

Sceglie il secondo input della ALU:

```text
0 -> valore letto dal register file
1 -> immediato sign-extended
```

Serve per condividere la ALU tra:

- R-Type;
- `lw`;
- `sw`;
- branch.

### MemtoReg

Sceglie cosa scrivere nel register file:

```text
0 -> risultato ALU
1 -> dato letto dalla memoria
```

Serve per distinguere:

- R-Type;
- `lw`.

### PCSrc

Sceglie il prossimo PC:

```text
0 -> PC + 4
1 -> branch target
```

Serve per integrare il branch nel datapath.
