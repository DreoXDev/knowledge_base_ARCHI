# Passi delle istruzioni nel datapath multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`, slide 8-19. Affidabilita: alta; parentesi mancanti nelle slide 11-12 normalizzate.

## Regole generali

Nel datapath multi-ciclo:

- ogni istruzione si esegue in piu' passi;
- ogni passo si esegue in un ciclo di clock abbastanza corto;
- bisogna bilanciare la quantita di lavoro in ogni passo;
- una unita funzionale viene usata solo una volta durante lo stesso ciclo di clock;
- al termine di ogni ciclo i valori intermedi vengono memorizzati nei registri addizionali;
- questi valori restano disponibili nel ciclo successivo.

## Numero di passi

Secondo la Lezione 5:

- l'istruzione piu' lunga si esegue in 5 passi;
- l'istruzione piu' corta si esegue in 3 passi.

## Passi comuni

### Passo 1 - Instruction fetch

Valido per tutte le istruzioni.

```text
IR <- M[PC]
PC <- PC + 4
```

### Passo 2 - Instruction decode / register fetch

Valido per tutte le istruzioni.

```text
A <- Reg[IR[25:21]]
B <- Reg[IR[20:16]]
ALUOut <- PC + (sign-extend(IR[15:0]) << 2)
```

Il calcolo in `ALUOut` prepara in anticipo un eventuale indirizzo di branch.

## Passi specifici

### R-Type

```text
ALUOut <- A op B
Reg[IR[15:11]] <- ALUOut
```

Totale:

```text
4 passi
```

### `lw`

```text
ALUOut <- A + sign-extend(IR[15:0])
MDR <- M[ALUOut]
Reg[IR[20:16]] <- MDR
```

Totale:

```text
5 passi
```

### `sw`

```text
ALUOut <- A + sign-extend(IR[15:0])
M[ALUOut] <- B
```

Totale:

```text
4 passi
```

### `beq`

```text
if A == B then PC <- ALUOut
```

Totale:

```text
3 passi
```

### `j`

```text
PC <- {PC[31:28], IR[25:0] << 2}
```

Totale:

```text
3 passi
```

## Tabella sintetica

| Classe istruzione | Passi |
|---|---:|
| R-Type | 4 |
| `lw` | 5 |
| `sw` | 4 |
| `beq` | 3 |
| `j` | 3 |
