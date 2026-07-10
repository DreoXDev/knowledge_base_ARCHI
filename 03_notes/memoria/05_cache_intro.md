# Cache - introduzione

Fonte: `Esercitazione10-Cache.pdf`.

## Idea

La cache e' una memoria piccola e veloce posta tra CPU e memoria principale.

Serve a ridurre il tempo medio di accesso alla memoria.

## Hit

Si ha hit quando il dato richiesto e' gia' presente in cache.

## Miss

Si ha miss quando il dato richiesto non e' presente in cache.

In caso di miss, il blocco contenente il dato deve essere caricato dalla memoria principale.

## Valid bit

Ogni riga o blocco di cache contiene un bit di validita.

```text
V = 0 / N -> contenuto non valido
V = 1 / Y -> contenuto valido
```

In una cache inizialmente vuota, tutti i valid bit sono invalidi.

## Campi tipici

Un indirizzo viene diviso in:

```text
TAG | INDEX | OFFSET
```

- `TAG`: identifica quale blocco di memoria e' contenuto nella riga di cache;
- `INDEX`: seleziona la riga o il blocco della cache;
- `OFFSET`: seleziona la word o il byte dentro il blocco.
